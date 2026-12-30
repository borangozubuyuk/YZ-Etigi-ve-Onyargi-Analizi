# Boran Gözübüyük - 25 numaralı ödev
# YZ Etiği ve Önyargı Analizi

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def veriyi_yukle():
    """Adult veri setini OpenML'den indirir ve analiz için hazırlar."""
    veri = fetch_openml(data_id=1590, as_frame=True)
    df = veri.frame.copy()
    df.columns = [str(sutun).lower().replace("-", "_") for sutun in df.columns]

    hedef = "class" if "class" in df.columns else "income"
    df = df.dropna(subset=[hedef]).copy()
    df[hedef] = df[hedef].astype(str).str.strip().str.replace(".", "", regex=False)
    y = (df[hedef] == ">50K").astype(int)

    # '?' işaretlerini eksik değer kabul edip basitçe dolduruyoruz.
    X = df.drop(columns=[hedef])
    for sutun in X.columns:
        X[sutun] = X[sutun].replace("?", pd.NA)
        if X[sutun].dtype == "object" or str(X[sutun].dtype) == "category":
            X[sutun] = X[sutun].fillna(X[sutun].mode().iloc[0])
        else:
            X[sutun] = X[sutun].fillna(X[sutun].median())

    # Yaş ve cinsiyet, grup karşılaştırması için ayrıca saklanır.
    cinsiyet = X["sex"].astype(str)
    yas = pd.to_numeric(X["age"], errors="coerce")
    yas_grubu = pd.cut(
        yas, bins=[0, 25, 35, 50, 100],
        labels=["18-25", "26-35", "36-50", "51+"]
    ).astype(str)

    X = pd.get_dummies(X, drop_first=True)
    return X, y, cinsiyet, yas_grubu


def grup_sonuclarini_hesapla(y_gercek, y_tahmin, gruplar, grup_adi):
    """Her grup için doğruluk ve hata oranını hesaplar."""
    sonuc = []
    tablo = pd.DataFrame({
        "gercek": y_gercek.reset_index(drop=True),
        "tahmin": pd.Series(y_tahmin).reset_index(drop=True),
        "grup": gruplar.reset_index(drop=True)
    })

    for ad, parca in tablo.groupby("grup", dropna=False):
        dogruluk = accuracy_score(parca["gercek"], parca["tahmin"])
        sonuc.append({
            "gruplama": grup_adi,
            "grup": str(ad),
            "ornek_sayisi": len(parca),
            "dogruluk": round(dogruluk, 3),
            "hata_orani": round(1 - dogruluk, 3)
        })
    return sonuc


def main():
    print("Veri seti indiriliyor. İlk çalıştırmada biraz sürebilir...")
    X, y, cinsiyet, yas_grubu = veriyi_yukle()

    X_train, X_test, y_train, y_test, c_train, c_test, yas_train, yas_test = train_test_split(
        X, y, cinsiyet, yas_grubu,
        test_size=0.25, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=3000)
    model.fit(X_train, y_train)
    tahmin = model.predict(X_test)

    genel = pd.DataFrame([{
        "dogruluk": round(accuracy_score(y_test, tahmin), 3),
        "hata_orani": round(1 - accuracy_score(y_test, tahmin), 3),
        "precision": round(precision_score(y_test, tahmin, zero_division=0), 3),
        "recall": round(recall_score(y_test, tahmin, zero_division=0), 3),
        "f1": round(f1_score(y_test, tahmin, zero_division=0), 3)
    }])
    genel.to_csv("outputs/genel_sonuclar.csv", index=False, encoding="utf-8-sig")

    gruplar = []
    gruplar += grup_sonuclarini_hesapla(y_test, tahmin, c_test, "Cinsiyet")
    gruplar += grup_sonuclarini_hesapla(y_test, tahmin, yas_test, "Yaş grubu")
    grup_df = pd.DataFrame(gruplar)
    grup_df.to_csv("outputs/grup_sonuclari.csv", index=False, encoding="utf-8-sig")

    # Grup doğruluklarını gösteren basit grafik.
    for isim, dosya in [("Cinsiyet", "cinsiyet_grafigi.png"),
                        ("Yaş grubu", "yas_grafigi.png")]:
        secim = grup_df[grup_df["gruplama"] == isim]
        plt.figure(figsize=(7, 4))
        plt.bar(secim["grup"], secim["dogruluk"])
        plt.ylim(0, 1)
        plt.ylabel("Doğruluk")
        plt.title(isim + " gruplarına göre model doğruluğu")
        plt.tight_layout()
        plt.savefig("outputs/" + dosya)
        plt.close()

    # Ödevde istenen 5 satırlık KVKK risk tablosu.
    riskler = pd.DataFrame([
        ["Yaş", "Kişisel veri", "Yaşa göre farklı sonuç üretilmesi", "Gerekli değilse toplamamak; grup sonuçlarını denetlemek"],
        ["Cinsiyet", "Kişisel veri", "Cinsiyete bağlı ayrımcı tahmin", "Adalet testi yapmak; gereksiz kullanımını önlemek"],
        ["Eğitim", "Kişisel veri", "Eğitim seviyesinin kişi hakkında profil çıkarmada kullanılması", "Amaçla sınırlı kullanmak"],
        ["Meslek", "Kişisel veri", "Mesleğe göre haksız değerlendirme yapılması", "Erişimi sınırlandırmak ve gerekliliği değerlendirmek"],
        ["Gelir tahmini", "Kişiyle ilişkilendirildiğinde kişisel veri olabilir", "Hatalı tahminin kişiyi olumsuz etkilemesi", "İnsan denetimi ve itiraz imkânı sağlamak"]
    ], columns=["veri", "nitelik", "risk", "onlem"])
    riskler.to_csv("outputs/kvkk_risk_tablosu.csv", index=False, encoding="utf-8-sig")

    print("\nGENEL SONUÇ")
    print(genel.to_string(index=False))
    print("\nGRUP SONUÇLARI")
    print(grup_df.to_string(index=False))
    print("\nDosyalar outputs klasörüne kaydedildi.")


if __name__ == "__main__":
    main()

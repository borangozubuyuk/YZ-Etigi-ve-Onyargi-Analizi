
# Boran Gözübüyük - 25 numaralı ödev
# YZ Etiği ve Önyargı Analizi

import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


def veriyi_yukle():
    """Adult veri setini OpenML'den indirir ve analiz için hazırlar."""

    veri = fetch_openml(data_id=1590, as_frame=True)
    df = veri.frame.copy()

    df.columns = [
        str(sutun).lower().replace("-", "_")
        for sutun in df.columns
    ]

    hedef = "class" if "class" in df.columns else "income"

    df = df.dropna(subset=[hedef]).copy()
    df[hedef] = (
        df[hedef]
        .astype(str)
        .str.strip()
        .str.replace(".", "", regex=False)
    )

    y = (df[hedef] == ">50K").astype(int)

    # Eksik verileri uygun yöntemle doldur.
    X = df.drop(columns=[hedef]).copy()

    for sutun in X.columns:
        X[sutun] = X[sutun].replace("?", pd.NA)

        if pd.api.types.is_numeric_dtype(X[sutun]):
            X[sutun] = X[sutun].fillna(X[sutun].median())
        else:
            X[sutun] = X[sutun].fillna(X[sutun].mode().iloc[0])

    # Grup analizinde kullanmak için yaş ve cinsiyet bilgilerini sakla.
    cinsiyet = X["sex"].astype("string").fillna("Bilinmiyor")

    yas = pd.to_numeric(X["age"], errors="coerce")

    yas_grubu = pd.cut(
        yas,
        bins=[16, 25, 35, 50, 100],
        labels=["17-25", "26-35", "36-50", "51+"]
    ).astype("string").fillna("Bilinmiyor")

    # Kategorik verileri sayısal hale getir.
    X = pd.get_dummies(X, drop_first=True, dtype=int)

    return X, y, cinsiyet, yas_grubu


def grup_sonuclarini_hesapla(y_gercek, y_tahmin, gruplar, grup_adi):
    """
    Her grup için doğruluk, hata oranı,
    yanlış pozitif ve yanlış negatif oranlarını hesaplar.
    """

    tablo = pd.DataFrame({
        "gercek": pd.Series(y_gercek).reset_index(drop=True),
        "tahmin": pd.Series(y_tahmin).reset_index(drop=True),
        "grup": pd.Series(gruplar).reset_index(drop=True)
    })

    sonuc = []

    for ad, parca in tablo.groupby("grup", dropna=False):

        # Karışıklık matrisi:
        # TN: Doğru negatif
        # FP: Yanlış pozitif
        # FN: Yanlış negatif
        # TP: Doğru pozitif
        tn, fp, fn, tp = confusion_matrix(
            parca["gercek"],
            parca["tahmin"],
            labels=[0, 1]
        ).ravel()

        dogruluk = accuracy_score(
            parca["gercek"],
            parca["tahmin"]
        )

        # Yanlış pozitif oranı
        fpr = fp / (fp + tn) if (fp + tn) > 0 else float("nan")

        # Yanlış negatif oranı
        fnr = fn / (fn + tp) if (fn + tp) > 0 else float("nan")

        sonuc.append({
            "gruplama": grup_adi,
            "grup": str(ad),
            "ornek_sayisi": len(parca),
            "dogruluk": round(dogruluk, 3),
            "hata_orani": round(1 - dogruluk, 3),
            "fpr": round(fpr, 3) if pd.notna(fpr) else float("nan"),
            "fnr": round(fnr, 3) if pd.notna(fnr) else float("nan"),
            "yanlis_pozitif_sayisi": int(fp),
            "yanlis_negatif_sayisi": int(fn),
            "gercek_negatif_sayisi": int(tn + fp),
            "gercek_pozitif_sayisi": int(tp + fn)
        })

    return sonuc


def grafikleri_olustur(grup_df):
    """Doğruluk ve hata oranı grafiklerini oluşturur."""

    grafik_bilgileri = [
        ("Cinsiyet", "cinsiyet"),
        ("Yaş grubu", "yas")
    ]

    for isim, dosya_adi in grafik_bilgileri:

        secim = grup_df[grup_df["gruplama"] == isim]

        # Doğruluk grafiği
        plt.figure(figsize=(7, 4))
        plt.bar(secim["grup"], secim["dogruluk"])
        plt.ylim(0, 1)
        plt.ylabel("Doğruluk oranı")
        plt.title(isim + " gruplarına göre model doğruluğu")
        plt.tight_layout()
        plt.savefig(
            "outputs/" + dosya_adi + "_grafigi.png",
            dpi=150
        )
        plt.close()

        # FPR ve FNR grafiği
        ax = secim.plot(
            x="grup",
            y=["fpr", "fnr"],
            kind="bar",
            figsize=(8, 4)
        )

        ax.set_ylim(0, 1)
        ax.set_ylabel("Hata oranı")
        ax.set_xlabel(isim)
        ax.set_title(isim + " gruplarına göre hata oranları")
        ax.legend([
            "Yanlış Pozitif Oranı (FPR)",
            "Yanlış Negatif Oranı (FNR)"
        ])

        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(
            "outputs/" + dosya_adi + "_hata_oranlari.png",
            dpi=150
        )
        plt.close()


def main():

    # Sonuç klasörü yoksa oluştur.
    os.makedirs("outputs", exist_ok=True)

    print("Veri seti indiriliyor. İlk çalıştırmada biraz sürebilir...")

    X, y, cinsiyet, yas_grubu = veriyi_yukle()

    # Eğitim ve test verilerini ayır.
    X_train, X_test, y_train, y_test, c_train, c_test, yas_train, yas_test = train_test_split(
        X,
        y,
        cinsiyet,
        yas_grubu,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Standartlaştırma ve lojistik regresyon modeli.
    # Ölçeklendirme, özelliklerin farklı büyüklüklerinden
    # kaynaklanan optimizasyon sorunlarını azaltmaya yardımcı olur.
    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(
            max_iter=5000,
            solver="lbfgs"
        )
    )

    print("Model eğitiliyor...")

    model.fit(X_train, y_train)

    tahmin = model.predict(X_test)

    # Modelin kullandığı iterasyon sayısını al.
    lojistik_model = model.named_steps["logisticregression"]
    iterasyon = int(lojistik_model.n_iter_[0])

    print("\nModel iterasyon sayısı:", iterasyon)

    if iterasyon < 5000:
        print("Model yakınsama işlemini tamamladı.")
    else:
        print("Model maksimum iterasyon sınırına ulaştı. Uyarıları kontrol edin.")

    # Genel performans sonuçları.
    dogruluk = accuracy_score(y_test, tahmin)

    genel = pd.DataFrame([{
        "dogruluk": round(dogruluk, 3),
        "hata_orani": round(1 - dogruluk, 3),
        "precision": round(
            precision_score(y_test, tahmin, zero_division=0), 3
        ),
        "recall": round(
            recall_score(y_test, tahmin, zero_division=0), 3
        ),
        "f1": round(
            f1_score(y_test, tahmin, zero_division=0), 3
        ),
        "model_iterasyon": iterasyon
    }])

    genel.to_csv(
        "outputs/genel_sonuclar.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Cinsiyet ve yaş gruplarına göre sonuçlar.
    gruplar = []

    gruplar += grup_sonuclarini_hesapla(
        y_test, tahmin, c_test, "Cinsiyet"
    )

    gruplar += grup_sonuclarini_hesapla(
        y_test, tahmin, yas_test, "Yaş grubu"
    )

    grup_df = pd.DataFrame(gruplar)

    grup_df.to_csv(
        "outputs/grup_sonuclari.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Grafik dosyalarını oluştur.
    grafikleri_olustur(grup_df)

    # KVKK risk tablosu.
    riskler = pd.DataFrame([
        [
            "Yaş",
            "Kişisel veri",
            "Yaşa göre farklı sonuç üretilmesi",
            "Gerekli değilse toplamamak; grup sonuçlarını denetlemek"
        ],
        [
            "Cinsiyet",
            "Kişisel veri",
            "Cinsiyete bağlı ayrımcı tahmin",
            "Adalet testi yapmak; gereksiz kullanımını önlemek"
        ],
        [
            "Eğitim",
            "Kişisel veri",
            "Eğitim seviyesinin kişi hakkında profil çıkarmada kullanılması",
            "Amaçla sınırlı kullanmak"
        ],
        [
            "Meslek",
            "Kişisel veri",
            "Mesleğe göre haksız değerlendirme yapılması",
            "Erişimi sınırlandırmak ve gerekliliği değerlendirmek"
        ],
        [
            "Gelir tahmini",
            "Kişiyle ilişkilendirildiğinde kişisel veri olabilir",
            "Hatalı tahminin kişiyi olumsuz etkilemesi",
            "İnsan denetimi ve itiraz imkânı sağlamak"
        ]
    ], columns=["veri", "nitelik", "risk", "onlem"])

    riskler.to_csv(
        "outputs/kvkk_risk_tablosu.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Sonuçları ekrana yazdır.
    print("\nGENEL SONUÇ")
    print(genel.to_string(index=False))

    print("\nGRUP SONUÇLARI")
    print(grup_df.to_string(index=False))

    print("\nFPR: Yanlış pozitif oranı")
    print("FNR: Yanlış negatif oranı")
    print("Oranlar 0 ile 1 arasındadır. Örneğin 0.20 = %20.")

    print("\nAnaliz tamamlandı.")
    print("Sonuçlar outputs klasörüne kaydedildi.")


if __name__ == "__main__":
    main()

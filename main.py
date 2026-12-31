
# Boran Gözübüyük - 25 numaralı ödev
# YZ Etiği ve Önyargı Analizi

import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)


def veriyi_yukle():
    """Adult veri setini indirir ve temel temizliği yapar."""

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

    X = df.drop(columns=[hedef]).copy()

    # '?' değerlerini eksik veri olarak işaretle.
    # Doldurma işlemi eğitim verisinde Pipeline tarafından yapılacak.
    for sutun in X.columns:
        if (
            X[sutun].dtype == "object"
            or str(X[sutun].dtype) == "category"
            or str(X[sutun].dtype).startswith("string")
        ):
            X[sutun] = (
                X[sutun]
                .astype("object")
                .replace("?", float("nan"))
            )

    # Grup analizinde kullanılacak bilgileri sakla.
    cinsiyet = (
        X["sex"]
        .astype("string")
        .fillna("Bilinmiyor")
    )

    yas = pd.to_numeric(X["age"], errors="coerce")

    yas_grubu = pd.cut(
        yas,
        bins=[16, 25, 35, 50, 100],
        labels=["17-25", "26-35", "36-50", "51+"]
    ).astype("string").fillna("Bilinmiyor")

    return (
        X.reset_index(drop=True),
        y.reset_index(drop=True),
        cinsiyet.reset_index(drop=True),
        yas_grubu.reset_index(drop=True)
    )


def grup_sonuclarini_hesapla(
    y_gercek, y_tahmin, gruplar, grup_adi
):
    """Gruplara göre doğruluk, FPR ve FNR hesaplar."""

    tablo = pd.DataFrame({
        "gercek": pd.Series(y_gercek).reset_index(drop=True),
        "tahmin": pd.Series(y_tahmin).reset_index(drop=True),
        "grup": pd.Series(gruplar).reset_index(drop=True)
    })

    sonuc = []

    for ad, parca in tablo.groupby("grup", dropna=False):

        tn, fp, fn, tp = confusion_matrix(
            parca["gercek"],
            parca["tahmin"],
            labels=[0, 1]
        ).ravel()

        dogruluk = accuracy_score(
            parca["gercek"],
            parca["tahmin"]
        )

        fpr = (
            fp / (fp + tn)
            if (fp + tn) > 0 else float("nan")
        )

        fnr = (
            fn / (fn + tp)
            if (fn + tp) > 0 else float("nan")
        )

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
            "gercek_negatif_ornek_sayisi": int(tn + fp),
            "gercek_pozitif_ornek_sayisi": int(tp + fn)
        })

    return sonuc


def adalet_ozeti_olustur(grup_df):
    """Gruplar arasındaki metrik farklarını özetler."""

    sonuc = []

    for gruplama, parca in grup_df.groupby("gruplama"):

        for metrik in ["dogruluk", "fpr", "fnr"]:

            degerler = parca[metrik].dropna()

            if len(degerler) == 0:
                continue

            en_dusuk = degerler.idxmin()
            en_yuksek = degerler.idxmax()

            sonuc.append({
                "gruplama": gruplama,
                "metrik": metrik,
                "en_dusuk_grup": parca.loc[en_dusuk, "grup"],
                "en_dusuk_deger": round(degerler.min(), 3),
                "en_yuksek_grup": parca.loc[en_yuksek, "grup"],
                "en_yuksek_deger": round(degerler.max(), 3),
                "gruplar_arasi_fark": round(
                    degerler.max() - degerler.min(), 3
                )
            })

    return pd.DataFrame(sonuc)


def grafikleri_olustur(grup_df):
    """Doğruluk ve hata oranı grafiklerini kaydeder."""

    grafikler = [
        ("Cinsiyet", "cinsiyet"),
        ("Yaş grubu", "yas")
    ]

    for isim, dosya in grafikler:

        secim = grup_df[grup_df["gruplama"] == isim]

        # Doğruluk grafiği
        plt.figure(figsize=(7, 4))
        plt.bar(secim["grup"], secim["dogruluk"])
        plt.ylim(0, 1)
        plt.ylabel("Doğruluk oranı")
        plt.title(isim + " gruplarına göre model doğruluğu")
        plt.tight_layout()
        plt.savefig(
            "outputs/" + dosya + "_grafigi.png",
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
        ax.legend(["FPR - Yanlış Pozitif", "FNR - Yanlış Negatif"])
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig(
            "outputs/" + dosya + "_hata_oranlari.png",
            dpi=150
        )
        plt.close()


def kvkk_tablosu_olustur():
    """Beş satırlık KVKK risk tablosunu oluşturur."""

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
            "Eğitim seviyesine göre profil çıkarılması",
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


def main():

    os.makedirs("outputs", exist_ok=True)

    print("Veri seti indiriliyor...")

    X, y, cinsiyet, yas_grubu = veriyi_yukle()

    (
        X_train, X_test,
        y_train, y_test,
        c_train, c_test,
        yas_train, yas_test
    ) = train_test_split(
        X,
        y,
        cinsiyet,
        yas_grubu,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    # Sayısal ve kategorik sütunları ayır.
    sayisal_sutunlar = X_train.select_dtypes(
        include=["number"]
    ).columns.tolist()

    kategorik_sutunlar = [
        sutun for sutun in X_train.columns
        if sutun not in sayisal_sutunlar
    ]

    # Ön işleme adımları eğitim verisi üzerinde öğrenilir.
    sayisal_isleme = Pipeline([
        ("eksik_deger", SimpleImputer(strategy="median")),
        ("olcekleme", StandardScaler())
    ])

    kategorik_isleme = Pipeline([
        ("eksik_deger", SimpleImputer(strategy="most_frequent")),
        ("kodlama", OneHotEncoder(handle_unknown="ignore"))
    ])

    on_isleme = ColumnTransformer([
        ("sayisal", sayisal_isleme, sayisal_sutunlar),
        ("kategorik", kategorik_isleme, kategorik_sutunlar)
    ])

    model = Pipeline([
        ("on_isleme", on_isleme),
        ("siniflandirici", LogisticRegression(
            max_iter=5000,
            solver="lbfgs"
        ))
    ])

    print("Model eğitiliyor...")

    model.fit(X_train, y_train)
    tahmin = model.predict(X_test)

    lojistik_model = model.named_steps["siniflandirici"]
    iterasyon = int(lojistik_model.n_iter_[0])

    print("\nModel iterasyon sayısı:", iterasyon)

    # Genel performans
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

    # Yaş ve cinsiyet gruplarının analizi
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

    # Gruplar arasındaki farkların özeti
    adalet_df = adalet_ozeti_olustur(grup_df)

    adalet_df.to_csv(
        "outputs/adalet_ozeti.csv",
        index=False,
        encoding="utf-8-sig"
    )

    grafikleri_olustur(grup_df)
    kvkk_tablosu_olustur()

    print("\nGENEL SONUÇ")
    print(genel.to_string(index=False))

    print("\nGRUP SONUÇLARI")
    print(grup_df.to_string(index=False))

    print("\nADALET ÖZETİ")
    print(adalet_df.to_string(index=False))

    print("\nAnaliz tamamlandı.")
    print("Sonuçlar outputs klasörüne kaydedildi.")


if __name__ == "__main__":
    main()

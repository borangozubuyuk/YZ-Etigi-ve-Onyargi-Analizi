# Yapay Zekâ Etiği ve Önyargı Analizi

**Hazırlayan:** Boran Gözübüyük  
**Öğrenci No:** 250408095

## Proje Hakkında

Bu proje, yapay zekâ sistemlerinde ortaya çıkabilecek algoritmik önyargıları incelemek amacıyla hazırlanmıştır.

OpenML Adult Income veri seti kullanılarak gelir sınıflandırması yapılmış, modelin farklı yaş ve cinsiyet gruplarındaki performansı karşılaştırılmıştır.

## Kullanılan Teknolojiler

- Python
- Pandas ve NumPy
- Matplotlib
- Scikit-learn
- OpenML

## Veri Seti ve Model

Projede OpenML Adult Income veri setinin 1590 numaralı sürümü kullanılmıştır.

Sınıflandırma algoritması olarak Lojistik Regresyon tercih edilmiştir. Veri seti %75 eğitim ve %25 test olarak ayrılmıştır.

Ön işleme sürecinde:
- Sayısal eksik değerler medyan ile doldurulmuştur.
- Sayısal özellikler StandardScaler ile ölçeklendirilmiştir.
- Kategorik eksik değerler en sık görülen değerle doldurulmuştur.
- Kategorik özellikler OneHotEncoder ile dönüştürülmüştür.

Ön işleme adımları Pipeline içerisinde gerçekleştirilerek test verisinden bilgi sızması önlenmiştir.

## Genel Model Sonuçları

Son çalıştırmada elde edilen sonuçlar:

| Ölçüt | Sonuç |
|---|---:|
| Doğruluk | %85,2 |
| Hata oranı | %14,8 |
| Precision | %74,1 |
| Recall | %58,8 |
| F1-Score | %65,6 |
| Yakınsama iterasyonu | 74 |

## Cinsiyete Göre Analiz

| Grup | Doğruluk | FPR | FNR |
|---|---:|---:|---:|
| Kadın | %92,3 | %2,2 | %51,2 |
| Erkek | %81,8 | %9,1 | %39,3 |

## Yaş Gruplarına Göre Analiz

| Yaş grubu | Doğruluk | FPR | FNR |
|---|---:|---:|---:|
| 17–25 | %98,6 | %0,6 | %65,6 |
| 26–35 | %85,6 | %5,8 | %50,4 |
| 36–50 | %80,3 | %8,8 | %38,9 |
| 51+ | %79,8 | %12,3 | %37,1 |

17–25 yaş grubunda gerçek pozitif örnek sayısı 32 olduğundan hata oranları dikkatli yorumlanmalıdır.

## Adalet Analizi

- **FPR:** Gerçekte negatif olan örneklerin yanlışlıkla pozitif tahmin edilme oranı.
- **FNR:** Gerçekte pozitif olan örneklerin yanlışlıkla negatif tahmin edilme oranı.

Sonuçlar, modelin farklı demografik gruplarda farklı hata oranları ürettiğini göstermektedir. Bu farklılıklar tek başına kasıtlı ayrımcılık kanıtı değildir.

## KVKK ve Etik Değerlendirme

Projede kişisel verilerin korunması, veri güvenliği, veri minimizasyonu ve algoritmik önyargı konuları değerlendirilmiştir.

Gerçek uygulamalarda 6698 sayılı KVKK ve ilgili mevzuata uygun hareket edilmelidir.

## Projeyi Çalıştırma

Gerekli kütüphaneleri yükleyin:

    pip install -r requirements.txt

Projeyi çalıştırın:

    python3 main.py

Otomatik testleri çalıştırın:

    python3 -m unittest discover -s tests -v

Analiz sonuçları ve grafikler `outputs/` klasörüne kaydedilir.

## Proje Dosya Yapısı

    Boran_25_YZ_Etigi/
    ├── main.py
    ├── README.md
    ├── NOTLAR.md
    ├── requirements.txt
    ├── .gitignore
    ├── docs/
    │   └── akis_semasi.md
    ├── tests/
    │   └── test_metrics.py
    └── outputs/
        ├── genel_sonuclar.csv
        ├── grup_sonuclari.csv
        ├── adalet_ozeti.csv
        ├── kvkk_risk_tablosu.csv
        ├── cinsiyet_grafigi.png
        ├── yas_grafigi.png
        ├── cinsiyet_hata_oranlari.png
        └── yas_hata_oranlari.png

## Yapay Zekâ Kullanım Beyanı

Projenin geliştirilmesinde ChatGPT'den kod düzenleme, hata ayıklama, analiz yöntemlerini geliştirme ve dokümantasyon hazırlama konularında destek alınmıştır. Kodlar çalıştırılarak sonuçlar kontrol edilmiştir.

## Kaynaklar

- OpenML Adult Income: https://www.openml.org/d/1590
- UCI Adult Dataset: https://archive.ics.uci.edu/dataset/2/adult
- Scikit-learn: https://scikit-learn.org/
- Pandas: https://pandas.pydata.org/docs/
- KVKK: https://www.kvkk.gov.tr/

## Sonuç

Bu çalışma, makine öğrenmesi modellerinin yalnızca genel doğruluk oranıyla değil, farklı demografik gruplarda ortaya çıkardığı hata türleriyle de değerlendirilmesi gerektiğini göstermektedir.

**Geliştiren:** Boran Gözübüyük  
**Öğrenci No:** 250408095
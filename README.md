# Yapay Zekâ Etiği ve Önyargı Analizi

**Hazırlayan:** Boran Gözübüyük  
**Öğrenci Numarası:** 250408095

## 1. Proje Hakkında

Bu proje, yapay zekâ sistemlerinde ortaya çıkabilecek algoritmik önyargıları ve performans farklılıklarını incelemek amacıyla hazırlanmıştır.

Çalışmada makine öğrenmesi kullanılarak gelir sınıflandırması yapılmış, modelin farklı cinsiyet ve yaş gruplarındaki sonuçları karşılaştırılmıştır.

Projenin amacı, yapay zekâ sistemlerinin yalnızca genel başarı oranlarıyla değil, farklı gruplar üzerindeki etkileriyle de değerlendirilmesi gerektiğini göstermektir.

## 2. Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- OpenML

## 3. Veri Seti

Projede OpenML üzerinden alınan **Adult Income** veri seti kullanılmıştır.

Veri setinde yaş, eğitim, meslek, çalışma durumu ve cinsiyet gibi özellikler bulunmaktadır. Model, kişilerin gelir seviyesini sınıflandırmak amacıyla eğitilmiştir.

Hedef değişken, 50.000 doların üzerindeki gelir seviyesidir.

## 4. Model ve Yöntem

Sınıflandırma algoritması olarak **Lojistik Regresyon (Logistic Regression)** tercih edilmiştir.

Veriler eğitim ve test kümelerine ayrılmıştır. Sayısal özelliklerin farklı ölçeklerinden kaynaklanabilecek sorunları azaltmak amacıyla StandardScaler kullanılmıştır.

Model, Scikit-learn Pipeline yapısı içerisinde eğitilmiştir.

Performans değerlendirmesinde şu ölçütlerden yararlanılmıştır:

- Accuracy: Doğruluk oranı
- Error Rate: Hata oranı
- Precision: Kesinlik
- Recall: Duyarlılık
- F1-Score
- FPR: Yanlış pozitif oranı
- FNR: Yanlış negatif oranı

## 5. Genel Model Sonuçları

Son çalıştırmada elde edilen sonuçlar:

| Ölçüt | Sonuç |
|---|---:|
| Doğruluk | %85,3 |
| Hata oranı | %14,7 |
| Precision | %74,2 |
| Recall | %58,9 |
| F1-Score | %65,6 |

Model, ölçeklendirme sonrasında 37 iterasyonda yakınsama işlemini tamamlamıştır.

## 6. Cinsiyete Göre Analiz

| Grup | Doğruluk | FPR | FNR |
|---|---:|---:|---:|
| Kadın | %92,3 | %2,2 | %51,2 |
| Erkek | %81,8 | %9,1 | %39,3 |

Sonuçlar, modelin kadın ve erkek gruplarında farklı hata oranları ürettiğini göstermektedir.

## 7. Yaş Gruplarına Göre Analiz

| Yaş grubu | Doğruluk | FPR | FNR |
|---|---:|---:|---:|
| 17–25 | %98,6 | %0,6 | %65,6 |
| 26–35 | %85,7 | %5,7 | %49,9 |
| 36–50 | %80,2 | %8,9 | %39,1 |
| 51+ | %79,8 | %12,3 | %36,9 |

Özellikle genç yaş grubunda yanlış negatif oranı yüksektir. Ancak bu grupta gerçek yüksek gelir örneği yalnızca 32 olduğundan sonuç dikkatli yorumlanmalıdır.

## 8. Adalet Analizi

Yanlış pozitif oranı (FPR), gerçekte negatif olan örneklerin ne kadarının yanlışlıkla pozitif tahmin edildiğini gösterir.

Yanlış negatif oranı (FNR), gerçekte pozitif olan örneklerin ne kadarının yanlışlıkla negatif tahmin edildiğini gösterir.

Bu ölçütler sayesinde modelin farklı gruplarda hangi tür hataları daha sık yaptığı incelenmiştir.

Grup sonuçlarındaki farklılıklar tek başına kasıtlı ayrımcılık kanıtı değildir. Veri setinin yapısı, örnek sayıları ve diğer adalet ölçütleri de değerlendirilmelidir.

## 9. KVKK ve Etik Değerlendirme

Projede kişisel verilerin korunması, veri güvenliği, gizlilik ve algoritmik önyargı konuları ele alınmıştır.

Gerçek uygulamalarda kişisel verilerin işlenmesi sırasında 6698 sayılı Kişisel Verilerin Korunması Kanunu ve ilgili etik ilkeler dikkate alınmalıdır.

Özellikle kişisel verilerin amaçla sınırlı kullanılması, veri güvenliği ve otomatik kararların insan denetimine açık olması önemlidir.

## 10. Projeyi Çalıştırma

Öncelikle proje klasörüne girin:

```bash
cd Boran_25_YZ_Etigi
```

Gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Projeyi çalıştırın:

```bash
python3 main.py
```

Analiz sonuçları ve grafikler `outputs/` klasörüne kaydedilir.

## 11. Proje Dosya Yapısı

```text
Boran_25_YZ_Etigi/
│
├── main.py
├── README.md
├── NOTLAR.md
├── requirements.txt
├── .gitignore
│
├── docs/
│   └── akis_semasi.md
│
└── outputs/
    ├── README.txt
    ├── genel_sonuclar.csv
    ├── grup_sonuclari.csv
    ├── kvkk_risk_tablosu.csv
    ├── cinsiyet_grafigi.png
    ├── yas_grafigi.png
    ├── cinsiyet_hata_oranlari.png
    └── yas_hata_oranlari.png
```

## 12. Sonuç

Bu çalışma, makine öğrenmesi sistemlerinin genel doğruluk oranlarının yanında farklı demografik gruplarda ortaya çıkardığı hata türlerinin de incelenmesi gerektiğini göstermektedir.

Yapay zekâ sistemlerinin geliştirilmesinde adalet, şeffaflık, veri güvenliği ve kişisel verilerin korunması önemli konulardır.

---

**Geliştiren:** Boran Gözübüyük  
**Öğrenci No:** 250408095  
**Proje:** Yapay Zekâ Etiği ve Önyargı Analizi
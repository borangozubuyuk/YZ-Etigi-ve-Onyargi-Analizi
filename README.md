# Yapay Zekâ Etiği ve Önyargı Analizi

**Hazırlayan:** Boran Gözübüyük  
**Öğrenci Numarası:** 250408095

## Proje Hakkında

Bu proje, yapay zekâ sistemlerinde ortaya çıkabilecek önyargıların ve adaletsiz sonuçların incelenmesi amacıyla hazırlanmıştır.

Çalışmada, bir makine öğrenmesi modeli kullanılarak gelir sınıflandırması yapılmış; modelin farklı cinsiyet ve yaş gruplarındaki performansı karşılaştırılmıştır. Böylece yapay zekâ sistemlerinin farklı demografik gruplar üzerinde aynı başarıyı gösterip göstermediği araştırılmıştır.

Projenin temel amacı, yapay zekâda etik ilkelerin, adaletin ve kişisel verilerin korunmasının önemini uygulamalı olarak incelemektir.

## Kullanılan Teknolojiler

- **Python:** Projenin geliştirilmesi.
- **Pandas:** Veri işleme ve analiz.
- **NumPy:** Sayısal işlemler.
- **Scikit-learn:** Makine öğrenmesi modeli ve performans ölçümleri.
- **Matplotlib:** Grafiklerin oluşturulması.
- **OpenML:** Veri setinin temin edilmesi.

## Kullanılan Veri Seti

Projede OpenML üzerinden alınan **Adult Income** veri seti kullanılmıştır.

Bu veri seti; yaş, eğitim, çalışma durumu ve cinsiyet gibi özelliklerden yararlanarak kişilerin gelir seviyesini sınıflandırmak amacıyla kullanılmaktadır.

Analizde özellikle cinsiyet ve yaş gruplarına göre model performansı incelenmiştir.

## Model ve Analiz Yöntemi

Projede sınıflandırma amacıyla **Lojistik Regresyon (Logistic Regression)** algoritması kullanılmıştır.

Modelin performansını değerlendirmek için aşağıdaki ölçütlerden yararlanılmıştır:

- Accuracy (Doğruluk)
- Error Rate (Hata Oranı)
- Precision (Kesinlik)
- Recall (Duyarlılık)
- F1-Score

Ayrıca modelin cinsiyet ve yaş gruplarına göre doğruluk ve hata oranları karşılaştırılmıştır.

## Analiz Sonuçları

İlk analiz sonucunda modelin genel doğruluk oranı yaklaşık **%84,8**, hata oranı ise **%15,2** olarak elde edilmiştir.

Gruplara göre doğruluk sonuçları:

| Grup | Doğruluk |
|---|---:|
| Kadın | %92,2 |
| Erkek | %81,1 |
| 18–25 yaş | %97,7 |
| 26–35 yaş | %84,8 |
| 36–50 yaş | %79,8 |
| 51 yaş ve üzeri | %80,2 |

Sonuçlar, modelin farklı demografik gruplarda
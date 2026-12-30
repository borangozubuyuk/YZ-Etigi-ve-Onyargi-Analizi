# Proje Geliştirme Notları

**Proje:** Yapay Zekâ Etiği ve Önyargı Analizi  
**Hazırlayan:** Boran Gözübüyük  
**Öğrenci No:** 250408095

## 1. Projenin Amacı

Bu projede yapay zekâ sistemlerinde ortaya çıkabilecek algoritmik önyargıları incelemek amacıyla Adult Income veri seti üzerinde gelir sınıflandırması yapılmıştır.

Modelin cinsiyet ve yaş gruplarındaki performans farklılıkları araştırılmıştır.

## 2. Kullanılan Yöntem

- OpenML üzerinden Adult Income veri seti alınmıştır.
- Eksik veriler uygun doldurma yöntemleriyle işlenmiştir.
- Kategorik veriler sayısal değerlere dönüştürülmüştür.
- Eğitim ve test kümeleri oluşturulmuştur.
- Lojistik Regresyon algoritması kullanılmıştır.
- StandardScaler ile özellik ölçeklendirmesi yapılmıştır.
- Model Scikit-learn Pipeline yapısı ile eğitilmiştir.

## 3. Model İyileştirmesi

İlk model denemelerinde yakınsama uyarısıyla karşılaşılmıştır.

Bu sorunu azaltmak amacıyla sayısal ölçeklendirme uygulanmış ve model Pipeline yapısına alınmıştır.

Son çalıştırmada model 37 iterasyonda yakınsama işlemini tamamlamıştır. Böylece önceki yakınsama uyarısı giderilmiştir.

## 4. Adalet Analizi

İlk aşamada gruplara göre yalnızca doğruluk ve hata oranları incelenmiştir.

Analiz daha sonra genişletilerek aşağıdaki ölçütler eklenmiştir:

- Yanlış Pozitif Oranı (FPR)
- Yanlış Negatif Oranı (FNR)
- Yanlış pozitif sayısı
- Yanlış negatif sayısı
- Gerçek negatif ve gerçek pozitif örneklerin toplamları

Bu ölçütler cinsiyet ve yaş grupları için ayrı ayrı hesaplanmıştır.

## 5. Güncel Genel Sonuçlar

Son çalıştırmada:

- Doğruluk: %85,3
- Hata oranı: %14,7
- Precision: %74,2
- Recall: %58,9
- F1-Score: %65,6
- Yakınsama iterasyonu: 37

## 6. Dikkat Çeken Bulgular

Cinsiyet gruplarında kadınların yanlış pozitif oranı %2,2, erkeklerin ise %9,1 olarak hesaplanmıştır.

Yanlış negatif oranı kadınlarda %51,2, erkeklerde %39,3'tür.

Yaş gruplarında 51 yaş ve üzeri grubun yanlış pozitif oranı %12,3 ile en yüksek değerdedir.

17–25 yaş grubunun yanlış negatif oranı %65,6'dır. Ancak bu gruptaki gerçek pozitif örnek sayısının 32 olması nedeniyle bu oran dikkatli yorumlanmalıdır.

Bu sonuçlar gruplar arasında farklı hata dağılımları bulunduğunu göstermektedir. Tek başına bu farklılıklar ayrımcılığı kanıtlamaz.

## 7. KVKK ve Etik Konular

Projede yaş, cinsiyet, eğitim ve meslek gibi verilerin kullanımı değerlendirilmiştir.

Kişisel verilerin korunması, veri minimizasyonu, erişim kontrolü, algoritmik önyargı ve insan denetimi konuları dikkate alınmıştır.

Gerçek uygulamalarda 6698 sayılı KVKK ve ilgili mevzuata uygun hareket edilmelidir.

## 8. Geliştirilen Dosyalar

Analiz sonuçları `outputs/` klasörüne kaydedilmektedir:

- `genel_sonuclar.csv`
- `grup_sonuclari.csv`
- `kvkk_risk_tablosu.csv`
- `cinsiyet_grafigi.png`
- `yas_grafigi.png`
- `cinsiyet_hata_oranlari.png`
- `yas_hata_oranlari.png`

## 9. Gelecekte Geliştirilebilecek Alanlar

- Farklı makine öğrenmesi algoritmalarının karşılaştırılması.
- Demografik gruplara göre ek adalet ölçütlerinin hesaplanması.
- Veri setindeki olası önyargıların daha ayrıntılı incelenmesi.
- Model sonuçlarının farklı test senaryolarında değerlendirilmesi.

---

**Geliştiren:** Boran Gözübüyük  
**Öğrenci No:** 250408095
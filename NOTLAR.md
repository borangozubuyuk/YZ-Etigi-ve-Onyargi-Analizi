# Proje Geliştirme Notları

**Proje:** Yapay Zekâ Etiği ve Önyargı Analizi  
**Hazırlayan:** Boran Gözübüyük  
**Öğrenci No:** 250408095

## 1. Projenin Amacı

Adult Income veri seti kullanılarak gelir sınıflandırması yapılmış ve modelin yaş ile cinsiyet gruplarındaki performansı incelenmiştir.

## 2. Veri Hazırlama

- OpenML üzerinden veri seti alınmıştır.
- Eksik değerler belirlenmiştir.
- Yaş ve cinsiyet bilgileri grup analizi için saklanmıştır.
- Veri eğitim ve test kümelerine ayrılmıştır.

## 3. Model Geliştirme

Lojistik Regresyon algoritması kullanılmıştır.

Eksik değer doldurma, ölçeklendirme ve kategorik veri dönüştürme işlemleri Pipeline yapısına alınmıştır. Böylece ön işleme adımları yalnızca eğitim verisi üzerinden öğrenilmektedir.

Son çalıştırmada model 74 iterasyonda yakınsamıştır.

## 4. Performans Ölçütleri

- Accuracy
- Error Rate
- Precision
- Recall
- F1-Score
- FPR
- FNR

## 5. Sonuçlar

- Doğruluk: %85,2
- Hata oranı: %14,8
- Precision: %74,1
- Recall: %58,8
- F1-Score: %65,6
- Model iterasyonu: 74

## 6. Adalet Analizi

Kadın ve erkek gruplarında farklı FPR ve FNR oranları gözlemlenmiştir.

Yaş grupları arasında da farklı hata oranları belirlenmiştir. 17–25 yaş grubunda gerçek pozitif örnek sayısı 32 olduğundan bu grubun sonuçları dikkatli yorumlanmalıdır.

## 7. Otomatik Testler

`tests/test_metrics.py` dosyasında üç test bulunmaktadır:

- Grup sayısının kontrolü.
- FPR, FNR ve doğruluk hesaplamalarının kontrolü.
- Adalet özetinin kontrolü.

Son test çalıştırmasında üç test de başarılı olmuştur.

## 8. KVKK ve Etik Konular

Kişisel verilerin korunması, veri minimizasyonu, veri güvenliği ve algoritmik önyargı riskleri değerlendirilmiştir.

## 9. Proje Sınırlılıkları

- Veri seti ABD'ye ait tarihsel verilerden oluşmaktadır.
- Sonuçlar günümüz Türkiye nüfusuna doğrudan genellenemez.
- Grup performans farkları tek başına ayrımcılık kanıtı değildir.
- Bazı gruplardaki örnek sayısı düşüktür.

---

**Geliştiren:** Boran Gözübüyük  
**Öğrenci No:** 250408095
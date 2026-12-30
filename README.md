# YZ Etiği ve Önyargı Analizi

**Hazırlayan:** Boran Gözübüyük  
**Ödev numarası:** 25  
**Ders:** BTO 221 – Bulut Bilişim ve Yapay Zekâ

## Projenin amacı
Bu projede Adult (Census Income) veri setiyle basit bir gelir sınıflandırma modeli eğitilir. Modelin doğruluk ve hata oranları cinsiyet ve yaş gruplarına göre karşılaştırılır. Amaç, gruplar arasında performans farkı olup olmadığını incelemektir. Bu proje gerçek bir işe alım veya kredi kararı vermek için kullanılmaz.

## Veri kaynağı
- Adult / Census Income – OpenML
- https://www.openml.org/search?type=data&status=active&id=1590
- Veri, program ilk kez çalıştırıldığında internet üzerinden indirilir.

## Kurulum
Python 3 kurulu olmalıdır. Terminal'de proje klasörüne girdikten sonra:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

İlk çalıştırmada veri indirileceği için internet bağlantısı gerekir.

## Oluşan çıktılar
Program çalışınca `outputs/` klasörüne şunları kaydeder:
- `genel_sonuclar.csv`: genel doğruluk, hata oranı, precision, recall ve F1.
- `grup_sonuclari.csv`: cinsiyet ve yaş gruplarına göre doğruluk ve hata oranı.
- `cinsiyet_grafigi.png`: cinsiyet gruplarının karşılaştırması.
- `yas_grafigi.png`: yaş gruplarının karşılaştırması.
- `kvkk_risk_tablosu.csv`: beş satırlık risk ve önlem tablosu.

## Sonuçların değerlendirilmesi
Programı çalıştırdıktan sonra `outputs/grup_sonuclari.csv` dosyasındaki değerler karşılaştırılmalıdır. Gruplar arasında fark görülürse bu durum olası önyargı riski olarak tartışılabilir. Tek başına doğruluk farkı ayrımcılığı kanıtlamaz; veri dağılımı ve modelin sınırlılıkları da dikkate alınmalıdır. Gerçek sonuçlar çalıştırma sonrasında rapora eklenmelidir.

## Sınırlılıklar
1. Adult veri seti ABD kaynaklı ve eski bir veri setidir; Türkiye nüfusunu temsil etmez.
2. Veri setindeki geçmiş toplumsal önyargılar modele yansımış olabilir.
3. Sonuçlar seçilen model ve test verisiyle sınırlıdır.
4. Doğruluk ve hata oranı adaletin tüm yönlerini tek başına ölçmez.

## KVKK notu
Tablodaki değerlendirme eğitim amaçlıdır, hukuki görüş değildir. Bir verinin kişisel veya özel nitelikli veri sayılması yürürlükteki mevzuata ve işleme bağlamına göre değerlendirilmelidir. Veri minimizasyonu, amaçla sınırlılık, güvenlik ve insan denetimi önemlidir.

## Akış şeması
`docs/akis_semasi.md` dosyasındadır.

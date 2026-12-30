# Proje Geliştirme Notları

**Proje:** Yapay Zekâ Etiği ve Önyargı Analizi  
**Hazırlayan:** Boran Gözübüyük  
**Öğrenci No:** 250408095

## 1. Projenin Amacı

Bu çalışmada, yapay zekâ sistemlerinde oluşabilecek algoritmik önyargıları incelemek amaçlanmıştır. Bir makine öğrenmesi modeli eğitilmiş ve modelin farklı yaş ve cinsiyet gruplarındaki performansı karşılaştırılmıştır.

## 2. Kullanılan Yöntem

- OpenML üzerinden Adult Income veri seti kullanılmıştır.
- Veri seti model eğitimine uygun şekilde hazırlanmıştır.
- Sınıflandırma için Lojistik Regresyon algoritması tercih edilmiştir.
- Modelin başarısı doğruluk, hata oranı, kesinlik, duyarlılık ve F1-Score değerleriyle değerlendirilmiştir.
- Yaş ve cinsiyet gruplarına göre ayrı performans sonuçları hesaplanmıştır.

## 3. Geliştirme Sürecinde Dikkat Edilenler

- Analiz sonuçlarının tekrar üretilebilir olması hedeflenmiştir.
- Sonuçlar CSV dosyalarına kaydedilmiştir.
- Grafikler kullanılarak grup farklılıkları görselleştirilmiştir.
- Kodun anlaşılır ve kolay çalıştırılabilir olmasına dikkat edilmiştir.

## 4. Karşılaşılan Teknik Konular

Projenin ilk çalıştırılması sırasında OpenML veri setinin indirilmesinde SSL sertifika hatasıyla karşılaşılmıştır. Python sertifikaları güncellendikten sonra veri seti başarıyla indirilmiştir.

Model eğitimi sırasında yakınsama (convergence) uyarısı alınmıştır. İterasyon sayısı artırılmış ve model yeniden çalıştırılmıştır. Proje çalışmakla birlikte bu uyarı, modelin eğitim sürecinin daha fazla iyileştirilebileceğini göstermektedir.

## 5. Sonuçların Değerlendirilmesi

Analizlerde farklı yaş ve cinsiyet gruplarının doğruluk oranları arasında farklılıklar görülmüştür.

Bu farklılıklar, yapay zekâ sistemlerinin yalnızca genel başarı oranına bakılarak değerlendirilmemesi gerektiğini göstermektedir. Bununla birlikte, grup doğrulukları tek başına ayrımcılık olduğunu kanıtlamaz. Daha kapsamlı değerlendirme için farklı hata türleri ve veri setinin yapısı da incelenmelidir.

## 6. KVKK ve Etik Konular

Proje kapsamında kişisel verilerin korunması, veri güvenliği, gizlilik, algoritmik önyargı ve ayrımcılık riski değerlendirilmiştir.

Gerçek uygulamalarda kişisel verilerin işlenmesi sırasında 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) ve ilgili etik ilkeler dikkate alınmalıdır.

## 7. Geliştirilebilecek Alanlar

- Modelin yakınsama uyarısının giderilmesi.
- Farklı makine öğrenmesi algoritmalarının karşılaştırılması.
- Gruplara göre yanlış pozitif ve yanlış negatif oranlarının incelenmesi.
- Daha kapsamlı adalet ölçütlerinin uygulanması.
- Veri setindeki olası eksiklik ve önyargıların araştırılması.

---

**Not:** Bu proje eğitim ve analiz amacıyla hazırlanmıştır. Sonuçlar gerçek kişiler hakkında karar vermek için kullanılmamalıdır.
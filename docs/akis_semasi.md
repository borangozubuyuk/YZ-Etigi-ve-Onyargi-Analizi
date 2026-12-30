# Proje Akış Şeması

```mermaid
flowchart TD
 A[Adult veri setini indir] --> B[Veriyi temizle]
 B --> C[Cinsiyet ve yaş gruplarını ayır]
 C --> D[Eğitim ve test verisine böl]
 D --> E[Logistic Regression modelini eğit]
 E --> F[Tahmin yap]
 F --> G[Genel ve grup metriklerini hesapla]
 G --> H[CSV tablolarını ve grafikleri kaydet]
 H --> I[Önyargı ve KVKK risklerini yorumla]
```

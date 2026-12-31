# Proje Akış Şeması

```mermaid
flowchart TD
    A([Başlangıç]) --> B[Veri setini yükle]
    B --> C[Verileri temizle ve hazırla]
    C --> D[Eğitim ve test verilerini ayır]
    D --> E[Modeli eğit]
    E --> F[Tahminleri oluştur]
    F --> G[Başarı ve hata oranlarını hesapla]
    G --> H[Grafikleri ve sonuçları kaydet]
    H --> I[Önyargı ve KVKK açısından değerlendir]
    I --> J([Bitiş])
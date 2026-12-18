# 📚 BookSearch – Akıllı Kitap Arama Motoru

BookSearch, Zone Indexing, Weighted Zone Scoring ve
parametrik filtreleme yöntemlerini kullanan bir kitap
arama motorudur.

Proje, Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği
dersi kapsamında bireysel olarak geliştirilmiştir.

## 🌐 Canlı Uygulama

BookSearch uygulaması Streamlit Community Cloud
üzerinde yayınlanmıştır.

[📚 BookSearch Canlı Uygulamasını Aç](https://booksearch-isilkktn.streamlit.app/)

Uygulamaya herhangi bir kurulum yapmadan
tarayıcı üzerinden erişebilirsiniz.

## Projenin Özellikleri

- 100 kitaplık veri seti
- Türkçe metin normalizasyonu ve tokenization
- Ters indeks (Inverted Index)
- Ağırlıklı bölge puanlama (Weighted Zone Scoring)
- Kategori, yazar, fiyat ve puan filtreleme
- Eşleşme skoruna göre sıralama
- Fiyat, puan ve kitap adına göre alternatif sıralama
- Streamlit tabanlı kullanıcı arayüzü
- Sayfalama ve temsili kitap kapakları
- Dört farklı ağırlık modeliyle deneysel analiz
- İnternet üzerinden erişilebilir canlı uygulama

## Kullanılan Teknolojiler

- Python 3.14.0
- Streamlit
- Pandas
- NumPy
- Matplotlib
- Git ve GitHub
- Streamlit Community Cloud

## Arama Algoritması

Arama motoru kitapları dört farklı metin bölgesine
ayırarak indekslemektedir.

| Bölge | Ağırlık |
| --- | ---: |
| Kitap adı (Title) | 0.40 |
| Yayınevi (Publisher) | 0.30 |
| Açıklama (Description) | 0.20 |
| Yorum (Review) | 0.10 |

Sorgu kelimeleri normalize edilerek ters indeks
üzerinden aranır. Eşleşen bölgelerin ağırlıkları
toplanır ve benzersiz sorgu kelimesi sayısına bölünür.

Sonuçlar eşleşme skoruna göre azalan sırada listelenir.
Eşit skorlu kitaplar ID numarasına göre sıralanır.

## Kurulum

Python 3.14.0 ve Git kurulu olmalıdır.

### 1. Projeyi klonlayın

```bash
git clone https://github.com/isilkktn/BookSearch.git
cd BookSearch
```

### 2. Sanal ortam oluşturun

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
.venv\Scripts\activate.bat
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Gerekli kütüphaneleri yükleyin

```bash
python -m pip install -r requirements.txt
```

### 4. Uygulamayı çalıştırın

```bash
python -m streamlit run app.py
```

Uygulama tarayıcı üzerinden açılacaktır.

Varsayılan adres:

http://localhost:8501

## Proje Dosya Yapısı

```text
BookSearch/
├── .streamlit/
│   └── config.toml
├── assets/
│   └── banner.png
├── data/
│   └── books.csv
├── experiments/
│   └── queries.json
├── results/
│   ├── detailed_results.csv
│   ├── model_comparison.csv
│   ├── precision_at_5.png
│   ├── precision_at_10.png
│   ├── recall.png
│   ├── mrr.png
│   ├── estimated_ctr.png
│   └── search_time_ms.png
├── .gitignore
├── app.py
├── preprocessing.py
├── search_engine.py
├── test_search.py
├── evaluation.py
├── requirements.txt
└── README.md
```

## Veri Seti

Veri seti data/books.csv dosyasında bulunmaktadır.

100 kitap ve aşağıdaki 9 sütundan oluşmaktadır:

- id
- title
- author
- publisher
- category
- price
- rating
- description
- review

Veri seti proje deposunda bulunmaktadır.
Ek veri indirme işlemi gerekmemektedir.

Proje API anahtarı veya özel ortam değişkeni gerektirmez.
Dosya erişimlerinde göreceli yollar kullanılmaktadır.

Fiyatlar, puanlar ve yorumlar temsilidir.
Yayınevi bilgileri doğrulanmamış olabilir.

## Deneysel Analiz

Dört farklı ağırlık modeli karşılaştırılmıştır.

| Model | Başlık | Yayınevi | Açıklama | Yorum |
| --- | ---: | ---: | ---: | ---: |
| A | 0.40 | 0.30 | 0.20 | 0.10 |
| B | 0.60 | 0.15 | 0.15 | 0.10 |
| C | 0.20 | 0.15 | 0.50 | 0.15 |
| D | 0.25 | 0.25 | 0.25 | 0.25 |

Modeller 24 test sorgusu üzerinden değerlendirilmiştir.

Kullanılan performans metrikleri:

- Precision@5
- Precision@10
- Recall
- Mean Reciprocal Rank (MRR)
- Estimated CTR@10
- Ortalama arama süresi

Deneyleri yeniden çalıştırmak için:

```bash
python evaluation.py
```

Sonuç tabloları ve karşılaştırma grafikleri
results/ klasörüne otomatik olarak kaydedilir.

CTR değerleri gerçek kullanıcı tıklamalarına değil,
varsayımsal bir tıklama modeline dayanmaktadır.

Referans etiketleri veri setine dayalı olarak
oluşturulmuştur.

## Deney Sonuçları

Güncel model karşılaştırma tablosu:

[Model karşılaştırması](results/model_comparison.csv)

[Detaylı deney sonuçları](results/detailed_results.csv)

### Precision@5 Karşılaştırması

![Precision@5](results/precision_at_5.png)

### Precision@10 Karşılaştırması

![Precision@10](results/precision_at_10.png)

### Recall Karşılaştırması

![Recall](results/recall.png)

### MRR Karşılaştırması

![MRR](results/mrr.png)

### Tahmini CTR Karşılaştırması

![CTR](results/estimated_ctr.png)

### Arama Süresi Karşılaştırması

![Search Time](results/search_time_ms.png)

Deneysel değerlendirme sonucunda Model A ve Model D,
MRR ve tahmini CTR metriklerinde aynı performansı
göstermiştir. Projede varsayılan ağırlık modeli olarak
Model A kullanılmaktadır.

## Test

Temel arama testi aşağıdaki komutla çalıştırılabilir:

```bash
python test_search.py
```

Proje, GitHub üzerinden farklı bir klasöre klonlanarak
kurulum ve çalıştırma açısından test edilmiştir.

Ayrıca Streamlit Community Cloud üzerinde yayınlanan
canlı uygulamanın erişim ve arama işlemleri başarıyla
test edilmiştir.

## Sınırlılıklar

- Veri seti 100 kitapla sınırlıdır.
- Gerçek kullanıcı tıklama verisi bulunmamaktadır.
- Kök bulma ve anlamsal arama uygulanmamaktadır.
- Yazım hatalarına tolerans bulunmamaktadır.
- Yazar alanı ağırlıklı metin indeksine dahil değildir,
  ancak yazar filtresi bulunmaktadır.
- Kitap kapakları temsilidir.
- Ana sayfa görseli yapay zekâ ile üretilmiştir.

## Gelecekte Yapılabilecek Geliştirmeler

- Daha büyük ve gerçek kitap veri setleri
- Anlamsal arama
- Türkçe kök bulma
- Otomatik sorgu tamamlama
- Yazım hatası düzeltme
- BM25 algoritmasıyla performans karşılaştırması
- Kitap öneri sistemleri
- Gerçek kullanıcı verileriyle CTR analizi

## Geliştirici

- Ad Soyad: Ferda Işıl Kökten
- Proje Türü: Bireysel Ders Projesi
- Ders: Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği

## Proje Bağlantıları

- [GitHub Proje Deposu](https://github.com/isilkktn/BookSearch)
- [Canlı BookSearch Uygulaması](https://booksearch-isilkktn.streamlit.app/)
[English](README.md) | **Türkçe**

# SmartStock-AI

## Projenin Amacı

SmartStock-AI, geçmiş satış verilerini kullanarak gelecekteki ürün satış miktarlarını tahmin eden bir makine öğrenmesi projesidir.

Projenin amacı, veritabanı ve makine öğrenmesi sistemlerinin çift yönlü entegrasyonunu sağlamaktır. PostgreSQL üzerinden alınan satış verileri işlenerek makine öğrenmesi modelleri eğitilir. Oluşturulan tahminler tekrar veritabanına kaydedilir ve web arayüzü üzerinden kullanıcıya sunulur.

Kullanıcı mağaza, ürün ve tarih aralığı seçerek 91 güne kadar olan satış tahminlerini görüntüleyebilir.

## Kullanılan Teknolojiler

- Python
- PostgreSQL
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- SQLAlchemy
- Psycopg2
- Flask
- HTML
- CSS
- JavaScript
- Chart.js

## Veri Seti

Projede Kaggle Store Item Demand Forecasting Challenge veri seti kullanılmıştır.

Veri setinin özellikleri:

- 913.000 satış kaydı
- 10 mağaza
- 50 ürün
- 500 mağaza-ürün kombinasyonu
- 1 Ocak 2013 – 31 Aralık 2017 tarih aralığı

Veri seti bağlantısı:

https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data

Veri seti GitHub deposuna dahil edilmemiştir. Kaggle üzerinden indirilen `train.csv` dosyası `data/raw/` klasörüne yerleştirilmelidir.

## Sistem Mimarisi

Sistem aşağıdaki aşamalardan oluşmaktadır:

1. Satış verilerinin PostgreSQL veritabanına aktarılması.
2. Verilerin Python ile veritabanından alınması.
3. Veri analizi ve özellik mühendisliği işlemlerinin yapılması.
4. Makine öğrenmesi modellerinin eğitilmesi ve karşılaştırılması.
5. Gelecekteki satış tahminlerinin oluşturulması.
6. Tahminlerin PostgreSQL veritabanına kaydedilmesi.
7. Flask API üzerinden tahminlerin web arayüzüne aktarılması.

Kullanıcının yaptığı her sorguda model yeniden eğitilmez. Daha önce oluşturulan tahminler doğrudan veritabanından alınır.

## Veritabanı Yapısı

| Tablo | Açıklama |
|---|---|
| raw_sales | CSV dosyasından aktarılan ham satış verileri |
| stores | Mağaza bilgileri |
| products | Ürün bilgileri |
| sales | Düzenlenmiş geçmiş satış verileri |
| datasets | Veri seti bilgileri |
| model_runs | Model çalıştırma bilgileri |
| sales_forecasts | Oluşturulan satış tahminleri |

Veritabanında Primary Key, Foreign Key, UNIQUE kısıtlamaları ve B-tree indeksleri kullanılmıştır.

## Özellik Mühendisliği

Modelin geçmiş satış verilerinden öğrenebilmesi için aşağıdaki özellikler oluşturulmuştur:

- Mağaza ve ürün bilgileri
- Ay ve gün bilgileri
- Haftanın günü
- Hafta sonu bilgisi
- 91, 98, 105, 112 ve 364 günlük geçmiş satış değerleri
- 7 ve 28 günlük geçmiş satış ortalamaları

Tahmin süresi 91 gün olarak belirlenmiştir. Özellikler oluşturulurken gelecekteki gerçek satış verilerinin modele aktarılmamasına dikkat edilmiştir.

## Makine Öğrenmesi Modelleri

Proje kapsamında aşağıdaki yöntemler karşılaştırılmıştır:

- Baseline
- Decision Tree Regressor
- Random Forest Regressor
- Ridge Regression
- HistGradientBoostingRegressor

Model karşılaştırmasında 2013–2016 yıllarındaki veriler eğitim, 2017 yılının ilk 91 günlük verileri test amacıyla kullanılmıştır.

Eğitim veri sayısı: 730.500

Test veri sayısı: 45.500

### Model Performans Sonuçları

| Model | MAE | RMSE | WAPE (%) | R² |
|---|---:|---:|---:|---:|
| Baseline | 13.25 | 16.67 | 28.76 | 0.5192 |
| Decision Tree | 6.76 | 8.87 | 14.68 | 0.8640 |
| Random Forest | 6.06 | 7.86 | 13.16 | 0.8932 |
| Ridge Regression | 7.50 | 9.38 | 16.28 | 0.8479 |
| HistGradientBoosting | 6.08 | 7.85 | 13.21 | 0.8934 |

Random Forest ve HistGradientBoosting modelleri birbirine yakın sonuçlar vermiştir. Eğitim süresinin daha kısa olması ve başarılı tahmin sonuçları nedeniyle HistGradientBoosting modeli tercih edilmiştir.

Seçilen model tüm geçmiş satış verileriyle yeniden eğitilerek 1 Ocak 2018 – 1 Nisan 2018 tarihleri arasında toplam 45.500 satış tahmini oluşturulmuştur.

## Veritabanı Performans Analizi

PostgreSQL üzerinde indeks kullanımının sorgu performansına etkisi EXPLAIN ANALYZE ile incelenmiştir.

Her sorgu beş kez çalıştırılarak ortalama süreler hesaplanmıştır.

| Tablo | İndekssiz (ms) | İndeksli (ms) | Hızlanma |
|---|---:|---:|---:|
| sales | 180.265 | 0.286 | 630.30 kat |
| sales_forecasts | 4.4432 | 0.0698 | 63.66 kat |

Elde edilen sonuçlar, test edilen mağaza, ürün ve tarih aralığı sorgularında indeks kullanımının sorgu süresini önemli ölçüde azalttığını göstermektedir.

Bu süreler kullanılan bilgisayara, sorguya ve veritabanı önbelleğinin durumuna göre değişebilir.

## Proje Klasör Yapısı

```text
SmartStock-AI/
├── data/
│   └── raw/
│       └── train.csv
├── sql/
│   ├── schema.sql
│   └── import_data.sql
├── src/
│   ├── api/
│   │   ├── static/
│   │   │   ├── script.js
│   │   │   └── style.css
│   │   ├── templates/
│   │   │   └── index.html
│   │   ├── __init__.py
│   │   └── app.py
│   ├── data/
│   │   ├── create_forecast_tables.py
│   │   ├── data_analysis.py
│   │   ├── data_loader.py
│   │   └── validate_data.py
│   ├── features/
│   │   └── feature_engineering.py
│   └── models/
│       ├── baseline.py
│       ├── compare_models.py
│       ├── decision_tree.py
│       ├── generate_forecasts.py
│       ├── prepare_data.py
│       ├── random_forest.py
│       ├── ridge_model.py
│       └── train_model.py
├── .env.example
├── .gitignore
├── database.py
├── requirements.txt
└── README.md
```

`data/raw/train.csv` dosyası veri seti indirildikten sonra kullanıcı tarafından eklenmelidir.

## Kurulum ve Çalıştırma

Proje Python 3.13 ve PostgreSQL 18 ortamında çalıştırılmıştır.

### 1. Sanal ortam oluşturma

Proje klasöründe aşağıdaki komutu çalıştırın:

```bash
python -m venv .venv
```

macOS ve Linux:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Gerekli kütüphanelerin kurulması

```bash
pip install -r requirements.txt
```

### 3. Veri setinin indirilmesi

Kaggle üzerinden `train.csv` dosyasını indirin ve `data/raw/` klasörüne yerleştirin. Klasör mevcut değilse oluşturun.

### 4. Veritabanının oluşturulması

PostgreSQL üzerinde boş bir `smartstock_db` veritabanı oluşturun.

```sql
CREATE DATABASE smartstock_db;
```

Proje ana klasöründe aşağıdaki terminal komutlarını çalıştırın:

```bash
psql -h localhost -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/schema.sql
```

```bash
psql -h localhost -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

Bu işlemler için PostgreSQL komut satırı aracının (psql) erişilebilir olması gerekir.

SQL dosyaları boş bir veritabanının ilk kurulumu için hazırlanmıştır. Mevcut verilerin bulunduğu veritabanında tekrar çalıştırılmamalıdır.

### 5. Veritabanı bağlantısının ayarlanması

`.env.example` dosyasının bir kopyasını oluşturun ve adını `.env` olarak değiştirin.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Veritabanı şifrenizi ilgili alana yazın.

### 6. Veri kontrolü ve analizi

```bash
python -m src.data.validate_data
```

Veri analizi grafiklerini görüntülemek için:

```bash
python -m src.data.data_analysis
```

### 7. Modellerin karşılaştırılması

```bash
python -m src.models.compare_models
```

Bu adım model performanslarını incelemek için isteğe bağlı olarak çalıştırılabilir.

### 8. Satış tahminlerinin oluşturulması

```bash
python -m src.models.generate_forecasts
```

Model geçmiş satış verileriyle eğitilir ve oluşturulan tahminler PostgreSQL veritabanına kaydedilir.

### 9. Web uygulamasının çalıştırılması

```bash
python -m src.api.app
```

Tarayıcı üzerinden aşağıdaki adrese gidin:

http://127.0.0.1:5000

## Uygulama Özellikleri

- Mağaza ve ürün seçimi
- Tarih aralığı seçimi
- 91 güne kadar satış tahmini
- Grafik üzerinden tahminlerin görüntülenmesi
- Tablo üzerinden günlük tahminlerin incelenmesi
- Toplam, ortalama, maksimum ve minimum satış tahmini
- Tahminlerin CSV formatında indirilmesi

## API Endpointleri

| Endpoint | Açıklama |
|---|---|
| /api/health | API durum kontrolü |
| /api/forecast-period | Tahmin tarih aralığı |
| /api/stores | Mağazaların listelenmesi |
| /api/products | Seçilen mağazanın ürünleri |
| /api/forecasts | Satış tahminlerinin getirilmesi |

## Gelecekte Yapılabilecek Geliştirmeler

- Farklı veri setlerinin desteklenmesi
- Farklı mağaza ve ürün sayılarına uyum sağlanması
- Eğitim ve test tarihlerinin dinamik olarak belirlenmesi
- Tahmin süresinin 6 ay veya 1 yıla çıkarılması
- Yeni satış verileri geldikçe modelin otomatik güncellenmesi

## Geliştirici

Enes Cebeci

Biruni Üniversitesi – Yazılım Mühendisliği

Veritabanı Yönetim Sistemleri Dersi Projesi
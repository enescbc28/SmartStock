
[English](README.md) | **Türkçe**

# SmartStock-AI

## Proje Hakkında

SmartStock-AI, geçmiş satış verilerini kullanarak gelecekteki ürün satışlarını tahmin eden bir makine öğrenmesi projesidir.

Projenin temel amacı, ilişkisel veritabanı ile makine öğrenmesi modelleri arasında çift yönlü entegrasyon sağlamaktır. Geçmiş satış verileri PostgreSQL veritabanından alınmakta, işlenmekte ve makine öğrenmesi modellerinin eğitiminde kullanılmaktadır. Üretilen tahminler tekrar veritabanına kaydedilmekte ve web arayüzü üzerinden kullanıcıya sunulmaktadır.

Kullanıcılar mağaza, ürün ve tarih aralığı seçerek 91 güne kadar satış tahminlerini görüntüleyebilmektedir.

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
- Docker
- Docker Compose
- Postman

## Veri Seti

Projede Kaggle Store Item Demand Forecasting Challenge veri seti kullanılmıştır.

Veri setinin özellikleri:

- 913.000 satış kaydı
- 10 mağaza
- 50 ürün
- 500 mağaza-ürün kombinasyonu
- Tarih aralığı: 1 Ocak 2013 – 31 Aralık 2017

Veri seti bağlantısı:

https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data

Veri seti GitHub deposuna dahil edilmemiştir. Kaggle üzerinden `train.csv` dosyası indirilerek `data/raw/` klasörüne yerleştirilmelidir.

## Sistem Mimarisi

Sistem aşağıdaki aşamalardan oluşmaktadır:

1. Geçmiş satış verilerinin PostgreSQL veritabanına aktarılması.
2. Python kullanılarak verilerin veritabanından alınması.
3. Veri analizi ve özellik mühendisliği işlemlerinin gerçekleştirilmesi.
4. Makine öğrenmesi modellerinin eğitilmesi ve karşılaştırılması.
5. Gelecekteki satış tahminlerinin üretilmesi.
6. Üretilen tahminlerin PostgreSQL veritabanına kaydedilmesi.
7. Tahminlerin Flask API ve web arayüzü üzerinden kullanıcıya sunulması.

Her kullanıcı isteğinde model yeniden eğitilmemektedir. Önceden üretilen tahminler doğrudan veritabanından alınmaktadır.

## Proje Diyagramları

### Sistem Mimari Diyagramı

Sistem mimari diyagramı, web arayüzü, Flask API, PostgreSQL veritabanı ve makine öğrenmesi bileşenleri arasındaki iletişimi göstermektedir.

![Sistem Mimarisi](docs/architecture.png)

### Veritabanı ER Diyagramı

ER diyagramı, veritabanında bulunan tabloları, sütunları, veri tiplerini, birincil anahtarları, yabancı anahtarları ve tablolar arasındaki ilişkileri göstermektedir.

![Veritabanı ER Diyagramı](docs/er_diagram.png)

### Uçtan Uca İş Akışı Diyagramı

İş akışı diyagramı, veri setinin sisteme aktarılmasından satış tahminlerinin web arayüzünde gösterilmesine kadar gerçekleştirilen işlemleri göstermektedir.

![Uçtan Uca İş Akışı](docs/workflow.png)

## Veritabanı Yapısı

| Tablo | Açıklama |
|---|---|
| raw_sales | CSV dosyasından aktarılan ham satış verileri |
| stores | Mağaza bilgileri |
| products | Ürün bilgileri |
| sales | Düzenlenmiş geçmiş satış verileri |
| datasets | Veri seti bilgileri |
| model_runs | Model çalışma bilgileri |
| sales_forecasts | Üretilen satış tahminleri |

Veritabanında birincil anahtarlar, yabancı anahtarlar, benzersizlik kısıtlamaları ve B-tree indeksleri kullanılmaktadır.

## Özellik Mühendisliği

Makine öğrenmesi modellerinin eğitiminde aşağıdaki özellikler kullanılmaktadır:

- Mağaza ve ürün bilgileri
- Ay ve gün bilgileri
- Haftanın günü
- Hafta sonu bilgisi
- 91, 98, 105, 112 ve 364 günlük geçmiş satış değerleri
- Kaydırılmış 7 ve 28 günlük hareketli satış ortalamaları

Tahmin ufku 91 gün olarak belirlenmiştir. Gelecekteki satış bilgilerinin model eğitimine sızmasını önlemek amacıyla özellikler geçmiş veriler kullanılarak oluşturulmuştur.

## Makine Öğrenmesi Modelleri

Projede aşağıdaki yöntemler karşılaştırılmıştır:

- Baseline
- Decision Tree Regressor
- Random Forest Regressor
- Ridge Regression
- HistGradientBoostingRegressor

2013–2016 yılları arasındaki geçmiş satış verileri eğitim için, 2017 yılının ilk 91 günlük verileri ise test için kullanılmıştır.

- Eğitim veri sayısı: 730.500
- Test veri sayısı: 45.500

### Model Performans Sonuçları

| Model | MAE | RMSE | WAPE (%) | R² |
|---|---:|---:|---:|---:|
| Baseline | 13.25 | 16.67 | 28.76 | 0.5192 |
| Decision Tree | 6.76 | 8.87 | 14.68 | 0.8640 |
| Random Forest | 6.06 | 7.86 | 13.16 | 0.8932 |
| Ridge Regression | 7.50 | 9.38 | 16.28 | 0.8479 |
| HistGradientBoosting | 6.08 | 7.85 | 13.21 | 0.8934 |

Random Forest ve HistGradientBoosting modelleri birbirine yakın tahmin sonuçları elde etmiştir. Daha kısa eğitim süresi ve başarılı tahmin performansı nedeniyle HistGradientBoosting modeli tercih edilmiştir.

### Nihai Satış Tahminlerinin Üretilmesi

Seçilen model tüm geçmiş satış verileri kullanılarak yeniden eğitilmiştir.

- Eğitim dönemi: 1 Ocak 2013 – 31 Aralık 2017
- Tahmin dönemi: 1 Ocak 2018 – 1 Nisan 2018
- Tahmin ufku: 91 gün
- Toplam tahmin sayısı: 45.500

Üretilen tahminler `sales_forecasts` tablosuna kaydedilmiştir.

## Veritabanı Performans Analizi

PostgreSQL üzerinde indeks kullanımının sorgu performansına etkisi EXPLAIN ANALYZE ile incelenmiştir.

Her sorgu beş kez çalıştırılarak ortalama süreler hesaplanmıştır.

| Tablo | İndekssiz (ms) | İndeksli (ms) | Hızlanma |
|---|---:|---:|---:|
| sales | 180.265 | 0.286 | 630.30 kat |
| sales_forecasts | 4.4432 | 0.0698 | 63.66 kat |

Elde edilen sonuçlar, test edilen mağaza, ürün ve tarih aralığı sorgularında indeks kullanımının sorgu süresini önemli ölçüde azalttığını göstermektedir.

sales_forecasts tablosunda indeks kullanılmadan gerçekleştirilen sorgu performansını ölçmek için indeks tabanlı tarama yöntemleri geçici olarak devre dışı bırakılmıştır.

Bu süreler kullanılan bilgisayara, sorguya ve veritabanı önbelleğinin durumuna göre değişebilir.

## Web Uygulaması

Web uygulaması üzerinden kullanıcılar aşağıdaki işlemleri gerçekleştirebilmektedir:

- Mağaza seçimi.
- Ürün seçimi.
- Tahmin dönemi içerisinde tarih aralığı seçimi.
- Günlük satış tahminlerinin görüntülenmesi.
- Tahminlerin grafik üzerinde gösterilmesi.
- Tahmin sonuçlarının tablo üzerinde görüntülenmesi.
- Toplam, ortalama, minimum ve maksimum tahmin değerlerinin görüntülenmesi.
- Tahmin sonuçlarının CSV formatında indirilmesi.

Web arayüzü Flask REST API ile iletişim kurmaktadır. Tahmin sonuçları PostgreSQL veritabanından alınmakta ve JSON formatında web arayüzüne gönderilmektedir.

## Proje Klasör Yapısı

```text
SmartStock-AI/
├── data/
│   └── raw/
│       └── train.csv
├── docs/
│   ├── architecture.png
│   ├── er_diagram.png
│   └── workflow.png
├── postman/
│   └── SmartStock.postman_collection.json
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
├── .dockerignore
├── .env.example
├── .gitignore
├── database.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── OKUBENI.md
└── README.md
```

`data/raw/train.csv` dosyası veri seti indirildikten sonra kullanıcı tarafından eklenmelidir.

## Kurulum ve Çalıştırma

Proje Python 3.13 ve PostgreSQL 18 ortamında çalıştırılmıştır.

Proje hem lokal ortamda hem de Docker kullanılarak çalıştırılabilir. Aşağıdaki iki kurulum yönteminden biri tercih edilebilir.

## Yöntem 1: Lokal Kurulum

### 1. Projenin indirilmesi

```bash
git clone https://github.com/enescbc28/SmartStock.git
cd SmartStock
```

### 2. Sanal ortam oluşturma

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

### 3. Gerekli kütüphanelerin kurulması

```bash
pip install -r requirements.txt
```

### 4. Veri setinin indirilmesi

Kaggle üzerinden `train.csv` dosyasını indirin ve `data/raw/` klasörüne yerleştirin. Klasör mevcut değilse oluşturun.

### 5. Veritabanının oluşturulması

PostgreSQL üzerinde `smartstock_db` isimli boş bir veritabanı oluşturun.

```sql
CREATE DATABASE smartstock_db;
```

Proje ana klasöründe aşağıdaki terminal komutlarını çalıştırın:

```bash
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/schema.sql
```

```bash
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

PostgreSQL komut satırı aracının (psql) kullanılabilir olması gerekmektedir.

macOS üzerinde psql PATH içerisinde bulunmuyorsa tam kurulum yolu kullanılabilir:

```bash
/Library/PostgreSQL/18/bin/psql
```

Bu SQL dosyaları boş bir veritabanının ilk kurulumu için hazırlanmıştır. Proje verilerinin bulunduğu bir veritabanında tekrar çalıştırılmamalıdır.

### 6. Veritabanı bağlantısının yapılandırılması

`.env.example` dosyasının bir kopyasını oluşturun ve adını `.env` olarak değiştirin.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

`your_password` yerine PostgreSQL şifrenizi yazın.

### 7. Veri doğrulama ve analiz işlemleri

```bash
python -m src.data.validate_data
```

Veri analizi grafiklerini görüntülemek için:

```bash
python -m src.data.data_analysis
```

### 8. Makine öğrenmesi modellerinin karşılaştırılması

```bash
python -m src.models.compare_models
```

Bu adım isteğe bağlıdır ve modellerin performanslarını karşılaştırmak için kullanılabilir.

### 9. Satış tahminlerinin üretilmesi

```bash
python -m src.models.generate_forecasts
```

Model geçmiş satış verileri kullanılarak eğitilir ve üretilen tahminler PostgreSQL veritabanına kaydedilir.

### 10. Web uygulamasının çalıştırılması

```bash
python -m src.api.app
```

Tarayıcı üzerinden aşağıdaki adresi açın:

http://127.0.0.1:5000

Uygulamayı kapatmak için terminalde `Ctrl+C` tuşlarına basın.

## Yöntem 2: Docker ile Kurulum ve Çalıştırma

Proje Docker ve Docker Compose kullanılarak da çalıştırılabilir.

Docker Compose iki ayrı servisi yönetmektedir:

- db: PostgreSQL 18 veritabanı
- app: Python 3.13 ve Flask uygulaması

Dockerfile uygulamanın çalışma ortamını tanımlarken Docker Compose servisleri, ağ bağlantısını, portları, ortam değişkenlerini ve kalıcı veritabanı depolamasını yönetmektedir.

### Gereksinimler

- Docker Desktop veya Docker Engine
- Docker Compose
- İlk CSV aktarımı için PostgreSQL komut satırı aracı (psql)
- Kaggle train.csv veri seti

Aşağıdaki komutları çalıştırmadan önce Docker'ın açık olduğundan emin olun.

### 1. Projenin hazırlanması

Proje daha önce indirilmediyse aşağıdaki komutları çalıştırın:

```bash
git clone https://github.com/enescbc28/SmartStock.git
cd SmartStock
```

Kaggle üzerinden `train.csv` dosyasını indirin ve `data/raw/` klasörüne yerleştirin.

`.env.example` dosyasının bir kopyasını oluşturun ve adını `.env` olarak değiştirin.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

`your_password` yerine veritabanı şifrenizi yazın.

Docker Compose, uygulama container'ının veritabanı bağlantı ayarlarını otomatik olarak yapılandırır.

Veritabanı bağlantı bilgilerinin korunması amacıyla `.env` dosyası GitHub deposuna ve Docker imajına dahil edilmemektedir.

### 2. Docker imajının oluşturulması

```bash
docker compose config --quiet
```

```bash
docker compose build
```

Uygulama imajı Python 3.13 ve `requirements.txt` dosyasında bulunan kütüphaneler kullanılarak oluşturulur.

### 3. PostgreSQL container'ının başlatılması

```bash
docker compose up -d db
```

Container durumunu kontrol edin:

```bash
docker compose ps
```

Veritabanı container'ının healthy durumuna gelmesini bekleyin.

### 4. Veritabanı tablolarının oluşturulması

```bash
docker compose exec -T db psql -U postgres -d smartstock_db -v ON_ERROR_STOP=1 < sql/schema.sql
```

Bu komut veritabanı tablolarını, kısıtlamaları, ilişkileri ve indeksleri oluşturur.

Veritabanı tablolarını kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "\dt"
```

### 5. Geçmiş satış verilerinin aktarılması

Proje ana klasöründe aşağıdaki komutu çalıştırın:

```bash
psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

macOS üzerinde psql PATH içerisinde bulunmuyorsa:

```bash
/Library/PostgreSQL/18/bin/psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

`.env` dosyasında tanımlanan veritabanı şifresini girin.

PostgreSQL container içerisinde 5432, ana bilgisayar üzerinde ise 5433 portunu kullanmaktadır.

Aktarılan verileri kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales;"
```

Beklenen sonuç: 913000

Veritabanı tablolarının oluşturulması ve veri aktarımı işlemleri yalnızca boş bir veritabanının ilk kurulumunda gerçekleştirilmelidir.

### 6. Satış tahminlerinin üretilmesi

```bash
docker compose run --rm app python -m src.models.generate_forecasts
```

Bu komut makine öğrenmesi işlemlerini geçici bir uygulama container'ı içerisinde çalıştırır ve üretilen tahminleri PostgreSQL veritabanına kaydeder.

Üretilen tahminleri kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales_forecasts;"
```

İlk başarılı tahmin üretiminden sonra beklenen sonuç: 45500

### 7. Uygulamanın başlatılması

```bash
docker compose up -d
```

Çalışan container'ları kontrol etmek için:

```bash
docker compose ps
```

Web uygulaması:

http://127.0.0.1:5000

API çalışma kontrolü:

http://127.0.0.1:5000/api/health

### 8. Uygulamanın durdurulması ve yeniden başlatılması

Container'ları durdurmak ve kaldırmak için:

```bash
docker compose down
```

Uygulamayı yeniden başlatmak için:

```bash
docker compose up -d
```

PostgreSQL verileri isimlendirilmiş bir Docker volume içerisinde kalıcı olarak saklanmaktadır. Normal yeniden başlatma işlemlerinden sonra geçmiş satış verilerinin tekrar aktarılmasına veya tahminlerin yeniden üretilmesine gerek yoktur.

Docker veritabanındaki verileri silmek istemiyorsanız `docker compose down -v` komutunu kullanmayın.

### 9. Kod değişikliklerinden sonra imajın yeniden oluşturulması

```bash
docker compose up -d --build
```

### 10. Uygulama loglarının görüntülenmesi

```bash
docker compose logs app
```

### Docker Port Yapılandırması

| Servis | Ana Bilgisayar Portu | Container Portu |
|---|---:|---:|
| Flask | 5000 | 5000 |
| PostgreSQL | 5433 | 5432 |

Docker kurulumu macOS üzerinde test edilmiştir.

Lokal Flask uygulaması ile Docker içerisindeki Flask uygulamasını aynı anda 5000 portunda çalıştırmayın.

Web arayüzünde Chart.js kütüphanesi CDN üzerinden kullanılmaktadır. Bu nedenle grafik kütüphanesinin yüklenmesi için internet bağlantısı gerekmektedir.

## REST API Endpointleri

Temel adres:

http://127.0.0.1:5000

| Metot | Endpoint | Açıklama |
|---|---|---|
| GET | /api/health | API'nin çalışıp çalışmadığını kontrol eder |
| GET | /api/forecast-period | Kullanılabilir tahmin dönemini döndürür |
| GET | /api/stores | Kullanılabilir mağazaları döndürür |
| GET | /api/products?store_id=1 | Seçilen mağazaya ait ürünleri döndürür |
| GET | /api/forecasts | Seçilen parametrelere göre tahminleri döndürür |

### Örnek Tahmin İsteği

```text
GET /api/forecasts?store_id=1&product_id=3&start_date=2018-01-01&end_date=2018-01-10
```

API üzerinde mağaza ve ürün numaraları, tarih formatları, tarih aralıkları ve kullanılabilir tahmin dönemi kontrol edilmektedir.

Geçerli isteklerde tahmin sonuçları JSON formatında döndürülmektedir.

Geçersiz isteklerde uygun HTTP durum kodu ve hata mesajı döndürülmektedir.

## Postman ile API Testleri

REST API, web arayüzünden bağımsız olarak Postman kullanılarak test edilmiştir.

Hem başarılı hem de geçersiz istekler için testler oluşturulmuştur.

Postman koleksiyonu GitHub deposuna eklenmiştir:

[SmartStock Postman Koleksiyonu](postman/SmartStock.postman_collection.json)

### Test Senaryoları

| Test | Beklenen HTTP Durum Kodu | Kontrol Sayısı |
|---|---:|---:|
| Health Check | 200 | 2 |
| Forecast Period | 200 | 3 |
| Get Stores | 200 | 3 |
| Get Products | 200 | 3 |
| Get Forecasts | 200 | 7 |
| Invalid Store | 400 | 2 |
| Invalid Product | 400 | 2 |
| Invalid Date Range | 400 | 2 |
| Out of Range Date | 400 | 2 |

### Test Kapsamı

- HTTP durum kodları
- JSON cevap yapısı
- Mağaza ve ürün listeleri
- Tahmin dönemi
- Döndürülen tahmin sayısı
- Tahmin tarihleri
- Tahmin değerlerinin negatif olmaması
- Geçersiz istek parametreleri
- Hata mesajları

### Postman Testlerinin Çalıştırılması

1. Flask uygulamasını lokal ortamda veya Docker ile başlatın.
2. Postman uygulamasını açın.
3. `postman/SmartStock.postman_collection.json` dosyasını içe aktarın.
4. SmartStock koleksiyonunu seçin.
5. Collection Runner bölümünü açın.
6. Tüm istekleri çalıştırın.

Beklenen sonuçlar:

- Toplam istek sayısı: 9
- Pozitif test senaryosu: 5
- Negatif test senaryosu: 4
- Toplam kontrol sayısı: 26
- Başarılı kontrol sayısı: 26
- Başarısız kontrol sayısı: 0

Bu testler API'nin çalışma durumunu ve istek doğrulama işlemlerini kontrol etmektedir. Makine öğrenmesi modelinin tahmin performansı regresyon metrikleri kullanılarak ayrı olarak değerlendirilmektedir.

## Gelecekte Yapılabilecek Geliştirmeler

- Dinamik tahmin sürelerinin desteklenmesi.
- Altı aylık ve bir yıllık satış tahminlerinin üretilmesi.
- Yeni eklenen mağaza ve ürünlerin desteklenmesi.
- Yeni geçmiş satış verileri ile modellerin otomatik güncellenmesi.
- Veritabanı kısıtlamalarının ve ilişkilerinin geliştirilmesi.
- Kullanıcı kimlik doğrulama ve yetkilendirme işlemlerinin eklenmesi.
- Model izleme ve dağıtım süreçlerinin geliştirilmesi.

## Geliştirici

Enes Cebeci

Yazılım Mühendisliği Öğrencisi

Biruni Üniversitesi

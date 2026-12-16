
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
- 91 gün kaydırılmış 7 ve 28 günlük hareketli satış ortalamaları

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
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/schema.sql
```

```bash
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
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

### 1. Veri setinin ve ortam değişkenlerinin hazırlanması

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

Proje ana klasöründe aşağıdaki komutları çalıştırın:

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

Oluşturulan tabloları kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "\dt"
```

Toplam 7 veritabanı tablosunun listelenmesi beklenmektedir.

### 5. Satış verilerinin aktarılması

```bash
psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

`.env` dosyasında belirlenen veritabanı şifresini girin.

psql komutu terminalde doğrudan erişilebilir değilse kurulumun tam dosya yolu kullanılabilir. Örneğin macOS üzerinde EDB yükleyicisi ile kurulan PostgreSQL 18 için:

```bash
/Library/PostgreSQL/18/bin/psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

Toplam 913.000 geçmiş satış kaydı PostgreSQL veritabanına aktarılır.

Aktarılan satış kayıtlarını kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales;"
```

Beklenen sonuç 913000 değeridir.

Tablo oluşturma ve veri aktarma scriptleri yalnızca boş bir veritabanının ilk kurulumu sırasında çalıştırılmalıdır.

### 6. Satış tahminlerinin oluşturulması

```bash
docker compose run --rm app python -m src.models.generate_forecasts
```

Bu komut geçici bir uygulama container'ı oluşturur.

Makine öğrenmesi modeli PostgreSQL container'ından geçmiş satış verilerini alır, özellik mühendisliği işlemlerini gerçekleştirir, HistGradientBoosting modelini eğitir ve oluşturulan tahminleri tekrar veritabanına kaydeder.

Oluşturulan tahminleri kontrol etmek için:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales_forecasts;"
```

İlk başarılı tahmin üretiminden sonra beklenen sonuç 45500 değeridir.

### 7. Uygulamanın çalıştırılması

```bash
docker compose up -d
```

Çalışan container'ları kontrol edin:

```bash
docker compose ps
```

PostgreSQL ve Flask container'larının çalışıyor olması gerekir.

Tarayıcı üzerinden aşağıdaki adrese gidin:

http://127.0.0.1:5000

Uygulama container'ları Docker Desktop üzerinden de görüntülenebilir.

### 8. Uygulamanın kapatılması ve yeniden başlatılması

Uygulamayı kapatmak için:

```bash
docker compose down
```

Uygulamayı yeniden başlatmak için:

```bash
docker compose up -d
```

Veritabanı verileri `postgres_data` isimli Docker volume içerisinde saklanmaktadır.

Uygulama her başlatıldığında tabloların yeniden oluşturulmasına, verilerin tekrar aktarılmasına veya modelin yeniden eğitilmesine gerek yoktur.

Docker veritabanı volume'ünü ve içerisindeki verileri silmek istemediğiniz sürece `docker compose down -v` komutunu kullanmayın.

Uygulamanın kaynak kodlarında veya kütüphanelerinde değişiklik yapıldığında Docker imajını yeniden oluşturmak için:

```bash
docker compose up -d --build
```

### Docker Servis Yapılandırması

| Servis | Container Portu | Bilgisayar Portu |
|---|---:|---:|
| PostgreSQL | 5432 | 5433 |
| Flask | 5000 | 5000 |

Flask uygulaması Docker ağı üzerinden `db` servis adı ve `5432` portunu kullanarak PostgreSQL veritabanına bağlanmaktadır.

Docker içerisindeki veritabanı lokal PostgreSQL veritabanından bağımsızdır.

Dışarıya açılan iki port da lokal bilgisayar ile sınırlandırılmıştır. Lokal Flask uygulaması ile Docker içerisindeki Flask uygulaması aynı anda 5000 portunda çalıştırılmamalıdır.

Docker kurulumu, veritabanı kurulumu, veri aktarımı, model eğitimi, tahmin üretimi, web uygulaması ve uygulamanın yeniden başlatılması macOS ortamında başarıyla test edilmiştir.

## Uygulama Özellikleri

- Mağaza ve ürün seçimi
- Tarih aralığı seçimi
- 91 güne kadar satış tahmini
- Grafik üzerinden tahminlerin görüntülenmesi
- Tablo üzerinden günlük tahminlerin incelenmesi
- Toplam, ortalama, maksimum ve minimum satış tahmini
- Tahminlerin CSV formatında indirilmesi

Tahmin grafiklerinin oluşturulması için Chart.js kullanılmaktadır. Chart.js kütüphanesinin CDN üzerinden yüklenebilmesi için internet bağlantısı gereklidir.

## API Endpointleri

| Endpoint | HTTP Metodu | Açıklama |
|---|---|---|
| /api/health | GET | API durum kontrolü |
| /api/forecast-period | GET | Tahmin tarih aralığı |
| /api/stores | GET | Mağazaların listelenmesi |
| /api/products | GET | Seçilen mağazanın ürünleri |
| /api/forecasts | GET | Satış tahminlerinin getirilmesi |

Örnek API isteği:

```text
http://127.0.0.1:5000/api/forecasts?store_id=1&product_id=3&start_date=2018-01-01&end_date=2018-01-10
```

Bu istek birinci mağazanın üçüncü ürününe ait 10 günlük satış tahminini getirir.

## Postman ile API Testleri

REST API, Postman kullanılarak web arayüzünden bağımsız olarak test edilmiştir.

Proje kapsamında 5 pozitif ve 4 negatif olmak üzere toplam 9 test senaryosu hazırlanmıştır.

HTTP durum kodlarının, döndürülen verilerin, mağaza ve ürün numaralarının, tahmin tarihlerinin, tahmin değerlerinin ve hata mesajlarının doğrulanması için otomatik test kodları oluşturulmuştur.

### Test Senaryoları

| Test | Beklenen HTTP Durum Kodu | Kontrol Sayısı |
|---|---:|---:|
| API durum kontrolü | 200 | 2 |
| Tahmin dönemi | 200 | 3 |
| Mağazaların getirilmesi | 200 | 3 |
| Ürünlerin getirilmesi | 200 | 3 |
| Satış tahminlerinin getirilmesi | 200 | 7 |
| Geçersiz mağaza numarası | 400 | 2 |
| Geçersiz ürün numarası | 400 | 2 |
| Geçersiz tarih sıralaması | 400 | 2 |
| Tahmin dönemi dışındaki tarih | 400 | 2 |
| Toplam | | 26 |

Pozitif testlerde geçerli API isteklerinin beklenen verileri döndürmesi kontrol edilmektedir.

Negatif testlerde hatalı parametrelerin API tarafından reddedilmesi ve uygun hata mesajlarının döndürülmesi kontrol edilmektedir.

Negatif testlerde HTTP 400 durum kodunun alınması beklenen bir sonuçtur. Otomatik kontroller başarılı olduğu sürece bu durum testin başarısız olduğu anlamına gelmez.

### Postman Testlerinin Çalıştırılması

1. Uygulamayı Docker Compose veya lokal kurulum yöntemi ile başlatın.
2. Postman uygulamasını açın.
3. Import seçeneğine tıklayın.
4. `postman/SmartStock.postman_collection.json` dosyasını içe aktarın.
5. SmartStock koleksiyonunu seçin.
6. Collection Runner ekranını açın.
7. Dokuz isteğin tamamını seçerek koleksiyonu çalıştırın.

API aşağıdaki adreste çalışıyor olmalıdır:

http://127.0.0.1:5000

Postman koleksiyon dosyası proje içerisinde aşağıdaki konumda bulunmaktadır:

```text
postman/SmartStock.postman_collection.json
```

Koleksiyon dosyası API isteklerini, sorgu parametrelerini ve otomatik test kodlarını içermektedir.

### Beklenen Test Sonuçları

- Toplam API test senaryosu: 9
- Pozitif test senaryosu: 5
- Negatif test senaryosu: 4
- Toplam otomatik kontrol: 26
- Beklenen başarılı kontrol: 26
- Beklenen başarısız kontrol: 0
- Beklenen başarı oranı: %100

Testler mevcut veri setine, mağaza ve ürün sayılarına ve tahmin dönemine göre hazırlanmıştır. Bu bilgiler değiştiğinde ilgili testlerin beklenen değerleri de güncellenmelidir.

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

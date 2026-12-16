
**English** | [Türkçe](OKUBENI.md)

# SmartStock-AI

## Project Overview

SmartStock-AI is a machine learning project that predicts future product sales using historical sales data.

The main objective is to provide two-way integration between a relational database and machine learning models. Historical sales data is retrieved from PostgreSQL, processed, and used to train machine learning models. The generated forecasts are stored back in the database and displayed through a web interface.

Users can select a store, product, and date range to view sales forecasts for up to 91 days.

## Technologies Used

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

## Dataset

This project uses the Kaggle Store Item Demand Forecasting Challenge dataset.

Dataset characteristics:

- 913,000 sales records
- 10 stores
- 50 products
- 500 store-product combinations
- Date range: January 1, 2013 – December 31, 2017

Dataset link:

https://www.kaggle.com/competitions/demand-forecasting-kernels-only/data

The dataset is not included in this repository. Download `train.csv` from Kaggle and place it in the `data/raw/` directory.

## System Architecture

The system consists of the following stages:

1. Importing historical sales data into PostgreSQL.
2. Retrieving data from the database using Python.
3. Performing data analysis and feature engineering.
4. Training and comparing machine learning models.
5. Generating future sales forecasts.
6. Storing the generated forecasts in PostgreSQL.
7. Displaying forecasts through a Flask API and web interface.

The model is not retrained for every user request. Previously generated forecasts are retrieved directly from the database.

## Database Structure

| Table | Description |
|---|---|
| raw_sales | Raw sales data imported from the CSV file |
| stores | Store information |
| products | Product information |
| sales | Structured historical sales data |
| datasets | Dataset information |
| model_runs | Model execution information |
| sales_forecasts | Generated sales forecasts |

Primary keys, foreign keys, unique constraints, and B-tree indexes are used in the database.

## Feature Engineering

The following features are used to train the machine learning models:

- Store and product information
- Month and day
- Day of the week
- Weekend indicator
- Sales lag features of 91, 98, 105, 112, and 364 days
- Shifted rolling sales averages of 7 and 28 days

The forecast horizon is set to 91 days. Features are generated using historical information to prevent future sales data from leaking into the model.

## Machine Learning Models

The following methods were compared:

- Baseline
- Decision Tree Regressor
- Random Forest Regressor
- Ridge Regression
- HistGradientBoostingRegressor

Historical data from 2013 to 2016 was used for training. The first 91 days of 2017 were used for testing.

Training samples: 730,500

Testing samples: 45,500

### Model Performance Results

| Model | MAE | RMSE | WAPE (%) | R² |
|---|---:|---:|---:|---:|
| Baseline | 13.25 | 16.67 | 28.76 | 0.5192 |
| Decision Tree | 6.76 | 8.87 | 14.68 | 0.8640 |
| Random Forest | 6.06 | 7.86 | 13.16 | 0.8932 |
| Ridge Regression | 7.50 | 9.38 | 16.28 | 0.8479 |
| HistGradientBoosting | 6.08 | 7.85 | 13.21 | 0.8934 |

Random Forest and HistGradientBoosting achieved similar prediction results. HistGradientBoosting was selected because of its shorter training time and competitive prediction performance.

The selected model was retrained using all historical sales data. A total of 45,500 sales forecasts were generated for January 1, 2018 – April 1, 2018.

## Database Performance Analysis

The effect of database indexing on query performance was evaluated using PostgreSQL EXPLAIN ANALYZE.

Each query was executed five times, and the average execution times were calculated.

| Table | Without Index (ms) | With Index (ms) | Speedup |
|---|---:|---:|---:|
| sales | 180.265 | 0.286 | 630.30x |
| sales_forecasts | 4.4432 | 0.0698 | 63.66x |

The results show that indexing significantly reduced execution times for the tested store, product, and date range queries.

Execution times may vary depending on hardware, query conditions, and database caching.

## Project Structure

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

The `data/raw/train.csv` file must be downloaded and added manually.

## Installation and Usage

The project was run using Python 3.13 and PostgreSQL 18.

The project supports both local installation and Docker installation. Choose one of the following methods.

## Method 1: Local Installation

### 1. Create a virtual environment

Run the following command in the project root directory:

```bash
python -m venv .venv
```

macOS and Linux:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Download the dataset

Download `train.csv` from Kaggle and place it in the `data/raw/` directory. Create the directory if it does not exist.

### 4. Create the database

Create an empty PostgreSQL database named `smartstock_db`.

```sql
CREATE DATABASE smartstock_db;
```

Run the following terminal commands from the project root directory:

```bash
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/schema.sql
```

```bash
psql -h localhost -p 5432 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

The PostgreSQL command-line tool (psql) must be available.

These SQL files are intended for the initial setup of an empty database. Do not run them again on a database that already contains project data.

### 5. Configure the database connection

Create a copy of `.env.example` and rename it to `.env`.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your PostgreSQL password.

### 6. Validate and analyze the data

```bash
python -m src.data.validate_data
```

To display data analysis charts:

```bash
python -m src.data.data_analysis
```

### 7. Compare machine learning models

```bash
python -m src.models.compare_models
```

This step is optional and can be used to evaluate model performance.

### 8. Generate sales forecasts

```bash
python -m src.models.generate_forecasts
```

The model is trained using historical sales data, and the generated forecasts are stored in PostgreSQL.

### 9. Run the web application

```bash
python -m src.api.app
```

Open the following address in your browser:

http://127.0.0.1:5000

To stop the application, press `Ctrl+C` in the terminal.

## Method 2: Installation and Usage with Docker

The project can also be run using Docker and Docker Compose.

Docker Compose manages two services:

- db: PostgreSQL 18 database
- app: Python 3.13 and Flask application

The Dockerfile defines the application environment, while Docker Compose manages the services, network, ports, environment variables, and persistent database storage.

### Requirements

- Docker Desktop or Docker Engine
- Docker Compose
- PostgreSQL command-line tool (psql) for the initial CSV import
- Kaggle train.csv dataset

Make sure Docker is running before executing the following commands.

### 1. Prepare the dataset and environment

Download `train.csv` from Kaggle and place it in the `data/raw/` directory.

Create a copy of `.env.example` named `.env`.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your database password.

Docker Compose automatically configures the database connection for the application container.

The `.env` file is excluded from Git and the Docker image to protect database credentials.

### 2. Build the Docker image

Run the following commands from the project root directory:

```bash
docker compose config --quiet
```

```bash
docker compose build
```

The application image is built using Python 3.13 and the dependencies listed in `requirements.txt`.

### 3. Start the PostgreSQL container

```bash
docker compose up -d db
```

Check the container status:

```bash
docker compose ps
```

Wait until the database container becomes healthy.

### 4. Create the database tables

```bash
docker compose exec -T db psql -U postgres -d smartstock_db -v ON_ERROR_STOP=1 < sql/schema.sql
```

This command creates the database tables, constraints, relationships, and indexes.

To verify the database tables:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "\dt"
```

Seven database tables should be listed.

### 5. Import the sales data

```bash
psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

Enter the database password configured in the `.env` file.

If psql is not available in the terminal PATH, use its full installation path. For example, on macOS with PostgreSQL 18 installed using the EDB installer:

```bash
/Library/PostgreSQL/18/bin/psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

A total of 913,000 historical sales records are imported into PostgreSQL.

To verify the imported data:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales;"
```

The expected result is 913000.

The schema and data import scripts should only be executed during the initial setup of an empty database.

### 6. Generate sales forecasts

```bash
docker compose run --rm app python -m src.models.generate_forecasts
```

This command creates a temporary application container.

The machine learning model reads historical sales data from the PostgreSQL container, performs feature engineering, trains the HistGradientBoosting model, generates forecasts, and stores them back in the database.

To verify the generated forecasts:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales_forecasts;"
```

The expected result after the first successful forecast generation is 45500.

### 7. Start the application

```bash
docker compose up -d
```

Check the running containers:

```bash
docker compose ps
```

Both the PostgreSQL and Flask containers should be running.

Open the following address in your browser:

http://127.0.0.1:5000

The application containers can also be monitored using Docker Desktop.

### 8. Stop and restart the application

Stop the application:

```bash
docker compose down
```

Restart the application:

```bash
docker compose up -d
```

The database data is preserved using a Docker volume named `postgres_data`.

Database initialization, data import, and forecast generation do not need to be repeated every time the application starts.

Do not use `docker compose down -v` unless you intend to delete the Docker database volume and its stored data.

If the application source code or dependencies are changed, rebuild the application image:

```bash
docker compose up -d --build
```

### Docker Service Configuration

| Service | Container Port | Host Port |
|---|---:|---:|
| PostgreSQL | 5432 | 5433 |
| Flask | 5000 | 5000 |

The application connects to PostgreSQL using the service name `db` and port `5432` through the Docker network.

The Docker database is independent of the local PostgreSQL database.

Both published ports are bound to the local computer. The local and Docker versions of the Flask application should not be run simultaneously on port 5000.

The Docker installation, database initialization, data import, model training, forecast generation, web application, and application restart were successfully tested on macOS.

## Application Features

- Store and product selection
- Date range selection
- Sales forecasting for up to 91 days
- Interactive forecast charts
- Daily forecast tables
- Total, average, maximum, and minimum predicted sales
- CSV export

The application uses Chart.js for forecast visualization. An internet connection is required to load Chart.js from the CDN.

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| /api/health | GET | API health check |
| /api/forecast-period | GET | Available forecast date range |
| /api/stores | GET | List of stores |
| /api/products | GET | Products available in the selected store |
| /api/forecasts | GET | Retrieve sales forecasts |

Example API request:

```text
http://127.0.0.1:5000/api/forecasts?store_id=1&product_id=3&start_date=2018-01-01&end_date=2018-01-10
```

This request retrieves ten days of sales forecasts for product 3 in store 1.

## API Testing with Postman

The REST API was tested independently of the web interface using Postman.

A total of 9 test scenarios were prepared, including 5 positive scenarios and 4 negative scenarios.

Automated tests were created to validate HTTP status codes, response data, store and product IDs, forecast dates, predicted quantities, and error messages.

### Test Scenarios

| Test | Expected HTTP Status | Assertions |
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
| Total | | 26 |

Positive tests verify that valid requests return the expected data.

Negative tests verify that invalid requests are rejected with the appropriate HTTP status code and error message.

An HTTP 400 response is the expected result for the negative test scenarios and does not indicate a failed test when the assertions pass.

### Running the Postman Tests

1. Start the application using Docker Compose or the local installation method.
2. Open Postman.
3. Select Import.
4. Import the `postman/SmartStock.postman_collection.json` file.
5. Select the SmartStock collection.
6. Open Collection Runner.
7. Select all nine requests and run the collection.

The API must be running at:

http://127.0.0.1:5000

The Postman collection is available in the following directory:

```text
postman/SmartStock.postman_collection.json
```

The collection contains the API requests, query parameters, and automated test scripts.

### Expected Test Results

- Total API test scenarios: 9
- Positive test scenarios: 5
- Negative test scenarios: 4
- Total automated assertions: 26
- Expected passed assertions: 26
- Expected failed assertions: 0
- Expected success rate: 100%

The tests are designed for the current dataset, store and product counts, and forecast period. If these values change, the related test expectations should also be updated.

## Future Improvements

- Support for different datasets
- Support for different numbers of stores and products
- Dynamic training and testing date ranges
- Extending the forecast horizon to six months or one year
- Automatic model updates when new sales data becomes available

## Developer

Enes Cebeci

Biruni University – Software Engineering

Database Management Systems Course Project

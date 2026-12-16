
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

## Project Diagrams

### System Architecture Diagram

The system architecture diagram shows the communication between the web interface, Flask API, PostgreSQL database, and machine learning components.

![System Architecture](docs/architecture.png)

### Database ER Diagram

The Entity Relationship diagram shows the database tables, columns, data types, primary keys, foreign keys, and relationships.

![Database ER Diagram](docs/er_diagram.png)

### End-to-End Workflow Diagram

The workflow diagram shows the entire process, from importing the dataset to displaying sales forecasts through the web interface.

![End-to-End Workflow](docs/workflow.png)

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

- Training samples: 730,500
- Testing samples: 45,500

### Model Performance Results

| Model | MAE | RMSE | WAPE (%) | R² |
|---|---:|---:|---:|---:|
| Baseline | 13.25 | 16.67 | 28.76 | 0.5192 |
| Decision Tree | 6.76 | 8.87 | 14.68 | 0.8640 |
| Random Forest | 6.06 | 7.86 | 13.16 | 0.8932 |
| Ridge Regression | 7.50 | 9.38 | 16.28 | 0.8479 |
| HistGradientBoosting | 6.08 | 7.85 | 13.21 | 0.8934 |

Random Forest and HistGradientBoosting achieved similar prediction results. HistGradientBoosting was selected because of its shorter training time and competitive prediction performance.

### Final Forecast Generation

The selected model was retrained using all historical sales data.

- Training period: January 1, 2013 – December 31, 2017
- Forecast period: January 1, 2018 – April 1, 2018
- Forecast horizon: 91 days
- Total forecasts: 45,500

The generated forecasts are stored in the `sales_forecasts` table.

## Database Performance Analysis

The effect of database indexing on query performance was evaluated using PostgreSQL EXPLAIN ANALYZE.

Each query was executed five times, and the average execution times were calculated.

| Table | Without Index (ms) | With Index (ms) | Speedup |
|---|---:|---:|---:|
| sales | 180.265 | 0.286 | 630.30x |
| sales_forecasts | 4.4432 | 0.0698 | 63.66x |

The results show that indexing significantly reduced execution times for the tested store, product, and date range queries.

For the sales_forecasts table, index-based scan methods were temporarily disabled to evaluate query performance without index usage.

Execution times may vary depending on hardware, query conditions, and database caching.

## Web Application

The web application allows users to:

- Select a store.
- Select a product.
- Select a date range within the forecast period.
- View daily sales forecasts.
- Display forecasts using an interactive chart.
- View forecast results in a table.
- View total, average, minimum, and maximum predicted sales.
- Download forecast results as a CSV file.

The web interface communicates with the Flask REST API. Forecast results are retrieved from PostgreSQL and returned in JSON format.

## Project Structure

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

The `data/raw/train.csv` file must be downloaded and added manually.

## Installation and Usage

The project was run using Python 3.13 and PostgreSQL 18.

The project supports both local installation and Docker installation. Choose one of the following methods.

## Method 1: Local Installation

### 1. Clone the repository

```bash
git clone https://github.com/enescbc28/SmartStock.git
cd SmartStock
```

### 2. Create a virtual environment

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

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the dataset

Download `train.csv` from Kaggle and place it in the `data/raw/` directory. Create the directory if it does not exist.

### 5. Create the database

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

On macOS, if psql is not available in PATH, the full installation path can be used:

```bash
/Library/PostgreSQL/18/bin/psql
```

These SQL files are intended for the initial setup of an empty database. Do not run them again on a database that already contains project data.

### 6. Configure the database connection

Create a copy of `.env.example` and rename it to `.env`.

```ini
DB_HOST=localhost
DB_PORT=5432
DB_NAME=smartstock_db
DB_USER=postgres
DB_PASSWORD=your_password
```

Replace `your_password` with your PostgreSQL password.

### 7. Validate and analyze the data

```bash
python -m src.data.validate_data
```

To display data analysis charts:

```bash
python -m src.data.data_analysis
```

### 8. Compare machine learning models

```bash
python -m src.models.compare_models
```

This step is optional and can be used to evaluate model performance.

### 9. Generate sales forecasts

```bash
python -m src.models.generate_forecasts
```

The model is trained using historical sales data, and the generated forecasts are stored in PostgreSQL.

### 10. Run the web application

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

### 1. Prepare the project

Clone the repository if it has not already been downloaded.

```bash
git clone https://github.com/enescbc28/SmartStock.git
cd SmartStock
```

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

### 5. Import historical sales data

Run the following command from the project root directory:

```bash
psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

If psql is not available in PATH on macOS:

```bash
/Library/PostgreSQL/18/bin/psql -h 127.0.0.1 -p 5433 -U postgres -d smartstock_db -v ON_ERROR_STOP=1 -f sql/import_data.sql
```

Enter the database password defined in the `.env` file.

The PostgreSQL container uses port 5432 internally and port 5433 on the host machine.

Verify the imported data:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales;"
```

Expected result: 913000

The schema creation and data import steps are required only for the initial setup of an empty database.

### 6. Generate sales forecasts

```bash
docker compose run --rm app python -m src.models.generate_forecasts
```

This command runs the machine learning process inside a temporary application container and stores the generated forecasts in PostgreSQL.

Verify the generated forecasts:

```bash
docker compose exec db psql -U postgres -d smartstock_db -c "SELECT COUNT(*) FROM sales_forecasts;"
```

Expected result after the first successful forecast generation: 45500

### 7. Start the application

```bash
docker compose up -d
```

Check the running containers:

```bash
docker compose ps
```

Open the web application:

http://127.0.0.1:5000

API health check:

http://127.0.0.1:5000/api/health

### 8. Stop and restart the application

To stop and remove the containers:

```bash
docker compose down
```

To start the application again:

```bash
docker compose up -d
```

The PostgreSQL data is preserved using a named Docker volume. Historical sales and generated forecasts do not need to be imported or generated again after a normal restart.

Do not use `docker compose down -v` unless you intend to delete the stored Docker database data.

### 9. Rebuild after source code changes

```bash
docker compose up -d --build
```

### 10. View application logs

```bash
docker compose logs app
```

### Docker Port Configuration

| Service | Host Port | Container Port |
|---|---:|---:|
| Flask | 5000 | 5000 |
| PostgreSQL | 5433 | 5432 |

The Docker installation was tested on macOS.

Do not run the local Flask application and Docker Flask application on port 5000 at the same time.

The web interface uses Chart.js through a CDN, so an internet connection is required to load the chart library.

## REST API Endpoints

Base URL:

http://127.0.0.1:5000

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Checks whether the API is running |
| GET | /api/forecast-period | Returns the available forecast period |
| GET | /api/stores | Returns available stores |
| GET | /api/products?store_id=1 | Returns products for the selected store |
| GET | /api/forecasts | Returns forecasts for the selected parameters |

### Example Forecast Request

```text
GET /api/forecasts?store_id=1&product_id=3&start_date=2018-01-01&end_date=2018-01-10
```

The API validates store IDs, product IDs, date formats, date ranges, and the available forecast period.

Valid requests return forecast results in JSON format.

Invalid requests return an appropriate HTTP status code and error message.

## API Testing with Postman

The REST API was tested using Postman independently of the web interface.

Both successful and invalid requests were tested.

The Postman collection is included in the repository:

[SmartStock Postman Collection](postman/SmartStock.postman_collection.json)

### Test Cases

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

### Test Coverage

- HTTP status codes
- JSON response structure
- Store and product lists
- Forecast period
- Number of returned forecasts
- Forecast dates
- Non-negative forecast values
- Invalid request parameters
- Error messages

### Running the Postman Tests

1. Start the Flask application locally or with Docker.
2. Open Postman.
3. Import `postman/SmartStock.postman_collection.json`.
4. Select the SmartStock collection.
5. Open the Collection Runner.
6. Run all requests.

Expected results:

- Total requests: 9
- Positive test cases: 5
- Negative test cases: 4
- Total assertions: 26
- Passed assertions: 26
- Failed assertions: 0

These tests verify API functionality and input validation. Machine learning accuracy is evaluated separately using regression metrics.

## Future Improvements

- Supporting dynamic forecast horizons.
- Generating six-month and one-year forecasts.
- Supporting newly added stores and products.
- Automatically updating models with new historical sales data.
- Improving database constraints and relationships.
- Adding authentication and authorization.
- Improving model monitoring and deployment.

## Developer

Enes Cebeci

Software Engineering Student

Biruni University

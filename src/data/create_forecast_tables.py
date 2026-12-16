from sqlalchemy import text
from database import get_engine

def create_forecast_tables():
    engine = get_engine()

    try:
        with engine.begin() as connection:
            connection.execute(text("""
                CREATE TABLE IF NOT EXISTS datasets (
                    dataset_id SERIAL PRIMARY KEY,
                    dataset_name VARCHAR(150) NOT NULL UNIQUE,
                    source VARCHAR(150),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """))

            connection.execute(text("""
                CREATE TABLE IF NOT EXISTS model_runs (
                    model_run_id SERIAL PRIMARY KEY,
                    dataset_id INTEGER NOT NULL REFERENCES datasets(dataset_id),
                    model_name VARCHAR(100) NOT NULL,
                    train_start_date DATE NOT NULL,
                    train_end_date DATE NOT NULL,
                    forecast_start_date DATE NOT NULL,
                    forecast_end_date DATE NOT NULL,
                    mae NUMERIC(12, 4),
                    rmse NUMERIC(12, 4),
                    wape NUMERIC(12, 4),
                    r2 NUMERIC(12, 4),
                    training_duration_seconds NUMERIC(12, 4),
                    status VARCHAR(30) DEFAULT 'success',
                    trained_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """))

            connection.execute(text("""
                CREATE TABLE IF NOT EXISTS sales_forecasts (
                    forecast_id SERIAL PRIMARY KEY,
                    model_run_id INTEGER NOT NULL
                        REFERENCES model_runs(model_run_id) ON DELETE CASCADE,
                    store_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    forecast_date DATE NOT NULL,
                    predicted_quantity NUMERIC(12, 4) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE (model_run_id, store_id, product_id, forecast_date)
                );
            """))

            connection.execute(text("""
                CREATE INDEX IF NOT EXISTS idx_forecasts_run_date
                ON sales_forecasts(model_run_id, forecast_date);
            """))

            connection.execute(text("""
                CREATE INDEX IF NOT EXISTS idx_model_runs_dataset
                ON model_runs(dataset_id);
            """))

            connection.execute(text("""
                INSERT INTO datasets (dataset_name, source)
                VALUES ('Mevcut Kaggle satis veri seti', 'Kaggle')
                ON CONFLICT (dataset_name) DO NOTHING;
            """))

        print("Tablo kurulum işlemi tamamlandı.")

    finally:
        engine.dispose()


if __name__ == "__main__":
    create_forecast_tables()
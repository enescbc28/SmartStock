import time
import pandas as pd
from sqlalchemy import text

from database import get_engine
from src.data.data_loader import load_sales_data
from src.features.feature_engineering import create_features, HORIZON
from src.models.prepare_data import FEATURE_COLUMNS
from src.models.train_model import create_hist_model


if __name__ == "__main__":
    df = load_sales_data()
    df["sale_date"] = pd.to_datetime(df["sale_date"])

    history_start = df["sale_date"].min()
    history_end = df["sale_date"].max()

    forecast_start = history_end + pd.Timedelta(days=1)
    forecast_end = forecast_start + pd.Timedelta(days=HORIZON - 1)

    forecast_dates = pd.date_range(
        start=forecast_start,
        end=forecast_end,
        freq="D"
    )

    print("Satış kayıt sayısı:", len(df))
    print("Tahmin başlangıcı:", forecast_start.date())
    print("Tahmin bitişi:", forecast_end.date())

    combinations = (
        df[["store_id", "product_id"]]
        .drop_duplicates()
        .sort_values(["store_id", "product_id"])
        .reset_index(drop=True)
    )

    future_dates = pd.DataFrame({
        "sale_date": forecast_dates
    })

    future_rows = combinations.merge(
        future_dates,
        how="cross"
    )

    future_rows["quantity"] = float("nan")

    all_data = pd.concat(
        [df, future_rows],
        ignore_index=True
    )

    featured_df = create_features(all_data)

    train_data = featured_df[
        featured_df["sale_date"] <= history_end
    ].copy()

    X_train = train_data[FEATURE_COLUMNS]
    y_train = train_data["quantity"]

    model = create_hist_model()

    print("Model eğitiliyor...")

    training_start_time = time.time()
    model.fit(X_train, y_train)
    training_duration = time.time() - training_start_time

    print("Eğitim süresi:", round(training_duration, 2), "saniye")

    forecast_data = featured_df.loc[
        featured_df["sale_date"].between(
            forecast_start,
            forecast_end
        )
    ].copy()

    X_forecast = forecast_data[FEATURE_COLUMNS]

    missing_values = X_forecast.isnull().sum().sum()

    if missing_values > 0:
        raise ValueError("Tahmin verilerinde eksik özellik bulundu.")

    predictions = model.predict(X_forecast)

    forecast_results = forecast_data[
        ["store_id", "product_id", "sale_date"]
    ].copy()

    forecast_results["predicted_quantity"] = predictions

    print("Üretilen tahmin sayısı:", len(forecast_results))

    engine = get_engine()

    try:
        with engine.connect() as connection:
            dataset_result = connection.execute(text("""
                SELECT dataset_id
                FROM datasets
                WHERE dataset_name = :dataset_name;
            """), {
                "dataset_name": "Mevcut Kaggle satis veri seti"
            })

            dataset_id = dataset_result.scalar_one_or_none()

        if dataset_id is None:
            raise ValueError("Veri seti datasets tablosunda bulunamadı.")

        with engine.begin() as connection:
            model_run_result = connection.execute(text("""
                INSERT INTO model_runs (
                    dataset_id,
                    model_name,
                    train_start_date,
                    train_end_date,
                    forecast_start_date,
                    forecast_end_date,
                    training_duration_seconds
                )
                VALUES (
                    :dataset_id,
                    :model_name,
                    :train_start_date,
                    :train_end_date,
                    :forecast_start_date,
                    :forecast_end_date,
                    :training_duration
                )
                RETURNING model_run_id;
            """), {
                "dataset_id": dataset_id,
                "model_name": "HistGradientBoosting",
                "train_start_date": history_start.date(),
                "train_end_date": history_end.date(),
                "forecast_start_date": forecast_start.date(),
                "forecast_end_date": forecast_end.date(),
                "training_duration": training_duration
            })

            model_run_id = model_run_result.scalar_one()

        forecast_results = forecast_results.rename(
            columns={"sale_date": "forecast_date"}
        )

        forecast_results["model_run_id"] = model_run_id

        records = forecast_results[
            [
                "model_run_id",
                "store_id",
                "product_id",
                "forecast_date",
                "predicted_quantity"
            ]
        ].to_dict(orient="records")

        with engine.begin() as connection:
            connection.execute(text("""
                INSERT INTO sales_forecasts (
                    model_run_id,
                    store_id,
                    product_id,
                    forecast_date,
                    predicted_quantity
                )
                VALUES (
                    :model_run_id,
                    :store_id,
                    :product_id,
                    :forecast_date,
                    :predicted_quantity
                );
            """), records)

        print("Kaydedilen tahmin sayısı:", len(records))
        print("Model Run ID:", model_run_id)

    finally:
        engine.dispose()

    print("Tahminler başarıyla veritabanına kaydedildi.")
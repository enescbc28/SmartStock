import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from src.data.data_loader import load_sales_data


def calculate_baseline(df):
    return (
        df["lag_91"]
        + df["lag_98"]
        + df["lag_105"]
        + df["lag_112"]
    ) / 4


def create_baseline_predictions(df):
    df = df.sort_values(
        ["store_id", "product_id", "sale_date"]
    ).copy()

    grouped = df.groupby(["store_id", "product_id"])["quantity"]

    for lag in [91, 98, 105, 112]:
        df[f"lag_{lag}"] = grouped.shift(lag)

    df["baseline_prediction"] = calculate_baseline(df)

    return df


if __name__ == "__main__":
    df = load_sales_data()
    df = create_baseline_predictions(df)

    split_date = pd.Timestamp("2017-01-01")
    test_end_date = split_date + pd.Timedelta(days=91)

    test_df = df[
        (df["sale_date"] >= split_date) &
        (df["sale_date"] < test_end_date)
    ].copy()

    test_df = test_df.dropna(subset=["baseline_prediction"])

    y_test = test_df["quantity"]
    y_pred = test_df["baseline_prediction"]

    mae = mean_absolute_error(y_test, y_pred)
    rmse = mean_squared_error(y_test, y_pred) ** 0.5
    wape = (abs(y_test - y_pred).sum() / abs(y_test).sum()) * 100
    r2 = r2_score(y_test, y_pred)

    print("Test kayıt sayısı:", len(test_df))
    print("MAE:", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("WAPE (%):", round(wape, 2))
    print("R2:", round(r2, 4))
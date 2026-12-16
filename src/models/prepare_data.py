import pandas as pd
from src.data.data_loader import load_sales_data
from src.features.feature_engineering import create_features, HORIZON

FEATURE_COLUMNS = [
    "store_id",
    "product_id",
    "month",
    "day",
    "day_of_week",
    "is_weekend",
    "lag_91",
    "lag_98",
    "lag_105",
    "lag_112",
    "lag_364",
    "rolling_mean_7",
    "rolling_mean_28"
]


def prepare_train_test_data():
    df = load_sales_data()
    df = create_features(df)

    split_date = pd.Timestamp("2017-01-01")
    test_end_date = split_date + pd.Timedelta(days=HORIZON)

    train_df = df[df["sale_date"] < split_date].copy()

    test_df = df[
        (df["sale_date"] >= split_date) &
        (df["sale_date"] < test_end_date)
    ].copy()

    X_train = train_df[FEATURE_COLUMNS]
    y_train = train_df["quantity"]

    X_test = test_df[FEATURE_COLUMNS]
    y_test = test_df["quantity"]

    return X_train, y_train, X_test, y_test


if __name__ == "__main__":
    X_train, y_train, X_test, y_test = prepare_train_test_data()

    print("Eğitim veri boyutu:", X_train.shape)
    print("Test veri boyutu:", X_test.shape)
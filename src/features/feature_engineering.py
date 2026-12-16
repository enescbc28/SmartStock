import pandas as pd
from src.data.data_loader import load_sales_data

HORIZON = 91
LAGS = [91, 98, 105, 112, 364]
ROLLING_WINDOWS = [7, 28]


def create_features(df):
    df = df.copy()
    df["sale_date"] = pd.to_datetime(df["sale_date"])

    df = df.sort_values(
        ["store_id", "product_id", "sale_date"]
    ).reset_index(drop=True)

    expected_days = len(pd.date_range(
        start=df["sale_date"].min(),
        end=df["sale_date"].max(),
        freq="D"
    ))

    group_sizes = df.groupby(["store_id", "product_id"]).size()
    unique_dates = df.groupby(["store_id", "product_id"])["sale_date"].nunique()
    combinations = df.groupby(["store_id", "product_id"]).ngroups

    if combinations != 500:
        raise ValueError("500 mağaza-ürün kombinasyonu bulunamadı.")

    if not group_sizes.eq(expected_days).all():
        raise ValueError("Bazı kombinasyonlarda günlük kayıt eksik.")

    if not unique_dates.eq(expected_days).all():
        raise ValueError("Bazı kombinasyonlarda tekrar eden tarihler var.")

    df["month"] = df["sale_date"].dt.month
    df["day"] = df["sale_date"].dt.day
    df["day_of_week"] = df["sale_date"].dt.day_of_week
    df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

    grouped = df.groupby(["store_id", "product_id"])["quantity"]

    for lag in LAGS:
        df[f"lag_{lag}"] = grouped.shift(lag)

    for window in ROLLING_WINDOWS:
        df[f"rolling_mean_{window}"] = grouped.transform(
            lambda x: x.shift(HORIZON).rolling(
                window=window,
                min_periods=1
            ).mean()
        )

    return df


if __name__ == "__main__":
    df = load_sales_data()
    df = create_features(df)

    print("Özellikler oluşturuldu.")
    print("Veri boyutu:", df.shape)
    print(df.head())
from src.data.data_loader import load_sales_data

def validate_sales_data(df):
    print("Satır sayısı:", df.shape[0])
    print("Sütun sayısı:", df.shape[1])

    print("\nEksik veriler:")
    print(df.isnull().sum())

    print("\nTekrar eden sale_id:", df["sale_id"].duplicated().sum())
    print("Tekrar eden satış kayıtları:",
          df.duplicated(subset=["store_id", "product_id", "sale_date"]).sum())

    print("\nMağaza sayısı:", df["store_id"].nunique())
    print("Ürün sayısı:", df["product_id"].nunique())

    combinations = df.groupby(["store_id", "product_id"]).ngroups
    print("Mağaza-ürün kombinasyonu:", combinations)

    print("\nİlk tarih:", df["sale_date"].min())
    print("Son tarih:", df["sale_date"].max())

    print("\nMinimum satış:", df["quantity"].min())
    print("Maksimum satış:", df["quantity"].max())
    print("Negatif satış:", (df["quantity"] < 0).sum())
    print("Sıfır satış:", (df["quantity"] == 0).sum())


if __name__ == "__main__":
    df = load_sales_data()
    validate_sales_data(df)
import matplotlib.pyplot as plt
from src.data.data_loader import load_sales_data


def main():
    df = load_sales_data()

    print("Veri boyutu:", df.shape)
    print("İlk tarih:", df["sale_date"].min())
    print("Son tarih:", df["sale_date"].max())
    print(df["quantity"].describe())

    daily_sales = df.groupby("sale_date")["quantity"].sum()

    plt.figure(figsize=(14, 6))
    plt.plot(daily_sales.index, daily_sales.values)
    plt.title("Günlük Toplam Satışlar")
    plt.xlabel("Tarih")
    plt.ylabel("Satış Miktarı")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    monthly_sales = df.groupby(
        df["sale_date"].dt.to_period("M")
    )["quantity"].sum()

    plt.figure(figsize=(14, 6))
    plt.plot(monthly_sales.index.astype(str), monthly_sales.values)
    plt.title("Aylık Toplam Satışlar")
    plt.xlabel("Tarih")
    plt.ylabel("Satış Miktarı")
    plt.xticks(rotation=45)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    store_sales = df.groupby("store_id")["quantity"].sum()

    plt.figure(figsize=(10, 6))
    plt.bar(store_sales.index, store_sales.values)
    plt.title("Mağazalara Göre Toplam Satışlar")
    plt.xlabel("Mağaza")
    plt.ylabel("Satış Miktarı")
    plt.tight_layout()
    plt.show()

    product_sales = df.groupby("product_id")["quantity"].sum()
    product_sales = product_sales.sort_values(ascending=False)

    plt.figure(figsize=(14, 6))
    plt.bar(product_sales.index.astype(str), product_sales.values)
    plt.title("Ürünlere Göre Toplam Satışlar")
    plt.xlabel("Ürün")
    plt.ylabel("Satış Miktarı")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    weekday_names = [
        "Pazartesi", "Salı", "Çarşamba", "Perşembe",
        "Cuma", "Cumartesi", "Pazar"
    ]

    weekday_sales = daily_sales.groupby(
        daily_sales.index.day_of_week
    ).mean()

    weekday_sales.index = [
        weekday_names[i] for i in weekday_sales.index
    ]

    plt.figure(figsize=(10, 6))
    plt.bar(weekday_sales.index, weekday_sales.values)
    plt.title("Haftanın Günlerine Göre Ortalama Satış")
    plt.ylabel("Ortalama Günlük Satış")
    plt.tight_layout()
    plt.show()

    month_names = [
        "Ocak", "Şubat", "Mart", "Nisan",
        "Mayıs", "Haziran", "Temmuz", "Ağustos",
        "Eylül", "Ekim", "Kasım", "Aralık"
    ]

    monthly_average = daily_sales.groupby(
        daily_sales.index.month
    ).mean()

    monthly_average.index = [
        month_names[i - 1] for i in monthly_average.index
    ]

    plt.figure(figsize=(12, 6))
    plt.bar(monthly_average.index, monthly_average.values)
    plt.title("Aylara Göre Ortalama Günlük Satış")
    plt.ylabel("Ortalama Günlük Satış")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
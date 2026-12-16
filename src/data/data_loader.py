import pandas as pd
from database import get_engine

def load_sales_data():
    engine = get_engine()

    query = """
        SELECT sale_id, store_id, product_id, sale_date, quantity
        FROM sales
        ORDER BY sale_date;
    """

    try:
        with engine.connect() as connection:
            df = pd.read_sql_query(query, connection)

        df["sale_date"] = pd.to_datetime(df["sale_date"])
        return df

    finally:
        engine.dispose()


if __name__ == "__main__":
    df = load_sales_data()
    print("Veri başarıyla yüklendi.")
    print("Kayıt sayısı:", len(df))
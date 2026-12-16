BEGIN;

\copy public.raw_sales (date, store, item, sales) FROM 'data/raw/train.csv' WITH (FORMAT CSV, HEADER TRUE)

INSERT INTO public.stores (store_id, store_name)
SELECT DISTINCT store, 'Mağaza ' || store
FROM public.raw_sales;

INSERT INTO public.products (products_id, products_name)
SELECT DISTINCT item, 'Ürün ' || item
FROM public.raw_sales;

INSERT INTO public.sales (store_id, product_id, sale_date, quantity)
SELECT store, item, date, sales
FROM public.raw_sales;

INSERT INTO public.datasets (dataset_name, source)
VALUES ('Mevcut Kaggle satis veri seti', 'Kaggle')
ON CONFLICT (dataset_name) DO NOTHING;

COMMIT;
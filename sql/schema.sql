--
-- PostgreSQL database dump
--

\restrict NphcqIjeKjxgOEC07EjGFlhgmHl8sHmlJy9cmFYdEGjDKDGcvNwXUDT1w1zStkT

-- Dumped from database version 18.7
-- Dumped by pg_dump version 19.0

-- Started on 2026-12-16 13:19:28 +03

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 219 (class 1259 OID 16385)
-- Name: datasets; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.datasets (
    dataset_id integer NOT NULL,
    dataset_name character varying(150) NOT NULL,
    source character varying(150),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- TOC entry 220 (class 1259 OID 16391)
-- Name: datasets_dataset_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.datasets_dataset_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 3879 (class 0 OID 0)
-- Dependencies: 220
-- Name: datasets_dataset_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.datasets_dataset_id_seq OWNED BY public.datasets.dataset_id;


--
-- TOC entry 221 (class 1259 OID 16392)
-- Name: model_runs; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.model_runs (
    model_run_id integer NOT NULL,
    dataset_id integer NOT NULL,
    model_name character varying(100) NOT NULL,
    train_start_date date NOT NULL,
    train_end_date date NOT NULL,
    forecast_start_date date NOT NULL,
    forecast_end_date date NOT NULL,
    mae numeric(12,4),
    rmse numeric(12,4),
    wape numeric(12,4),
    r2 numeric(12,4),
    training_duration_seconds numeric(12,4),
    status character varying(30) DEFAULT 'success'::character varying,
    trained_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- TOC entry 222 (class 1259 OID 16404)
-- Name: model_runs_model_run_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.model_runs_model_run_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 3880 (class 0 OID 0)
-- Dependencies: 222
-- Name: model_runs_model_run_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.model_runs_model_run_id_seq OWNED BY public.model_runs.model_run_id;


--
-- TOC entry 223 (class 1259 OID 16405)
-- Name: products; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.products (
    products_id integer NOT NULL,
    products_name character varying(100)
);


--
-- TOC entry 224 (class 1259 OID 16409)
-- Name: raw_sales; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.raw_sales (
    date date NOT NULL,
    store integer NOT NULL,
    item integer NOT NULL,
    sales integer NOT NULL
);


--
-- TOC entry 225 (class 1259 OID 16416)
-- Name: sales; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.sales (
    sale_id bigint NOT NULL,
    store_id integer NOT NULL,
    product_id integer NOT NULL,
    sale_date date NOT NULL,
    quantity integer NOT NULL
);


--
-- TOC entry 226 (class 1259 OID 16424)
-- Name: sales_forecasts; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.sales_forecasts (
    forecast_id integer NOT NULL,
    model_run_id integer NOT NULL,
    store_id integer NOT NULL,
    product_id integer NOT NULL,
    forecast_date date NOT NULL,
    predicted_quantity numeric(12,4) NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


--
-- TOC entry 227 (class 1259 OID 16434)
-- Name: sales_forecasts_forecast_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

CREATE SEQUENCE public.sales_forecasts_forecast_id_seq
    AS integer
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1;


--
-- TOC entry 3881 (class 0 OID 0)
-- Dependencies: 227
-- Name: sales_forecasts_forecast_id_seq; Type: SEQUENCE OWNED BY; Schema: public; Owner: -
--

ALTER SEQUENCE public.sales_forecasts_forecast_id_seq OWNED BY public.sales_forecasts.forecast_id;


--
-- TOC entry 228 (class 1259 OID 16435)
-- Name: sales_sale_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.sales ALTER COLUMN sale_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.sales_sale_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 229 (class 1259 OID 16436)
-- Name: stores; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.stores (
    store_id integer NOT NULL,
    store_name character varying(100)
);


--
-- TOC entry 3697 (class 2604 OID 16440)
-- Name: datasets dataset_id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.datasets ALTER COLUMN dataset_id SET DEFAULT nextval('public.datasets_dataset_id_seq'::regclass);


--
-- TOC entry 3699 (class 2604 OID 16441)
-- Name: model_runs model_run_id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.model_runs ALTER COLUMN model_run_id SET DEFAULT nextval('public.model_runs_model_run_id_seq'::regclass);


--
-- TOC entry 3702 (class 2604 OID 16442)
-- Name: sales_forecasts forecast_id; Type: DEFAULT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales_forecasts ALTER COLUMN forecast_id SET DEFAULT nextval('public.sales_forecasts_forecast_id_seq'::regclass);


--
-- TOC entry 3705 (class 2606 OID 16444)
-- Name: datasets datasets_dataset_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.datasets
    ADD CONSTRAINT datasets_dataset_name_key UNIQUE (dataset_name);


--
-- TOC entry 3707 (class 2606 OID 16446)
-- Name: datasets datasets_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.datasets
    ADD CONSTRAINT datasets_pkey PRIMARY KEY (dataset_id);


--
-- TOC entry 3710 (class 2606 OID 16448)
-- Name: model_runs model_runs_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.model_runs
    ADD CONSTRAINT model_runs_pkey PRIMARY KEY (model_run_id);


--
-- TOC entry 3712 (class 2606 OID 16450)
-- Name: products products_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.products
    ADD CONSTRAINT products_pkey PRIMARY KEY (products_id);


--
-- TOC entry 3718 (class 2606 OID 16452)
-- Name: sales_forecasts sales_forecasts_model_run_id_store_id_product_id_forecast_d_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales_forecasts
    ADD CONSTRAINT sales_forecasts_model_run_id_store_id_product_id_forecast_d_key UNIQUE (model_run_id, store_id, product_id, forecast_date);


--
-- TOC entry 3720 (class 2606 OID 16454)
-- Name: sales_forecasts sales_forecasts_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales_forecasts
    ADD CONSTRAINT sales_forecasts_pkey PRIMARY KEY (forecast_id);


--
-- TOC entry 3715 (class 2606 OID 16456)
-- Name: sales sales_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales
    ADD CONSTRAINT sales_pkey PRIMARY KEY (sale_id);


--
-- TOC entry 3722 (class 2606 OID 16458)
-- Name: stores stores_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.stores
    ADD CONSTRAINT stores_pkey PRIMARY KEY (store_id);


--
-- TOC entry 3716 (class 1259 OID 16459)
-- Name: idx_forecasts_run_date; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_forecasts_run_date ON public.sales_forecasts USING btree (model_run_id, forecast_date);


--
-- TOC entry 3708 (class 1259 OID 16460)
-- Name: idx_model_runs_dataset; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_model_runs_dataset ON public.model_runs USING btree (dataset_id);


--
-- TOC entry 3713 (class 1259 OID 16461)
-- Name: idx_sales_store_product_date; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX idx_sales_store_product_date ON public.sales USING btree (store_id, product_id, sale_date);


--
-- TOC entry 3723 (class 2606 OID 16462)
-- Name: model_runs model_runs_dataset_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.model_runs
    ADD CONSTRAINT model_runs_dataset_id_fkey FOREIGN KEY (dataset_id) REFERENCES public.datasets(dataset_id);


--
-- TOC entry 3726 (class 2606 OID 16467)
-- Name: sales_forecasts sales_forecasts_model_run_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales_forecasts
    ADD CONSTRAINT sales_forecasts_model_run_id_fkey FOREIGN KEY (model_run_id) REFERENCES public.model_runs(model_run_id) ON DELETE CASCADE;


--
-- TOC entry 3724 (class 2606 OID 16472)
-- Name: sales sales_product_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales
    ADD CONSTRAINT sales_product_id_fkey FOREIGN KEY (product_id) REFERENCES public.products(products_id);


--
-- TOC entry 3725 (class 2606 OID 16477)
-- Name: sales sales_store_id_fkey; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.sales
    ADD CONSTRAINT sales_store_id_fkey FOREIGN KEY (store_id) REFERENCES public.stores(store_id);


-- Completed on 2026-12-16 13:19:28 +03

--
-- PostgreSQL database dump complete
--

\unrestrict NphcqIjeKjxgOEC07EjGFlhgmHl8sHmlJy9cmFYdEGjDKDGcvNwXUDT1w1zStkT


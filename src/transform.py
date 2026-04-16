

import pandas as pd
from src.config import RUTA_CLEAN


def transformacion(lista_datos):
    orders = lista_datos["orders"]
    items = lista_datos["items"]
    payments = lista_datos["payments"]
    reviews = lista_datos["reviews"]
    customers = lista_datos["customers"]
    products = lista_datos["products"]
    sellers = lista_datos["sellers"]
    categories = lista_datos["categories"]

    # Construir dim_customers
    dim_customers = customers[["customer_id",
                               "customer_city", "customer_state"]].drop_duplicates()

    # Construir dim_sellers
    dim_sellers = sellers[["seller_id", "seller_city",
                           "seller_state"]].drop_duplicates()

    # Contruir dim_products
    dim_products = pd.merge(products, categories,
                            how="left", on="product_category_name")
    dim_products = dim_products[[
        "product_id", "product_category_name_english"]].drop_duplicates()

    # Construir dim_date
    dim_date = orders.copy()
    dim_date["order_purchase_timestamp"] = pd.to_datetime(
        dim_date["order_purchase_timestamp"])
    dim_date["anio"] = dim_date["order_purchase_timestamp"].dt.year
    dim_date["mes"] = dim_date["order_purchase_timestamp"].dt.month
    dim_date["trimestre"] = dim_date["order_purchase_timestamp"].dt.quarter
    dim_date["dia"] = dim_date["order_purchase_timestamp"].dt.day
    dim_date["dia_semana"] = dim_date["order_purchase_timestamp"].dt.day_name()
    dim_date["nombre_mes"] = dim_date["order_purchase_timestamp"].dt.month_name()
    dim_date = dim_date[["order_id", "order_purchase_timestamp", "anio",
                         "mes", "trimestre", "dia", "dia_semana", "nombre_mes"]].drop_duplicates()

    # Construir fact_orders

    fact_oders = pd.merge(orders, items, how="left", on="order_id")
    fact_oders = pd.merge(fact_oders, payments, how="left", on="order_id")
    fact_oders = pd.merge(fact_oders, reviews, how="left", on="order_id")

    fact_oders["order_delivered_customer_date"] = pd.to_datetime(
        fact_oders["order_delivered_customer_date"])
    fact_oders["order_purchase_timestamp"] = pd.to_datetime(
        fact_oders["order_purchase_timestamp"])
    fact_oders["order_estimated_delivery_date"] = pd.to_datetime(
        fact_oders["order_estimated_delivery_date"])

    fact_oders["delivery_days"] = (
        fact_oders["order_delivered_customer_date"] - fact_oders["order_purchase_timestamp"]).dt.days
    fact_oders["delay_days"] = (fact_oders["order_delivered_customer_date"] -
                                fact_oders["order_estimated_delivery_date"]).dt.days

    fact_oders = fact_oders[["payment_type", "payment_installments", "payment_value", "order_delivered_customer_date", "order_purchase_timestamp",
                             "order_estimated_delivery_date", "order_status", "price", "product_id", "seller_id", "order_id", "delivery_days", "delay_days", "customer_id", "review_score"]]

    for nombre, df in {"fact_orders": fact_oders, "dim_customers": dim_customers, "dim_products": dim_products, "dim_sellers": dim_sellers, "dim_date": dim_date}.items():
        print(f"✓ {nombre}: {df.shape[0]} filas, {df.shape[1]} columnas")

    return {
        "dim_customers": dim_customers,
        "dim_date": dim_date,
        "dim_products": dim_products,
        "dim_sellers": dim_sellers,
        "fact_orders": fact_oders
    }

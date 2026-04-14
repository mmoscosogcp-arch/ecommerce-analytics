

import pandas as pd
import os
from src.config import RUTA_RAW


def extraer():
    archivos = {
        "orders" : "olist_orders_dataset.csv",
        "items" : "olist_order_items_dataset.csv",
        "payments" : "olist_order_payments_dataset.csv",
        "reviews" : "olist_order_reviews_dataset.csv",
        "customers" : "olist_customers_dataset.csv",
        "products" : "olist_products_dataset.csv",
        "sellers" : "olist_sellers_dataset.csv",
        "categories" : "product_category_name_translation.csv",
    }

    datos = {}

    for nombre, archivo in archivos.items():
        try:
            FILE_PATH = os.path.join(RUTA_RAW,archivo)
            df = pd.read_csv(FILE_PATH)
            datos[nombre] = df
            print(f"El archivo {archivo} se cargo adecuadamente ✓ {nombre}: {len(df)} filas")
        except Exception as e:
            print(f"Hubo un problema con la carga de archivos: {e}")
    return datos
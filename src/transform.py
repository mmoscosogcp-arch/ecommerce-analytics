

import pandas as pd
from src.config import RUTA_CLEAN
from src.extract import extraer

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
    dim_customers = orders[["customer_id","customer_city","customer_state"]].drop_duplicates()

    # Construir dim_sellers
    dim_sellers = sellers[[]]


listas= extraer()
print(listas["sellers"])
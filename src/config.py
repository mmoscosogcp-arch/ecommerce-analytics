

from dotenv import load_dotenv
import os

load_dotenv()

# Rutas
RUTA_RAW = "data/raw"
RUTA_CLEAN = "data/clean"

# GCP
GCP_PROJECT = "ecommerce-analytics-493519"
GCP_BUCKET = "gcs-ecommerce-analytics"
BQ_DATASET = "ecommerce"
GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")  # GCP

# Tablas BigQuery
TABLES = {
    "fact_orders":    "fact_orders",
    "dim_customers":  "dim_customers",
    "dim_products":   "dim_products",
    "dim_sellers":    "dim_sellers",
    "dim_date":       "dim_date",
}

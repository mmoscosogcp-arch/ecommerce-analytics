

from dotenv import load_dotenv
import os 

load_dotenv()


# Rutas
RUTA_RAW = "data/raw"
RUTA_CLEAN = "data/clean"

# GCP
GCP_PROJECT = "precios-chile"
GCP_BUCKET  = "ecommerce-analytics-raw"
BQ_DATASET  = "ecommerce"

# Tablas BigQuery
TABLES = {
    "fact_orders":    "fact_orders",
    "dim_customers":  "dim_customers",
    "dim_products":   "dim_products",
    "dim_sellers":    "dim_sellers",
    "dim_date":       "dim_date",
}

GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")# GCP
GCP_PROJECT = "precios-chile"
GCP_BUCKET  = "ecommerce-analytics-raw"
BQ_DATASET  = "ecommerce"

# Tablas BigQuery
TABLES = {
    "fact_orders":    "fact_orders",
    "dim_customers":  "dim_customers",
    "dim_products":   "dim_products",
    "dim_sellers":    "dim_sellers",
    "dim_date":       "dim_date",
}

GCP_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")

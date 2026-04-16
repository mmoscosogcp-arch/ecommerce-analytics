import pandas as pd
from google.cloud import storage
from google.cloud import bigquery
from src.config import GCP_BUCKET
from src.config import GCP_PROJECT
from src.config import BQ_DATASET


def cargar(tablas):
    storage_client = storage.Client(project=GCP_PROJECT)
    bq_client = bigquery.Client(project=GCP_PROJECT)
    bucket = storage_client.bucket(GCP_BUCKET)
    try:
        for nombre, tabla in tablas.items():
            blob = bucket.blob(f"ecommerce/{nombre}.csv")
            blob.upload_from_string(tabla.to_csv(index=False),
                                    content_type="text/csv")
            table_id = f"{GCP_PROJECT}.{BQ_DATASET}.{nombre}"
            job = bq_client.load_table_from_dataframe(tabla, table_id,
                                                      job_config=bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE"))
            job.result()
            print(f"CSV subido a gs://{GCP_BUCKET}/ecommerce/{nombre}.csv")
            print(f"Datos cargados en BigQuery: {table_id}")
    except Exception as e:
        print(f"Hubo un problema con la carga: {e}")

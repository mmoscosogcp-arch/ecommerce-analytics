# E-commerce Analytics — Pipeline ETL con Star Schema en GCP

Pipeline de datos end-to-end que procesa +100.000 órdenes del dataset público de Olist (e-commerce brasileño), construye un modelo dimensional (star schema) y lo carga en Google Cloud Platform para análisis.

## Arquitectura

```
CSV (Olist Dataset)
      │
      ▼
  [Extract]  ─── Lee 8 archivos CSV desde data/raw/
      │
      ▼
 [Transform] ─── Construye star schema (5 tablas)
      │
      ▼
   [Load]    ─── Sube a Cloud Storage + BigQuery
```

## Modelo de datos (Star Schema)

```
                    ┌─────────────────┐
                    │   fact_orders   │
                    │─────────────────│
              ┌────▶│ order_id        │◀────┐
              │     │ customer_id     │     │
              │     │ product_id      │     │
              │     │ seller_id       │     │
              │     │ payment_type    │     │
              │     │ payment_value   │     │
              │     │ price           │     │
              │     │ review_score    │     │
              │     │ delivery_days   │     │
              │     │ delay_days      │     │
              │     └─────────────────┘     │
              │                             │
   ┌──────────┴──┐                   ┌──────┴──────┐
   │dim_customers│                   │ dim_sellers │
   │─────────────│                   │─────────────│
   │ customer_id │                   │ seller_id   │
   │ city        │                   │ city        │
   │ state       │                   │ state       │
   └─────────────┘                   └─────────────┘

   ┌─────────────┐                   ┌─────────────┐
   │dim_products │                   │  dim_date   │
   │─────────────│                   │─────────────│
   │ product_id  │                   │ order_id    │
   │ category_en │                   │ anio / mes  │
   └─────────────┘                   │ trimestre   │
                                     │ dia_semana  │
                                     └─────────────┘
```

## Stack tecnológico

| Capa | Tecnología |
|------|-----------|
| Lenguaje | Python 3.14 |
| Transformación | pandas |
| Almacenamiento | Google Cloud Storage |
| Data Warehouse | Google BigQuery |
| Credenciales | Service Account + python-dotenv |
| Serialización | pyarrow |

## Estructura del proyecto

```
ecommerce-analytics/
├── main.py              # Punto de entrada del pipeline
├── src/
│   ├── config.py        # Variables de entorno y configuración GCP
│   ├── extract.py       # Carga de CSVs a DataFrames
│   ├── transform.py     # Construcción del star schema
│   └── load.py          # Carga a Cloud Storage y BigQuery
├── dags/                # DAG de Apache Airflow (orquestación)
├── data/
│   ├── raw/             # Archivos CSV originales (excluidos del repo)
│   └── clean/           # Datos procesados (excluidos del repo)
├── requirements.txt
└── .gitignore
```

## Cómo ejecutar

### 1. Clonar el repositorio

```bash
git clone https://github.com/mmoscosogcp-arch/ecommerce-analytics.git
cd ecommerce-analytics
```

### 2. Crear entorno virtual e instalar dependencias

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configurar credenciales GCP

Crear un archivo `.env` en la raíz del proyecto:

```
GOOGLE_APPLICATION_CREDENTIALS=/ruta/a/tu/service-account.json
```

### 4. Agregar los datos

Descargar el [dataset de Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) y colocar los CSV en `data/raw/`.

### 5. Correr el pipeline

```bash
python main.py
```

## Resultados

Al ejecutar el pipeline se cargan las siguientes tablas en BigQuery:

| Tabla | Filas | Descripción |
|-------|-------|-------------|
| fact_orders | 119.143 | Órdenes con métricas de entrega y pago |
| dim_customers | 99.441 | Clientes únicos con ciudad y estado |
| dim_products | 32.951 | Productos con categoría en inglés |
| dim_sellers | 3.095 | Vendedores con ciudad y estado |
| dim_date | 99.441 | Dimensión temporal con año, mes, trimestre |

## Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — datos reales de +100k órdenes entre 2016 y 2018.

## Autor

Michael Moscoso — [Portafolio](https://mmoscosogcp-arch.github.io/portafolio)

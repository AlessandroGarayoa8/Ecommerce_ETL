import pandas as pd
from sqlalchemy import create_engine, text
import time
import logging
import os 
from dotenv import load_dotenv
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

#Conexión BD
load_dotenv()
DB_URL = os.getenv("DB_URL")
if not DB_URL:
     raise ValueError("No se encontró DB_URL en el archivo '.env'")

S3_BUCKET = os.getenv("S3_BUCKET")
if not S3_BUCKET:
     raise ValueError("No se encontró S3_BUCKET en el archivo '.env'")

S3_RAW_PATH = f"s3://{S3_BUCKET}/raw"

CUSTOMER_FILE_PATH = f"{S3_RAW_PATH}/olist_customers_dataset.csv"
PURCHASES_FILE_PATH = f"{S3_RAW_PATH}/olist_order_items_dataset.csv"
PAYMENTS_FILE_PATH = f"{S3_RAW_PATH}/olist_order_payments_dataset.csv"
REVIEWS_FILE_PATH = f"{S3_RAW_PATH}/olist_order_reviews_dataset.csv"
ORDERS_FILE_PATH = f"{S3_RAW_PATH}/olist_orders_dataset.csv"
PRODUCTS_FILE_PATH = f"{S3_RAW_PATH}/olist_products_dataset.csv"
SELLERS_FILE_PATH = f"{S3_RAW_PATH}/olist_sellers_dataset.csv"

def loader_schema():
    start_time = time.time()
    engine = create_engine(DB_URL)

    try:
        #Carga df
            df_customers = pd.read_csv(CUSTOMER_FILE_PATH)
            df_purchases = pd.read_csv(PURCHASES_FILE_PATH)
            df_orders = pd.read_csv(ORDERS_FILE_PATH)
            df_products = pd.read_csv(PRODUCTS_FILE_PATH)
            df_sellers = pd.read_csv(SELLERS_FILE_PATH)
            df_payments = pd.read_csv(PAYMENTS_FILE_PATH)
            df_reviews = pd.read_csv(REVIEWS_FILE_PATH)
        
            print("\n" + "="*50)
            print("1. Limpieza y carga de datos...")
            print("="*50)
        
            #Limpieza df_customers
            logging.info("Cargando tabla customers...")
            df_customers['customer_zip_code_prefix'] = (
                df_customers['customer_zip_code_prefix']
                .astype(str)
                .str.zfill(5)
            )
            columnas_customers = [
                'customer_id',
                'customer_unique_id',
                'customer_zip_code_prefix',
                'customer_city',
                'customer_state'
            ]
            df_customers = df_customers[columnas_customers]
        
            #Limpieza y carga de products
            logging.info("Limpiando Products...")
            df_products['product_category_name'] = df_products['product_category_name'].fillna('Unknown')
            
            columnas_products = [
                'product_id',
                'product_category_name'
            ]
            
            df_products = df_products[columnas_products]
        
            #Limpieza y carga de sellers
            logging.info("Limpiando Sellers")
            df_sellers['seller_zip_code_prefix'] = (
                df_sellers['seller_zip_code_prefix']
                .astype(str)
                .str.zfill(5)
            )
        
            columnas_sellers = [
                'seller_id',
                'seller_zip_code_prefix',
                'seller_city',
                'seller_state'
            ]
        
            df_sellers = df_sellers[columnas_sellers]
        
            #Limpieza y carga de Payments
            logging.info("Limpiando Payments...")
        
            columnas_payments = [
                'order_id',
                'payment_type',
                'payment_installments',
                'payment_value'
            ]
            df_payments = df_payments[columnas_payments]
        
            #Limpieza y carga de Orders
            logging.info("Limpiando Orders...")
            df_orders['order_purchase_timestamp'] = pd.to_datetime(df_orders['order_purchase_timestamp'])
            df_orders['order_approved_at'] = pd.to_datetime(df_orders['order_approved_at'])
            df_orders['order_delivered_carrier_date'] = pd.to_datetime(df_orders['order_delivered_carrier_date'])
            df_orders['order_delivered_customer_date'] = pd.to_datetime(df_orders['order_delivered_customer_date'])
            df_orders['order_estimated_delivery_date'] = pd.to_datetime(df_orders['order_estimated_delivery_date'])
        
            columnas_orders = [
                'order_id',
                'customer_id',
                'order_status',
                'order_purchase_timestamp',
                'order_approved_at',
                'order_delivered_carrier_date',
                'order_delivered_customer_date',
                'order_estimated_delivery_date'
            ]
            df_orders = df_orders[columnas_orders]
            #convertimos los NaT a None, para asegurar que lleguen NULL a la BD correctamente y no haya errores en la ejecución
            df_orders = df_orders.where(pd.notnull(df_orders), None) 
        
            #Limpieza y carga de 
            logging.info("Limpiando Purchases...")
            columnas_purchases = [
                'order_id',
                'product_id',
                'seller_id',
                'price',
                'freight_value'
            ]
        
            df_purchases = df_purchases[columnas_purchases]
        
            #Limpieza y carga de reviews
            logging.info("Limpiando Reviews...")
            columnas_reviews = [
                'review_id',
                'order_id',
                'review_score'
            ]
        
            df_reviews = df_reviews[columnas_reviews]
        
            #Limpiar tablas antes de cargar para permitir re-ejecuciones limpias
            with engine.begin() as conn:
                conn.execute(text("TRUNCATE TABLE Customers, Products, Orders, Sellers, Purchases, Payments, Reviews RESTART IDENTITY CASCADE;"))
        
                logging.info("Preparando carga a la BD...")
                #Carga a PostrgreSQL en bloques de 10,000 filas
                df_customers.to_sql(
                    name='customers',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                df_products.to_sql(
                    name='products',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                df_sellers.to_sql(
                    name='sellers',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                df_orders.to_sql(
                    name='orders',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                df_payments.to_sql(
                    name='payments',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                df_purchases.to_sql(
                    name='purchases',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )   
            
                df_reviews.to_sql(
                    name='reviews',
                    con=conn,
                    if_exists='append',
                    index=False,
                    chunksize=2000,
                    method='multi'
                )
            
                conn.execute(text("ANALYZE;"))

    except Exception as e:
         print(f"Error crítico en el ETL, se revertirán los cambios: {e}")
         raise
    
    finally:
         engine.dispose()

if __name__ == "__main__":
    loader_schema()
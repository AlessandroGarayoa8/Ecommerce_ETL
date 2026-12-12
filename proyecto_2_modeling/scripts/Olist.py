import pandas as pd
import os

CUSTOMER_FILE_PATH = "../data/olist_customers_dataset.csv"
GEOLOCATION_FILE_PATH = "../data/olist_geolocation_dataset.csv"
ITEMS_FILE_PATH = "../data/olist_order_items_dataset.csv"
PAYMENTS_FILE_PATH = "../data/olist_order_payments_dataset.csv"
REVIEWS_FILE_PATH = "../data/olist_order_reviews_dataset.csv"
ORDERS_FILE_PATH = "../data/olist_orders_dataset.csv"
PRODUCTS_FILE_PATH = "../data/olist_products_dataset.csv"
SELLERS_FILE_PATH = "../data/olist_sellers_dataset.csv"

rutas_de_datasets = {
    "customer":    CUSTOMER_FILE_PATH,
    "geolocation": GEOLOCATION_FILE_PATH,
    "items":       ITEMS_FILE_PATH,
    "payments":    PAYMENTS_FILE_PATH,
    "reviews":     REVIEWS_FILE_PATH,
    "orders":      ORDERS_FILE_PATH,
    "products":    PRODUCTS_FILE_PATH,
    "sellers":     SELLERS_FILE_PATH,
}

def data_audit():
        # 1. Verificar que existan todos los archivos
    rutas_faltantes = [
        nombre for nombre, ruta in rutas_de_datasets.items()
        if not os.path.exists(ruta)
    ]

    if rutas_faltantes:
        print(f"Archivos no encontrados: {rutas_faltantes}")
        return

    print("✅ Todos los archivos encontrados\n")

    # 2. Leer todos los datasets en un diccionario
    dataframes_por_nombre = {
        nombre: pd.read_csv(ruta)
        for nombre, ruta in rutas_de_datasets.items()
    }

        # 3. Mostrar las columnas de cada dataset
    print("=" * 60)
    print("Nombres de columnas por dataset")
    print("=" * 60)

    for nombre, dataframe in dataframes_por_nombre.items():
        nombres_columnas = dataframe.columns.tolist()
        total_filas = dataframe.shape[0]
        total_columnas = dataframe.shape[1]

        print(f"\n[{nombre}]  ({total_filas:,} filas × {total_columnas} columnas)")
        for indice, nombre_columna in enumerate(nombres_columnas, start=1):
            print(f"  {indice}. {nombre_columna}")

    #Auditoria de valores nulos
    print("\n" + "="*50)
    print("Auditoria nulos")
    print("="*50)

    for nombre, dataframe in dataframes_por_nombre.items():
        total_filas = dataframe.shape[0]
        conteo_nulos_x_columna = dataframe.isnull().sum()
        porcentaje_nulos_x_columna = (conteo_nulos_x_columna / total_filas * 100).round(2)

        resumen_nulos = pd.DataFrame({
            "conteo_nulos": conteo_nulos_x_columna,
            "porcentaje_nulos": porcentaje_nulos_x_columna,
        })

        columnas_con_nulos = resumen_nulos[resumen_nulos['conteo_nulos'] > 0]

        print(f"\n [{nombre}] ({total_filas:,} filas)")

        if columnas_con_nulos.empty:
            print("Sin valores nulos")
        else:
            print(columnas_con_nulos.to_string())



if __name__ == "__main__":
    data_audit()
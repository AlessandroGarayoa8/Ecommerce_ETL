import pandas as pd
import os

ORDERS_FILE_PATH = "../data/olist_orders_dataset.csv"

def data_audit():
    if not os.path.exists(ORDERS_FILE_PATH):
        print(f"Archivo no encontrado: {ORDERS_FILE_PATH}")
        return

    #Leyendo dataset
    orders_df = pd.read_csv(ORDERS_FILE_PATH)
    print(orders_df.head(10))

    print("\n" + "="*50)
    print("1. Resumen dataset:")
    print("="*50)
    total_filas = orders_df.shape[0]
    total_columnas = orders_df.shape[1]
    print(f"Filas totales: {total_filas:,}")
    print(f"Columnas totales: {total_columnas:,}")

    nombre_columnas = orders_df.columns.tolist()
    print(f"Nombres de las columnas: {nombre_columnas}")

    #auditoría de valores nulos
    print("\n" + "="*50)
    print("2. Auditoria valores nulos:")
    print("="*50)

    conteo_nulos_x_columna = orders_df.isnull().sum()
    porcentaje_nulos_x_col = (conteo_nulos_x_columna / total_filas * 100).round(2)
    resumen_nulos = pd.DataFrame({
        "conteo_nulos": conteo_nulos_x_columna,
        "porcentaje_nulos": porcentaje_nulos_x_col,
    })
    print(resumen_nulos)

    total_celdas_nulas = conteo_nulos_x_columna.sum()
    veredicto_nulos = 'sin nulos' if total_celdas_nulas == 0 else 'revisar'
    print(f"\n Total de celdas nulas: {total_celdas_nulas:,} {veredicto_nulos}")

    #Verificación de duplicados
    print("\n" + "="*50)
    print("3. Duplicados:")
    print("="*50)

    conteo_filas_duplicadas = orders_df.duplicated().sum()
    conteo_order_id = orders_df['order_id'].nunique()
    conteo_order_id_duplicados = orders_df.duplicated(subset=['order_id']).sum()
    conteo_customer_id = orders_df['customer_id'].nunique()

    print(f"Filas duplicadas: {conteo_filas_duplicadas:,}")
    print(f"Conteo Order Id único: {conteo_order_id:,}")
    print(f"Conteo Order Id duplicado: {conteo_order_id_duplicados:,}")
    print(f"Conteo de customer Id único: {conteo_customer_id:,}")

    veredicto_PK = 'PK válida' if conteo_order_id_duplicados == 0 else 'PK no válida'
    print(f"Validación de Primary Key: {veredicto_PK}")

    #Métricas de negocio
    print("\n" + "="*50)
    print("4. Métricas de negocio:")
    print("="*50)


if __name__ == "__main__":
    data_audit()
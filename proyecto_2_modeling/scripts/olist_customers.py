import pandas as pd
import os

CUSTOMER_FILE_PATH = "../data/olist_customers_dataset.csv"

def data_audit():
    # revisar si el archivo existe
    if not os.path.exists(CUSTOMER_FILE_PATH):
        print(f"Archivo no encontrado: {CUSTOMER_FILE_PATH}")
        return

    #Leyendo el dataset
    customer_df = pd.read_csv(CUSTOMER_FILE_PATH)
    print(customer_df.head(10))

    # Resumen del dataset
    print("\n" + "="*50)
    print("1. Resumen dataset:")
    print("="*50)
    total_filas = customer_df.shape[0]
    total_columnas = customer_df.shape[1]
    print(f"Filas totales: {total_filas:,}")
    print(f"Columnas totales: {total_columnas:,}")

    nombre_columnas = customer_df.columns.tolist()
    print(f"Nombres de las columnas: {nombre_columnas}")

    # Auditoría de valores nulos
    print("\n" + "="*50)
    print("2. Auditoria valores nulos:")
    print("="*50)

    conteo_nulos_x_columna = customer_df.isnull().sum()
    porcentaje_nulos_x_col = (conteo_nulos_x_columna / total_filas * 100).round(2)
    resumen_nulos = pd.DataFrame({
        "conteo_nulos": conteo_nulos_x_columna,
        "porcentaje_nulos": porcentaje_nulos_x_col,
    })
    print(resumen_nulos)

    total_celdas_nulas = conteo_nulos_x_columna.sum()
    veredicto_nulos = "sin nulos" if total_celdas_nulas == 0 else "revisar"
    print(f"\n Total de celdas nulas: {total_celdas_nulas:,} {veredicto_nulos}")

    #Verificación de duplicados
    print("\n" + "="*50)
    print("3. Duplicados:")
    print("="*50)

    conteo_filas_duplicadas = customer_df.duplicated().sum()
    conteo_customer_id_unicos = customer_df['customer_id'].nunique()
    conteo_customer_uniq_id_unicos = customer_df['customer_unique_id'].nunique()
    conteo_customer_id_duplicados = customer_df.duplicated(subset=['customer_id']).sum()

    print(f"Filas duplicadas: {conteo_filas_duplicadas:,}")
    print(f"Customer Id únicos: {conteo_customer_id_unicos:,}")
    print(f"Customer Uniq Id: {conteo_customer_uniq_id_unicos:,}")
    print(f"Conteo Customer Id duplicados: {conteo_customer_id_duplicados:,}")

    conteo_ctes_multi_pedidos = (conteo_customer_id_unicos - conteo_customer_uniq_id_unicos)
    print(f"Clientes con más de un pedido: {conteo_ctes_multi_pedidos:,}")

    veredicto_PK = "PK válida" if conteo_customer_id_duplicados == 0 else "PK no válida"

    print(f"Validación de llave primaria: {veredicto_PK}")

    #Métricas de negocio
    print("\n" + "="*50)
    print("4. Métricas de negocio:")
    print("="*50)

    #Clientes únicos por ciudad
    clientes_unicos_x_ciudad = (customer_df.groupby("customer_city")['customer_unique_id'].nunique().sort_values(ascending=False))
    print("Top 10 ciudades con más clientes: ")
    print(clientes_unicos_x_ciudad.head(10))

    #Clientes por estado
    clientes_unicos_x_estado = (customer_df.groupby('customer_state')['customer_unique_id'].nunique().sort_values(ascending=False))
    print("\n Top 10 estados con más clientes")
    print(clientes_unicos_x_estado.head(10))


if __name__ == "__main__":
    data_audit()
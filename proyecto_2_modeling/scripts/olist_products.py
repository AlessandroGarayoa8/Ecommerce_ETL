import pandas as pd
import os

PRODUCTS_FILE_PATH = "../data/olist_products_dataset.csv"

def data_audit():
    # revisar si el archivo existe
    if not os.path.exists(PRODUCTS_FILE_PATH):
        print(f"Archivo no encontrado: {PRODUCTS_FILE_PATH}")
        return

    #Leyendo el dataset
    products_df = pd.read_csv(PRODUCTS_FILE_PATH)
    print(products_df.head(10))

    # Resumen del dataset
    print("\n" + "="*50)
    print("1. Resumen dataset:")
    print("="*50)
    total_filas = products_df.shape[0]
    total_columnas = products_df.shape[1]
    print(f"Filas totales: {total_filas:,}")
    print(f"Columnas totales: {total_columnas:,}")

    nombre_columnas = products_df.columns.tolist()
    print(f"Nombres de las columnas: {nombre_columnas}")

    # Auditoría de valores nulos
    print("\n" + "="*50)
    print("2. Auditoria valores nulos:")
    print("="*50)

    conteo_nulos_x_columna = products_df.isnull().sum()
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

    conteo_filas_duplicadas = products_df.duplicated().sum()
    conteo_products_id_unicos = products_df['product_id'].nunique()
    
    conteo_products_id_duplicados = products_df.duplicated(subset=['product_id']).sum()

    print(f"Filas duplicadas: {conteo_filas_duplicadas:,}")
    print(f"Customer Id únicos: {conteo_products_id_unicos:,}")
    print(f"Conteo Customer Id duplicados: {conteo_products_id_duplicados:,}")


    veredicto_PK = "PK válida" if conteo_products_id_duplicados == 0 else "PK no válida"

    print(f"Validación de llave primaria: {veredicto_PK}")


if __name__ == "__main__":
    data_audit()
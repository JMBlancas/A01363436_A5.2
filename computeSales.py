"""
Programa: computeSales.py
Descripción: Calcula el total de ventas usando un catálogo de precios
y un registro de ventas en formato JSON.
"""

import json
import sys
import time


def cargar_json(nombre_archivo):
    """Carga un archivo JSON y devuelve su contenido."""
    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {nombre_archivo}")
    except json.JSONDecodeError:
        print(f"Error: Formato JSON inválido en {nombre_archivo}")
    return None


def main():
    """Función principal del programa."""
    if len(sys.argv) != 3:
        print("Uso correcto:")
        print("python computeSales.py priceCatalogue.json salesRecord.json")
        sys.exit(1)

    inicio = time.time()

    archivo_precios = sys.argv[1]
    archivo_ventas = sys.argv[2]

    precios = cargar_json(archivo_precios)
    ventas = cargar_json(archivo_ventas)

    if precios is None or ventas is None:
        sys.exit(1)

    diccionario_precios = {}

    for item in precios:
        producto = item["product"]
        precio = item["price"]
        diccionario_precios[producto] = precio

    total = 0

    for venta in ventas:
        producto = venta["product"]
        cantidad = venta["quantity"]

        if producto in diccionario_precios:
            total += diccionario_precios[producto] * cantidad
        else:
            print(f"Advertencia: {producto} no existe en el catálogo.")

    fin = time.time()
    tiempo_ejecucion = fin - inicio

    print("\nRESULTADOS DE VENTAS")
    print("-------------------------")
    print(f"Total de ventas: ${total:.2f}")
    print(f"Tiempo de ejecución: {tiempo_ejecucion:.4f} segundos")

    with open("SalesResults.txt", "w", encoding="utf-8") as archivo:
        archivo.write("RESULTADOS DE VENTAS\n")
        archivo.write("-------------------------\n")
        archivo.write(f"Total de ventas: ${total:.2f}\n")
        archivo.write(
            f"Tiempo de ejecución: {tiempo_ejecucion:.4f} segundos\n"
        )


if __name__ == "__main__":
    main()

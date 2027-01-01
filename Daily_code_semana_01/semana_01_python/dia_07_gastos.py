"""Día 7: Mini proyecto, gestor de gastos

Hoy juntas todo lo de la semana en un programa que puedes usar de verdad. El
menú ya está hecho. Te toca escribir las cuatro funciones que lo hacen
funcionar.

Cada gasto es un diccionario:

    {"concepto": "Café", "monto": 45.0, "categoria": "Comida"}

Para guardar listas y diccionarios en un archivo se usa JSON:

    import json

    with open("datos.json", "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, ensure_ascii=False, indent=2)

    with open("datos.json", encoding="utf-8") as archivo:
        datos = json.load(archivo)

Revisa tu avance con:   python revisar.py 7
Y usa tu programa con:  python semana_01_python/dia_07_gastos.py
"""

import json
from pathlib import Path

ARCHIVO = Path(__file__).with_name("gastos.json")


def agregar_gasto(gastos, concepto, monto, categoria):
    """1. Agrega un gasto al final de la lista gastos. No devuelve nada.

    Si el monto es 0 o negativo, lanza un ValueError y no agregues nada.
    """
    raise NotImplementedError


def total_por_categoria(gastos):
    """2. Devuelve un diccionario con la suma de cada categoría.

    Dos gastos de "Comida" (45 y 100) y uno de "Transporte" (20)
        -> {"Comida": 145, "Transporte": 20}
    """
    raise NotImplementedError


def guardar(gastos, ruta):
    """3. Guarda la lista de gastos en un archivo JSON."""
    raise NotImplementedError


def cargar(ruta):
    """4. Lee los gastos de un archivo JSON.

    Si el archivo no existe, devuelve una lista vacía.
    """
    raise NotImplementedError


# ---------------------------------------------------------------------------
# El menú ya está hecho. Léelo: usa las funciones que escribiste arriba.
# ---------------------------------------------------------------------------

def menu():
    gastos = cargar(ARCHIVO)

    while True:
        print("\n1) Agregar gasto   2) Ver totales   3) Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            concepto = input("Concepto: ").strip()
            categoria = input("Categoría: ").strip()
            try:
                monto = float(input("Monto: "))
                agregar_gasto(gastos, concepto, monto, categoria)
            except ValueError as error:
                print(f"No se agregó: {error}")
                continue
            guardar(gastos, ARCHIVO)
            print("Guardado.")

        elif opcion == "2":
            for categoria, total in total_por_categoria(gastos).items():
                print(f"  {categoria}: ${total:,.2f}")

        elif opcion == "3":
            break


if __name__ == "__main__":
    menu()

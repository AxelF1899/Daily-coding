"""Soluciones del día 7. El menú está en tu archivo; aquí van las 4 funciones."""

import json


def agregar_gasto(gastos, concepto, monto, categoria):
    # Se valida antes de agregar, para no dejar un gasto malo en la lista.
    if monto <= 0:
        raise ValueError("El monto debe ser mayor que cero")
    gastos.append({"concepto": concepto, "monto": monto, "categoria": categoria})


def total_por_categoria(gastos):
    totales = {}
    for gasto in gastos:
        categoria = gasto["categoria"]
        totales[categoria] = totales.get(categoria, 0) + gasto["monto"]
    return totales


def guardar(gastos, ruta):
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(gastos, archivo, ensure_ascii=False, indent=2)


def cargar(ruta):
    try:
        with open(ruta, encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []

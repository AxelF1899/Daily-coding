"""Soluciones del día 6."""


def a_numero(texto):
    try:
        return float(texto)
    except ValueError:
        return None


def dividir(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero")
    return a / b


def sumar_archivo(ruta):
    total = 0.0
    try:
        with open(ruta, encoding="utf-8") as archivo:
            for linea in archivo:
                numero = a_numero(linea)
                # «is not None» y no solo «if numero»: el 0 también es válido.
                if numero is not None:
                    total += numero
    except FileNotFoundError:
        return 0.0
    return total

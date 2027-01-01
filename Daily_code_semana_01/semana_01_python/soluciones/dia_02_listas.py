"""Soluciones del día 2."""


def cuadrados_de_pares(numeros):
    return [n ** 2 for n in numeros if n % 2 == 0]


def sin_repetidos(lista):
    # El set responde rápido si algo ya salió. La lista guarda el orden.
    vistos = set()
    resultado = []
    for elemento in lista:
        if elemento not in vistos:
            vistos.add(elemento)
            resultado.append(elemento)
    return resultado


def rotar(lista, k):
    # Sin esta revisión, k % len(lista) dividiría entre cero.
    if not lista:
        return []
    corte = len(lista) - k % len(lista)
    return lista[corte:] + lista[:corte]

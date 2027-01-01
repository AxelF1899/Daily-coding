"""Soluciones del día 4."""


def en_comun(a, b):
    return sorted(set(a) & set(b))


def estadisticas(numeros):
    if not numeros:
        return None

    # Se empieza con el primer número y no con 0: si todos fueran negativos,
    # el máximo saldría 0 aunque no esté en la lista.
    minimo = maximo = numeros[0]
    suma = 0
    for n in numeros:
        if n < minimo:
            minimo = n
        if n > maximo:
            maximo = n
        suma += n
    return minimo, maximo, suma / len(numeros)


def tramo_sin_repetir(texto):
    mejor = 0
    for inicio in range(len(texto)):
        vistas = set()
        for letra in texto[inicio:]:
            if letra in vistas:
                break
            vistas.add(letra)
        mejor = max(mejor, len(vistas))
    return mejor

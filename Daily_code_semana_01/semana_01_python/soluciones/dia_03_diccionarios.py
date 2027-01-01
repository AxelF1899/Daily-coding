"""Soluciones del día 3."""


def contar_palabras(texto):
    cuenta = {}
    # split() sin argumentos ignora los espacios de más.
    for palabra in texto.lower().split():
        cuenta[palabra] = cuenta.get(palabra, 0) + 1
    return cuenta


def agrupar_por_inicial(palabras):
    grupos = {}
    for palabra in palabras:
        # setdefault crea la lista vacía la primera vez y luego la devuelve.
        grupos.setdefault(palabra[0], []).append(palabra)
    return grupos


def dos_que_suman(numeros, objetivo):
    # Con dos ciclos, 1000 números piden hasta 500 mil comparaciones. Con un
    # diccionario basta una pasada: 1000 pasos.
    posiciones = {}
    for i, numero in enumerate(numeros):
        falta = objetivo - numero
        if falta in posiciones:
            return posiciones[falta], i
        posiciones[numero] = i
    return None

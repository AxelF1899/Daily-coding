"""Día 4: Conjuntos y tuplas

Un conjunto (set) no admite repetidos y responde muy rápido si algo está o no:

    a = {1, 2, 3}
    b = {3, 4}
    a & b           # {3}            en los dos
    a | b           # {1, 2, 3, 4}   en cualquiera
    a - b           # {1, 2}         solo en a
    vacio = set()   # ojo: {} crea un diccionario

Una tupla agrupa valores fijos. Sirve para devolver varios a la vez:

    def dividir_cuenta(total, personas):
        return total // personas, total % personas

    por_persona, sobra = dividir_cuenta(100, 3)    # 33 y 1

Revisa tu avance con:  python revisar.py 4
"""


def en_comun(a, b):
    """1. Calentamiento. Devuelve lo que está en las dos listas.

    El resultado es una lista ordenada y sin repetidos.

    en_comun([3, 1, 2, 3], [3, 2, 9])  -> [2, 3]
    """
    raise NotImplementedError


def estadisticas(numeros):
    """2. Principal. Devuelve una tupla (mínimo, máximo, promedio).

    Si la lista está vacía, devuelve None.

    estadisticas([4, 8, 6])  -> (4, 8, 6.0)

    Hazlo sin min(), max() ni sum(): recorre la lista una sola vez.
    """
    raise NotImplementedError


def tramo_sin_repetir(texto):
    """3. Reto. ¿Cuánto mide el tramo más largo sin letras repetidas?

    tramo_sin_repetir("abcabcbb")  -> 3    ("abc")
    tramo_sin_repetir("bbbb")      -> 1    ("b")
    tramo_sin_repetir("pwwkew")    -> 3    ("wke")
    tramo_sin_repetir("")          -> 0

    Pista: empieza en cada posición y avanza guardando las letras en un set
    hasta que una se repita. En la semana 4 lo harás de una forma más rápida.
    """
    raise NotImplementedError

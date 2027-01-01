"""Día 3: Diccionarios

Un diccionario guarda pares clave -> valor y encuentra una clave casi al
instante, aunque tenga millones. Por eso aparece tanto en entrevistas.

    edades = {"Ana": 30, "Luis": 25}
    edades["Ana"]                # 30
    edades.get("Eva", 0)         # 0: no existe, así que da el valor por defecto
    "Luis" in edades             # True

    for nombre, edad in edades.items():
        print(nombre, edad)

Para recorrer una lista con su posición usa enumerate:

    for i, letra in enumerate(["a", "b"]):
        print(i, letra)          # 0 a, luego 1 b

Revisa tu avance con:  python revisar.py 3
"""


def contar_palabras(texto):
    """1. Calentamiento. Cuenta cuántas veces aparece cada palabra.

    No distingas mayúsculas. Las palabras están separadas por espacios.

    contar_palabras("Sol luna sol")  -> {"sol": 2, "luna": 1}
    """
    raise NotImplementedError


def agrupar_por_inicial(palabras):
    """2. Principal. Agrupa las palabras según su primera letra.

    agrupar_por_inicial(["pan", "sal", "pera"])
        -> {"p": ["pan", "pera"], "s": ["sal"]}

    Las palabras vienen en minúsculas y ninguna está vacía.
    """
    raise NotImplementedError


def dos_que_suman(numeros, objetivo):
    """3. Reto. Encuentra las posiciones de dos números que suman el objetivo.

    Devuelve una tupla con la posición menor primero, o None si no hay pareja.
    Nunca hay más de una pareja correcta.

    dos_que_suman([2, 7, 11, 15], 9)  -> (0, 1)
    dos_que_suman([1, 2], 10)         -> None

    Es una pregunta clásica de entrevista. Primero resuélvelo con dos ciclos.
    Luego intenta con uno solo.

    Pista: en cada número pregúntate cuánto le falta para llegar al objetivo y
    si ya viste ese número antes.
    """
    raise NotImplementedError

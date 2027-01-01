"""Día 5: Funciones

Un parámetro puede tener un valor por defecto, y *args recibe todos los que
lleguen, como una tupla:

    def precio_final(precio, iva=0.16):
        return precio * (1 + iva)

    def sumar(*numeros):
        return sum(numeros)

    sumar(1, 2, 3)      # 6

Una función también es un valor: se puede guardar o pasar a otra. sorted usa
la función key para saber por qué ordenar. lambda crea una función corta:

    palabras = ["pera", "uva", "manzana"]
    sorted(palabras, key=len)                    # ['uva', 'pera', 'manzana']
    sorted(palabras, key=lambda p: p[-1])        # por la última letra

Si key devuelve una tupla, ordena por lo primero y desempata con lo segundo.

Revisa tu avance con:  python revisar.py 5
"""


def saludar(nombre):
    """1. Calentamiento. Agrega un parámetro saludo que por defecto sea "Hola".

    saludar("Ana")                 -> "¡Hola, Ana!"
    saludar("Ana", "Buenos días")  -> "¡Buenos días, Ana!"
    """
    raise NotImplementedError


def ordenar_por_nota(alumnos):
    """2. Principal. Ordena de la nota más alta a la más baja.

    Cada alumno es una tupla (nombre, nota). Si hay empate, va primero el que
    esté antes en el alfabeto.

    ordenar_por_nota([("Luis", 8), ("Eva", 10), ("Ana", 8)])
        -> [("Eva", 10), ("Ana", 8), ("Luis", 8)]

    Pista: para ordenar números de mayor a menor puedes usar su negativo.
    """
    raise NotImplementedError


def aplicar_todas(valor, *funciones):
    """3. Reto. Pasa el valor por cada función, en orden.

    El resultado de una función es la entrada de la siguiente.

    aplicar_todas(3, doble, sumar_uno)  -> 7     (3 -> 6 -> 7)
    aplicar_todas(3, sumar_uno, doble)  -> 8     (3 -> 4 -> 8)
    aplicar_todas(3)                    -> 3
    """
    raise NotImplementedError

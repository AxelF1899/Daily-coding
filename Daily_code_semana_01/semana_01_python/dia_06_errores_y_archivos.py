"""Día 6: Errores y archivos

try/except atiende un error sin que el programa se caiga. Nombra siempre el
error que esperas. Un except sin nombre también esconde los que no esperabas.

    try:
        edad = int("doce")
    except ValueError:
        edad = 0

Con raise avisas que algo no es válido:

    raise ValueError("La edad no puede ser negativa")

with abre un archivo y lo cierra solo, aunque ocurra un error:

    with open("notas.txt", encoding="utf-8") as archivo:
        for linea in archivo:
            print(linea.strip())     # strip quita el salto de línea

Si el archivo no existe, open lanza FileNotFoundError.

Revisa tu avance con:  python revisar.py 6
"""


def a_numero(texto):
    """1. Calentamiento. Convierte un texto a float, o devuelve None si no se puede.

    a_numero("12.5")  -> 12.5
    a_numero("hola")  -> None
    """
    raise NotImplementedError


def dividir(a, b):
    """2. Principal. Divide a entre b.

    Si b es 0, lanza un ValueError con un mensaje que explique el problema.

    dividir(10, 4)  -> 2.5
    dividir(10, 0)  -> ValueError
    """
    raise NotImplementedError


def sumar_archivo(ruta):
    """3. Reto. Suma los números de un archivo que trae uno por línea.

    Ignora las líneas vacías y las que no sean números. Si el archivo no
    existe, devuelve 0.0.

    Un archivo con estas líneas:    10
                                    hola

                                    2.5
    da como resultado 12.5

    Pista: ya tienes una función que convierte texto a número.
    """
    raise NotImplementedError

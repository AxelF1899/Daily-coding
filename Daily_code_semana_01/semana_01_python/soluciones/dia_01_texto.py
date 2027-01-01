"""Soluciones del día 1. Si la tuya es distinta y pasa las pruebas, está bien."""


def contar_vocales(texto):
    # lower() primero, así solo hay que listar las vocales en minúscula.
    return sum(1 for letra in texto.lower() if letra in "aeiouáéíóúü")


def es_palindromo(texto):
    limpio = "".join(letra for letra in texto.lower() if letra.isalnum())
    return limpio == limpio[::-1]


def comprimir(texto):
    if not texto:
        return ""

    partes = []
    actual = texto[0]
    cuenta = 0
    for letra in texto:
        if letra == actual:
            cuenta += 1
        else:
            partes.append(f"{actual}{cuenta}")
            actual = letra
            cuenta = 1
    # Al terminar el ciclo, el último grupo todavía no se ha anotado.
    partes.append(f"{actual}{cuenta}")
    return "".join(partes)

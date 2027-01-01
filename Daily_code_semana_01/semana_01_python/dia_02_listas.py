"""Día 2: Listas

Una comprensión de lista crea una lista nueva en una sola línea:

    precios = [10, 25, 40]
    [p * 2 for p in precios]            # [20, 50, 80]
    [p for p in precios if p > 20]      # [25, 40]

Los cortes (slicing) sacan un pedazo sin tocar la lista original:

    precios[:2]     # [10, 25]   los dos primeros
    precios[-1:]    # [40]       el último, como lista
    precios[1:]     # [25, 40]   del segundo en adelante

Revisa tu avance con:  python revisar.py 2
"""


def cuadrados_de_pares(numeros):
    """1. Calentamiento. Devuelve el cuadrado de cada número par.

    cuadrados_de_pares([1, 2, 3, 4])  -> [4, 16]

    Hazlo en una sola línea, con una comprensión de lista.
    """
    #raise NotImplementedError
    return[x**2 for x in numeros if x%2==0]


def sin_repetidos(lista):
    """2. Principal. Quita los repetidos y conserva el orden de aparición.

    sin_repetidos([3, 1, 3, 2, 1])  -> [3, 1, 2]

    Ojo: list(set(lista)) no sirve, porque un set no guarda el orden.
    """
    #raise NotImplementedError
    resultado = []
    for x in lista:
        if x not in resultado:
            resultado.append(x)

    return resultado

def rotar(lista, k):
    """3. Reto. Mueve la lista k lugares a la derecha.

    Lo que sale por el final vuelve a entrar por el principio. k puede ser
    mayor que el tamaño de la lista. No modifiques la lista original.

    rotar([1, 2, 3, 4, 5], 2)  -> [4, 5, 1, 2, 3]
    rotar([1, 2, 3], 4)        -> [3, 1, 2]
    rotar([], 3)               -> []

    Pista: rotar 4 lugares una lista de 3 es lo mismo que rotarla 1. El
    operador % te da ese número.
    """
    #raise NotImplementedError
    if not lista:
                return lista
    rotation=k%len(lista)
    if rotation==0: return lista
    rotated_list = lista[-rotation:-1] 
    rotated_list.append(lista[-1])
    for i in range(len(lista)-rotation):
        rotated_list.append(lista[i])
    
    return rotated_list

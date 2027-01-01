"""Día 1: Texto

Un texto (str) se recorre letra por letra, igual que una lista, pero no se
puede modificar: cada operación crea un texto nuevo.

    nombre = "Lucía Pérez"
    nombre.lower()          # 'lucía pérez'
    nombre[0]               # 'L'
    nombre[::-1]            # 'zeréP aícuL'   (al revés)
    "a".isalnum()           # True: es letra o número
    "-".join(["a", "b"])    # 'a-b'

Revisa tu avance con:  python revisar.py 1
"""


def contar_vocales(texto):
    """1. Calentamiento. Cuenta las vocales de un texto.

    Cuentan las mayúsculas y también las que llevan acento o diéresis.

    contar_vocales("Hola")          -> 2
    contar_vocales("Programación")  -> 5
    """
    #raise NotImplementedError  # borra esta línea y escribe tu código
    counter = 0 
    lista_vocales = ["a","e","i","o","u","á","é","í","ó","ú","ä","ë","ï","ö","ü"]
    for i in texto:
        if i.lower() in lista_vocales:
            counter+=1
    return counter


def es_palindromo(texto):
    """2. Principal. Di si un texto se lee igual al derecho y al revés.

    Ignora mayúsculas, espacios y signos. Las pruebas no usan acentos.

    es_palindromo("Anita lava la tina")  -> True
    es_palindromo("Python")              -> False

    Pista: primero arma un texto limpio, solo con letras y números.
    """
    #raise NotImplementedError
    texto_limpio = "".join(ch for ch in texto.lower() if ch.isalnum())
    
    return texto_limpio == texto_limpio[::-1]


def comprimir(texto):
    """3. Reto. Resume las letras seguidas que se repiten.

    comprimir("aaabbc")  -> "a3b2c1"
    comprimir("aabaa")   -> "a2b1a2"
    comprimir("")        -> ""

    Pista: guarda la letra actual y cuántas llevas. Cuando la letra cambie,
    anota el resultado y vuelve a empezar la cuenta. No olvides el último grupo.
    """
    #raise NotImplementedError
    
    
    list_txt = []
    char = 0
    counter = 1
    if not texto:
        return "".join(list_txt)
    while char < (len(texto)-1):
            
        if(texto[char]==texto[char+1]):
                counter += 1
        else:    
            list_txt.append(f"{texto[char]}{counter}")
            counter=1 
        char+=1
       
    list_txt.append(f"{texto[char]}{counter}")
            
    return "".join(list_txt)
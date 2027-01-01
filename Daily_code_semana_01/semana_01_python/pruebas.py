"""Pruebas de la semana 1. Las usa revisar.py; no hace falta que las edites.

Cada ejercicio tiene una lista de casos (argumentos, resultado esperado) o una
función que recibe tu archivo y devuelve None si todo está bien.
"""

import tempfile
from pathlib import Path


def doble(n):
    return n * 2


def sumar_uno(n):
    return n + 1


def prueba_sumar_archivo(modulo):
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "numeros.txt"
        for contenido, esperado in [
            ("10\nhola\n\n2.5\n", 12.5),
            ("1\n2\n3", 6.0),
            ("-5\n5\nabc\n", 0.0),
            ("", 0.0),
        ]:
            ruta.write_text(contenido, encoding="utf-8")
            obtenido = modulo.sumar_archivo(ruta)
            if obtenido is None or abs(obtenido - esperado) > 1e-9:
                return (f"con un archivo que contiene {contenido!r}"
                        f"\n      esperaba {esperado!r}\n      obtuve   {obtenido!r}")
        obtenido = modulo.sumar_archivo(Path(carpeta) / "no_existe.txt")
        if obtenido != 0:
            return ("con un archivo que no existe"
                    f"\n      esperaba 0.0\n      obtuve   {obtenido!r}")


def prueba_agregar_gasto(modulo):
    gastos = []
    modulo.agregar_gasto(gastos, "Café", 45.0, "Comida")
    esperado = [{"concepto": "Café", "monto": 45.0, "categoria": "Comida"}]
    if gastos != esperado:
        return f"la lista debía quedar {esperado!r}\n      y quedó {gastos!r}"
    for monto in (0, -10):
        try:
            modulo.agregar_gasto(gastos, "Error", monto, "Otros")
        except ValueError:
            pass
        else:
            return f"con monto {monto} esperaba un ValueError"
        if len(gastos) != 1:
            return f"con monto {monto} no debía agregarse nada a la lista"


GASTOS = [
    {"concepto": "Café", "monto": 45, "categoria": "Comida"},
    {"concepto": "Metro", "monto": 20, "categoria": "Transporte"},
    {"concepto": "Tacos", "monto": 100, "categoria": "Comida"},
]


def prueba_guardar(modulo):
    import json
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "gastos.json"
        modulo.guardar(GASTOS, ruta)
        if not ruta.exists():
            return "no se creó el archivo"
        try:
            datos = json.loads(ruta.read_text(encoding="utf-8"))
        except ValueError:
            return "el archivo no contiene JSON válido en UTF-8"
        if datos != GASTOS:
            return f"el archivo debía contener {GASTOS!r}\n      y contiene {datos!r}"


def prueba_cargar(modulo):
    import json
    with tempfile.TemporaryDirectory() as carpeta:
        ruta = Path(carpeta) / "gastos.json"
        obtenido = modulo.cargar(ruta)
        if obtenido != []:
            return f"si el archivo no existe esperaba []\n      obtuve {obtenido!r}"
        ruta.write_text(json.dumps(GASTOS, ensure_ascii=False), encoding="utf-8")
        obtenido = modulo.cargar(ruta)
        if obtenido != GASTOS:
            return f"esperaba {GASTOS!r}\n      obtuve   {obtenido!r}"


PRUEBAS = {
    1: [
        ("contar_vocales", [
            (("Hola",), 2),
            (("Programación",), 5),
            (("AEIOU",), 5),
            (("PINGÜINO Ágil",), 6),
            (("xyz",), 0),
            (("",), 0),
        ]),
        ("es_palindromo", [
            (("Anita lava la tina",), True),
            (("Python",), False),
            (("¡Anita, lava la tina!",), True),
            (("12321",), True),
            (("ab",), False),
            (("a",), True),
        ]),
        ("comprimir", [
            (("aaabbc",), "a3b2c1"),
            (("aabaa",), "a2b1a2"),
            (("",), ""),
            (("z",), "z1"),
            (("aaaaaaaaaaaa",), "a12"),
        ]),
    ],
    2: [
        ("cuadrados_de_pares", [
            (([1, 2, 3, 4],), [4, 16]),
            (([-2, 0, 5],), [4, 0]),
            (([1, 3],), []),
            (([],), []),
        ]),
        ("sin_repetidos", [
            (([3, 1, 3, 2, 1],), [3, 1, 2]),
            ((["b", "a", "b"],), ["b", "a"]),
            (([5, 5, 5],), [5]),
            (([],), []),
        ]),
        ("rotar", [
            (([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3]),
            (([1, 2, 3], 4), [3, 1, 2]),
            (([1, 2, 3], 0), [1, 2, 3]),
            (([1, 2, 3], 3), [1, 2, 3]),
            (([], 3), []),
        ]),
    ],
    3: [
        ("contar_palabras", [
            (("Sol luna sol",), {"sol": 2, "luna": 1}),
            (("a A a",), {"a": 3}),
            (("  dos   espacios ",), {"dos": 1, "espacios": 1}),
            (("",), {}),
        ]),
        ("agrupar_por_inicial", [
            ((["pan", "sal", "pera"],), {"p": ["pan", "pera"], "s": ["sal"]}),
            ((["uno"],), {"u": ["uno"]}),
            (([],), {}),
        ]),
        ("dos_que_suman", [
            (([2, 7, 11, 15], 9), (0, 1)),
            (([3, 2, 4], 6), (1, 2)),
            (([3, 3], 6), (0, 1)),
            (([-1, 5, 8, 1], 0), (0, 3)),
            (([1, 2], 10), None),
            (([5], 10), None),
        ]),
    ],
    4: [
        ("en_comun", [
            (([3, 1, 2, 3], [3, 2, 9]), [2, 3]),
            (([10, 9, 1], [1, 9, 10]), [1, 9, 10]),
            (([1], [2]), []),
            (([], [1]), []),
        ]),
        ("estadisticas", [
            (([4, 8, 6],), (4, 8, 6.0)),
            (([-5, -1],), (-5, -1, -3.0)),
            (([7],), (7, 7, 7.0)),
            (([],), None),
        ]),
        ("tramo_sin_repetir", [
            (("abcabcbb",), 3),
            (("bbbb",), 1),
            (("pwwkew",), 3),
            (("dvdf",), 3),
            (("abcdef",), 6),
            (("",), 0),
        ]),
    ],
    5: [
        ("saludar", [
            (("Ana",), "¡Hola, Ana!"),
            (("Ana", "Buenos días"), "¡Buenos días, Ana!"),
        ]),
        ("ordenar_por_nota", [
            (([("Luis", 8), ("Eva", 10), ("Ana", 8)],),
             [("Eva", 10), ("Ana", 8), ("Luis", 8)]),
            (([("Zoe", 5), ("Beto", 9)],), [("Beto", 9), ("Zoe", 5)]),
            (([],), []),
        ]),
        ("aplicar_todas", [
            ((3, doble, sumar_uno), 7),
            ((3, sumar_uno, doble), 8),
            ((3,), 3),
            (("hola", str.upper, len), 4),
        ]),
    ],
    6: [
        ("a_numero", [
            (("12.5",), 12.5),
            ((" 7 ",), 7.0),
            (("-3",), -3.0),
            (("hola",), None),
            (("",), None),
        ]),
        ("dividir", [
            ((10, 4), 2.5),
            ((0, 5), 0.0),
            ((10, 0), ValueError),
        ]),
        ("sumar_archivo", prueba_sumar_archivo),
    ],
    7: [
        ("agregar_gasto", prueba_agregar_gasto),
        ("total_por_categoria", [
            ((GASTOS,), {"Comida": 145, "Transporte": 20}),
            (([],), {}),
        ]),
        ("guardar", prueba_guardar),
        ("cargar", prueba_cargar),
    ],
}

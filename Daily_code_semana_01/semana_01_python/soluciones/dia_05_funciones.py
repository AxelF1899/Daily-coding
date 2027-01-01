"""Soluciones del día 5."""


def saludar(nombre, saludo="Hola"):
    return f"¡{saludo}, {nombre}!"


def ordenar_por_nota(alumnos):
    # Primero por nota (en negativo, para ir de mayor a menor) y luego por nombre.
    return sorted(alumnos, key=lambda alumno: (-alumno[1], alumno[0]))


def aplicar_todas(valor, *funciones):
    for funcion in funciones:
        valor = funcion(valor)
    return valor

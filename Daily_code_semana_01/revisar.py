"""Revisa los ejercicios de un día.

    python revisar.py 1                revisa tu código del día 1
    python revisar.py 1 --soluciones   revisa la solución del día 1
"""

import copy
import importlib.util
import math
import sys
import traceback
from pathlib import Path

RAIZ = Path(__file__).resolve().parent


def importar(ruta):
    spec = importlib.util.spec_from_file_location(ruta.stem, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def mostrar(valor):
    return valor.__name__ if callable(valor) else repr(valor)


def iguales(obtenido, esperado):
    if isinstance(esperado, bool) or esperado is None:
        return obtenido is esperado
    if isinstance(esperado, float) and isinstance(obtenido, (int, float)):
        return math.isclose(obtenido, esperado, abs_tol=1e-9)
    return type(obtenido) is type(esperado) and obtenido == esperado


def revisar_caso(funcion, argumentos, esperado):
    """Devuelve None si el caso pasa, o un texto que explica la falla."""
    llamada = f"{funcion.__name__}({', '.join(mostrar(a) for a in argumentos)})"
    copia = copy.deepcopy(argumentos)
    espera_error = isinstance(esperado, type) and issubclass(esperado, Exception)

    try:
        obtenido = funcion(*copia)
    except NotImplementedError:
        raise
    except Exception as error:
        if espera_error and isinstance(error, esperado):
            return None
        return f"{llamada}\n      se detuvo con {type(error).__name__}: {error}"

    if espera_error:
        return (f"{llamada}\n      esperaba un {esperado.__name__}"
                f"\n      obtuve   {obtenido!r}")
    if not iguales(obtenido, esperado):
        return (f"{llamada}\n      esperaba {esperado!r}"
                f"\n      obtuve   {obtenido!r}")
    if copia != argumentos:
        return f"{llamada}\n      modificó los datos originales y no debía"
    return None


def revisar_ejercicio(modulo, nombre, prueba):
    """Devuelve ("BIEN" | "FALLA" | "PENDIENTE", detalle)."""
    funcion = getattr(modulo, nombre, None)
    if funcion is None:
        return "FALLA", f"no encontré la función {nombre}"
    try:
        if callable(prueba):
            detalle = prueba(modulo)
        else:
            detalle = None
            for argumentos, esperado in prueba:
                detalle = revisar_caso(funcion, argumentos, esperado)
                if detalle:
                    break
    except NotImplementedError:
        return "PENDIENTE", None
    except Exception as error:
        return "FALLA", f"se detuvo con {type(error).__name__}: {error}"
    return ("FALLA", detalle) if detalle else ("BIEN", None)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    argumentos = [a for a in sys.argv[1:] if a != "--soluciones"]
    if len(argumentos) != 1 or not argumentos[0].isdigit():
        print("Dime qué día revisar. Por ejemplo: python revisar.py 1")
        return 2

    dia = int(argumentos[0])
    carpeta = "soluciones/" if "--soluciones" in sys.argv else ""
    encontrados = sorted(RAIZ.glob(f"semana_*/{carpeta}dia_{dia:02d}_*.py"))
    if not encontrados:
        print(f"No encontré ejercicios para el día {dia}.")
        return 2

    archivo = encontrados[0]
    semana = archivo.parent.parent if carpeta else archivo.parent
    pruebas = importar(semana / "pruebas.py").PRUEBAS[dia]

    try:
        modulo = importar(archivo)
    except Exception:
        print(f"Python no pudo leer {archivo.name}. Revisa este error:\n")
        print(traceback.format_exc(limit=0))
        return 1

    print(f"\nDía {dia}: {archivo.name}\n")
    bien = 0
    for nombre, prueba in pruebas:
        estado, detalle = revisar_ejercicio(modulo, nombre, prueba)
        bien += estado == "BIEN"
        print(f"  [{estado}] {nombre}")
        if detalle:
            print(f"      {detalle}")

    print(f"\n{bien} de {len(pruebas)} ejercicios listos.")
    if bien == len(pruebas):
        print("¡Día completo! Anótalo en BITACORA.md.")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

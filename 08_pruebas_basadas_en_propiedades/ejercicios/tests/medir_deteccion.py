"""Cuenta cuántas ejecuciones, de 1000, descubren el defecto de la función descuento.

Se prueban dos versiones de la función: una tiene escrito el límite de 500 en el código y
la otra lo lee de un fichero.

Uso, desde la carpeta ejercicios:  python -m tests.medir_deteccion
"""

from concurrent.futures import ProcessPoolExecutor
from importlib import import_module

from hypothesis import given, seed, settings
from hypothesis.strategies import integers

EJECUCIONES = 1000

def descubre(modulo, semilla):
    descuento = import_module(f"codigo_a_probar.{modulo}").descuento

    @seed(semilla)
    @settings(database=None)
    @given(integers(1, 10000))
    def prueba(cantidad):
        assert descuento(cantidad) == (10 if cantidad >= 500 else 0)

    try:
        prueba()
    except AssertionError:
        return True
    return False

if __name__ == "__main__":
    # Una versión en cada tanda de procesos: Hypothesis busca constantes en el código que se ha
    # importado, y el 500 de la primera versión no debe influir en la segunda.
    for modulo in ["descuento", "descuento_fichero"]:
        with ProcessPoolExecutor() as procesos:
            veces = sum(procesos.map(descubre, [modulo] * EJECUCIONES, range(EJECUCIONES), chunksize=20))
        print(f"{modulo}: {veces} de {EJECUCIONES}")

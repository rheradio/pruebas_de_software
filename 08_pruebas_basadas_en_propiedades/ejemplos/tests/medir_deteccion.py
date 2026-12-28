"""Cuenta las ejecuciones de una prueba PBT que descubren el defecto del límite de 50 €.

La función de codigo_a_probar/envio.py utiliza > en lugar de >=, de modo que solo falla
cuando el importe es 50. Se comparan dos estrategias y varias cantidades de ejemplos, con
200 ejecuciones de cada una (semillas 0 a 199).

Uso, desde la carpeta ejemplos:  python -m tests.medir_deteccion
"""

from multiprocessing import Pool

from codigo_a_probar.envio import gastos_de_envio
from hypothesis import given, seed, settings
from hypothesis.strategies import booleans, integers

EJECUCIONES = 200


def descubre(minimo, ejemplos, semilla):
    @seed(semilla)
    @settings(max_examples=ejemplos, database=None, deadline=None)
    @given(integers(minimo, 1000), booleans())
    def prueba(importe, islas):
        assert (gastos_de_envio(importe, islas) == 0) == (importe >= 50)

    try:
        prueba()
    except AssertionError:
        return True
    return False


if __name__ == "__main__":
    print("minimo,ejemplos,porcentaje")
    with Pool(8) as procesos:
        for minimo in (1, 50):
            for ejemplos in (100, 250, 500, 1000):
                casos = [(minimo, ejemplos, semilla) for semilla in range(EJECUCIONES)]
                veces = sum(procesos.starmap(descubre, casos))
                print(f"{minimo},{ejemplos},{100 * veces / EJECUCIONES}")

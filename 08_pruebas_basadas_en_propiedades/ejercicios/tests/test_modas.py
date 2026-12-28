from codigo_a_probar.modas import modas

from hypothesis import given
from hypothesis.strategies import integers, lists, composite

@composite
def lista_con_enteros_repetidos(draw):
    return draw(lists(integers(min_value=0, max_value=5), min_size=10))

@given(lista_con_enteros_repetidos())
def test_insertar_modas(lista):
    # Si a una lista de enteros le insertamos sus modas, estas no cambian
    m = modas(lista)
    assert modas(lista + m) == m

@given(lista_con_enteros_repetidos(), integers(1, 100))
def test_multiplicacion(lista, n):
    # Si a los elementos de una lista los multiplicamos por un entero n > 0,
    # sus modas también quedan multiplicadas por n
    assert modas([elemento * n for elemento in lista]) == [m * n for m in modas(lista)]

@given(lista_con_enteros_repetidos())
def test_ordenacion(lista):
    # Si ordenamos una lista, su moda se mantiene.
    modas1 = modas(lista)
    modas2 = modas(sorted(lista))
    assert modas1 == modas2

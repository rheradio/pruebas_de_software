from codigo_a_probar.moda import moda

from hypothesis import given
from hypothesis.strategies import integers, lists, composite

@composite
def lista_con_enteros_repetidos(draw):
    return draw(lists(integers(min_value=0, max_value=5), min_size=10))

@given(lista_con_enteros_repetidos())
def test_insertar_moda(lista):
    # Si a una lista de enteros le insertamos su moda m,
    # la moda de la nueva lista sigue siendo m
    m = moda(lista)
    assert moda(lista + [m]) == m

@given(lista_con_enteros_repetidos(), integers(1, 100))
def test_multiplicacion(lista, n):
    # Si a los elementos de una lista con moda m los multiplicamos por un entero n > 0,
    # la moda de la nueva lista es m*n
    assert moda([elemento * n for elemento in lista]) == moda(lista) * n

@given(lista_con_enteros_repetidos())
def test_ordenacion(lista):
    # Si ordenamos una lista, su moda se mantiene
    print(f"lista: {lista}")
    print(f"moda de la lista: {moda(lista)}")
    print(f"lista ordenada: {sorted(lista)}")
    print(f"moda de la lista ordenada: {moda(sorted(lista))}")
    assert moda(lista) == moda(sorted(lista))

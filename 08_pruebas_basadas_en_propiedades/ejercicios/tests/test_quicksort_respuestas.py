from codigo_a_probar.quicksort_respuestas import quicksort
from collections import Counter
from hypothesis import given
from hypothesis.strategies import integers, lists, one_of, text
from pytest import mark
import string

listas = one_of(lists(integers(-100, 100), max_size=5), lists(text(string.printable), max_size=5))

@mark.parametrize(
    "entrada, salida",
    [
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 2], [1, 2, 3]),
        ([3.0, 2.0, 1.0], [1.0, 2.0, 3.0]),
        (["b", "c", "a"], ["a", "b", "c"]),
    ],
)
def test_casos(entrada, salida):
    assert quicksort(entrada) == salida

@given(listas)
def test_fuzz(lista):
    quicksort(lista)

@given(listas)
def test_diff(lista):
    assert quicksort(lista) == sorted(lista)

@given(listas)
def test_propiedades(entrada):
    salida = quicksort(entrada)
    assert Counter(salida) == Counter(entrada)
    for x, y in zip(salida, salida[1:]):
        assert x <= y

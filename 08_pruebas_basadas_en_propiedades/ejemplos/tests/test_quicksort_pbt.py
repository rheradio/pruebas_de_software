from codigo_a_probar.quicksort import quicksort

from hypothesis import given
from hypothesis.strategies import one_of, lists, integers, floats, text
import string
from collections import Counter

@given(
    one_of(
        lists(integers(min_value=-100, max_value=100), max_size=5),
        lists(
            floats(min_value=-100, max_value=100, allow_nan=False),
            max_size=5,
        ),
        lists(text(string.printable), max_size=5),
    )
)
def test_quicksort_pbt(entrada):
    salida = quicksort(entrada)
    # Las listas de entrada y salida deben tener los mismos elementos
    assert Counter(salida) == Counter(entrada)
    # Los elementos de la lista de salida deben estar ordenados
    for x, y in zip(salida, salida[1:]):
        assert x <= y

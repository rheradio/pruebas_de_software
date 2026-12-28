from codigo_a_probar.quicksort import quicksort

from hypothesis import given
from hypothesis.strategies import one_of, lists, integers, floats, text
import string

@given(
    one_of(
        lists(integers(min_value=-100, max_value=100), max_size=5),
        lists(
            floats(
                min_value=-100, max_value=100, allow_nan=False
            ),
            max_size=5,
        ),
        lists(text(string.printable), max_size=5),
    )
)
def test_quicksort_diferencial(lista):
    assert quicksort(lista) == sorted(lista)

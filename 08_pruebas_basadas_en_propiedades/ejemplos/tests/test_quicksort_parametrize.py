from codigo_a_probar.quicksort import quicksort
from pytest import mark

@mark.parametrize(
    "entrada, salida",
    [
        ([1, 2, 3], [1, 2, 3]),
        ([3, 1, 2], [1, 2, 3]),
        ([3.0, 2.0, 1.0], [1.0, 2.0, 3.0]),
        (["b", "c", "a"], ["a", "b", "c"]),
    ],
)
def test_quicksort_con_parametrize(entrada, salida):
    assert quicksort(entrada) == salida

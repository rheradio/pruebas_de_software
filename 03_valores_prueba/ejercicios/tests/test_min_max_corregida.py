from codigo_a_probar.min_max_corregida import min_max
from pytest import mark

@mark.parametrize(
    "valores, esperado",
    [
        ([], None), ([7], (7, 7)),
        ([1, 9], (1, 9)), ([9, 1], (1, 9)),
        ([5, 1, 9], (1, 9)), ([5, 9, 1], (1, 9)), ([1, 5, 9], (1, 9)),
        ([5, 6, 1, 9], (1, 9)), ([9, 5, 6, 1], (1, 9)),
        ([4, 4, 4], (4, 4)),
    ],
)
def test_min_max(valores, esperado):
    assert min_max(valores) == esperado

from codigo_a_probar.mcd_restas_corregida import mcd
from pytest import mark

@mark.timeout(1)
@mark.parametrize(
    "a, b, esperado",
    [(15, 20, 5), (20, 15, 5), (8, 8, 8), (1, 7, 1), (5, 0, 5), (0, 5, 5)],
)
def test_mcd(a, b, esperado):
    assert mcd(a, b) == esperado

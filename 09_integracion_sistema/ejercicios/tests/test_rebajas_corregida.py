from datetime import date
from codigo_a_probar.rebajas_corregida import precio_final
from pytest import mark

@mark.parametrize(
    "mes, dia, precio",
    [(1, 6, 100), (1, 7, 80), (1, 31, 80), (2, 1, 100)]
    + [(6, 30, 100), (7, 1, 80), (7, 31, 80), (8, 1, 100)],
)
def test_rebajas(mes, dia, precio):
    assert precio_final(100, date(2027, mes, dia)) == precio

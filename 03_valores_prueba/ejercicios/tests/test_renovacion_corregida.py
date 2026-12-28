from datetime import date

from codigo_a_probar.renovacion_corregida import renovar
from pytest import mark

@mark.parametrize(
    "fecha, esperada",
    [
        (date(2027, 1, 1), date(2028, 1, 1)),
        (date(2027, 12, 31), date(2028, 12, 31)),
        (date(2027, 2, 28), date(2028, 2, 28)),
        (date(2028, 2, 29), date(2029, 2, 28)),
        (date(2028, 3, 1), date(2029, 3, 1)),
    ],
)
def test_renovar(fecha, esperada):
    assert renovar(fecha) == esperada

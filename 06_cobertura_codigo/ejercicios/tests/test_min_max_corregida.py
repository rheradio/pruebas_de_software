"""Cero, una, dos y muchas vueltas del bucle. Con dos elementos tampoco se da ninguna vuelta."""
import pytest
from codigo_a_probar.min_max_corregida import min_max

@pytest.mark.parametrize("valores, esperado", [
    ([7], (7, 7)),
    ([5, 6, 1], (1, 6)),
    ([5, 6, 1, 2, 3], (1, 6)),
    (list(range(101)), (0, 100)),
    ([3, 8], (3, 8)),
], ids=["cero", "una", "dos", "cincuenta", "cero_longitud_par"])
def test_min_max(valores, esperado):
    assert min_max(valores) == esperado

import pytest
from codigo_a_probar.mcd import mcd

@pytest.mark.timeout(5)
@pytest.mark.parametrize("a, b, esperado", [(7, 0, 7), (6, 3, 3), (6, 4, 2)])
def test_mcd(a, b, esperado):
    assert mcd(a, b) == esperado

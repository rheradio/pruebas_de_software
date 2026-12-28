import pytest
from codigo_a_probar.insercion_corregida import ordena

@pytest.mark.parametrize("valores, esperado", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, 4, 3], [1, 3, 4]),
    ([3, 1], [1, 3]),
])
def test_ordena(valores, esperado):
    assert ordena(valores) == esperado

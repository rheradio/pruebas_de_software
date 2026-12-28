import pytest
from codigo_a_probar.min_max import min_max

@pytest.mark.parametrize("valores, esperado", [
    ([], None),
    ([5, 6, 1, 2, 3], (1, 6)),
])
def test_min_max(valores, esperado):
    assert min_max(valores) == esperado

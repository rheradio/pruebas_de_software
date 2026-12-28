import pytest
from codigo_a_probar.triangulos_simplificada import es_triangulo

@pytest.mark.parametrize("a, b, c, esperado", [
    (3, 4, 5, True),
    (4, 1, 2, False),
    (1, 4, 2, False),
    (1, 2, 4, False),
])
def test_es_triangulo(a, b, c, esperado):
    assert es_triangulo(a, b, c) == esperado

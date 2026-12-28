import pytest
from codigo_a_probar.descuento_simplificada import descuento

@pytest.mark.parametrize("cantidad, esperado", [(47, 0), (48, 5), (95, 5), (96, 10)])
def test_descuento(cantidad, esperado):
    assert descuento(cantidad) == esperado

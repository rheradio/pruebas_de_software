"""Las pruebas de los tres grafos de flujo. Solo una descubre el defecto."""
import pytest
from codigo_a_probar.envio import gastos_de_envio

@pytest.mark.parametrize("importe, islas, esperado", [
    (60, True, 0),
    (20, False, 5),
    (20, True, 9),
    (60, False, 0),
], ids=["a_y_b", "b", "c1", "c2"])
def test_gastos_de_envio(importe, islas, esperado):
    assert gastos_de_envio(importe, islas) == esperado

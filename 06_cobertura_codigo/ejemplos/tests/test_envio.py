import pytest
from codigo_a_probar.envio import gastos_de_envio

@pytest.mark.parametrize("importe, islas, esperado", [
    (20, False, 5),
    (60, False, 0),
])
def test_gastos_de_envio(importe, islas, esperado):
    assert gastos_de_envio(importe, islas) == esperado

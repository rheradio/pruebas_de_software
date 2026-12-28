import pytest
from codigo_a_probar.envio import gastos_de_envio

@pytest.mark.parametrize("importe, islas, esperado", [
    (20, False, 5),
    (20, True, 9),
    (60, True, 0),
])
def test_gastos_de_envio(importe, islas, esperado):
    assert gastos_de_envio(importe, islas) == esperado

import pytest
from codigo_a_probar.envio import gastos_de_envio

@pytest.mark.parametrize("importe, islas", [(20, False), (20, True), (60, True)])
def test_gastos_de_envio(importe, islas):
    assert gastos_de_envio(importe, islas) in (0, 5, 9)

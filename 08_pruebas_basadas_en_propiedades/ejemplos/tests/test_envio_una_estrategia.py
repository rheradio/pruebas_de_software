from codigo_a_probar.envio import gastos_de_envio
from hypothesis import given
from hypothesis.strategies import booleans, integers

@given(integers(1, 1000), booleans())
def test_gastos_de_envio(importe, islas):
    if importe >= 50:
        assert gastos_de_envio(importe, islas) == 0
    elif islas:
        assert gastos_de_envio(importe, islas) == 9
    else:
        assert gastos_de_envio(importe, islas) == 5

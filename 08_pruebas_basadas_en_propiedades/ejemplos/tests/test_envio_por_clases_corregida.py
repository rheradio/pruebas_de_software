from codigo_a_probar.envio_corregida import gastos_de_envio
from hypothesis import example, given
from hypothesis.strategies import booleans, integers

@given(integers(50, 1000), booleans())
def test_envio_gratis(importe, islas):
    assert gastos_de_envio(importe, islas) == 0

@example(49, True)
@given(integers(1, 49), booleans())
def test_envio_de_pago(importe, islas):
    assert gastos_de_envio(importe, islas) == (9 if islas else 5)

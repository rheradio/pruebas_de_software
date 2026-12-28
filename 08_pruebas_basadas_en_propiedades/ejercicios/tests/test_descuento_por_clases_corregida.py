from codigo_a_probar.descuento_corregida import descuento
from hypothesis import example, given
from hypothesis.strategies import integers

@given(integers(500, 10000))
def test_con_descuento(cantidad):
    assert descuento(cantidad) == 10

@example(499)
@given(integers(1, 499))
def test_sin_descuento(cantidad):
    assert descuento(cantidad) == 0

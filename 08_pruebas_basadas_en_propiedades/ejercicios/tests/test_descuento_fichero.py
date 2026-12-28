from codigo_a_probar.descuento_fichero import descuento
from hypothesis import given
from hypothesis.strategies import integers

@given(integers(1, 10000))
def test_descuento_fichero(cantidad):
    assert descuento(cantidad) == (10 if cantidad >= 500 else 0)

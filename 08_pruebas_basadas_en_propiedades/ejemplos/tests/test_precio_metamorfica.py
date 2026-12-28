from codigo_a_probar.descuento import descuento
from hypothesis import given
from hypothesis.strategies import integers

def precio(cantidad):
    return cantidad * 20 * (100 - descuento(cantidad)) // 100

@given(integers(1, 100))
def test_pedir_mas_no_cuesta_menos(cantidad):
    assert precio(cantidad + 1) >= precio(cantidad)

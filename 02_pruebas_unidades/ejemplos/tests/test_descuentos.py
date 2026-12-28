from codigo_a_probar.descuentos import aplicar_descuento
from pytest import raises

def test_descuento():
    assert aplicar_descuento(2000, 10) == 1800

def test_porcentaje_imposible():
    with raises(AssertionError):
        aplicar_descuento(2000, 150)

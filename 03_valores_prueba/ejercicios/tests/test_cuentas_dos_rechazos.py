from codigo_a_probar.cuentas import crear_cuenta
from pytest import raises

def test_rechazos():
    with raises(ValueError):
        crear_cuenta("Al", "1234")

from codigo_a_probar.cuentas_corregida import crear_cuenta
from pytest import mark, raises

@mark.parametrize("usuario", ["Al", "A" * 16])
def test_usuario_no_valido(usuario):
    with raises(ValueError, match="usuario"):
        crear_cuenta(usuario, "12345678")

def test_clave_no_valida():
    with raises(ValueError, match="clave"):
        crear_cuenta("Ana", "1234567")

@mark.parametrize("usuario", ["Ana", "A" * 15])
def test_cuenta_valida(usuario):
    assert crear_cuenta(usuario, "12345678") == {"usuario": usuario}

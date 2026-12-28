from codigo_a_probar.reglas_corregida import coincide
from pytest import mark, raises

DATOS = ["explorer.exe", "escritura", "remoto"]

@mark.parametrize("campo", range(3))
def test_cada_campo_sin_comodin(campo):
    regla = ["*", "*", "*"]
    regla[campo] = DATOS[campo]
    assert coincide(regla, DATOS)
    regla[campo] = "otro"
    assert not coincide(regla, DATOS)

def test_faltan_datos():
    with raises(ValueError):
        coincide(["explorer.exe", "*", "*"], DATOS[:2])

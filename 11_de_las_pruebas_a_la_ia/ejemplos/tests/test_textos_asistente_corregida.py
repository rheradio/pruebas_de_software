from codigo_a_probar.textos_corregida import cabe
from pytest import mark

@mark.parametrize("longitud, tipografia, icono, esperado", [
    (0, "recta", False, False), (1, "recta", False, True),
    (30, "recta", False, True), (31, "recta", False, False),
    (25, "redonda", False, True), (26, "redonda", False, False),
    (25, "recta", True, True), (26, "recta", True, False),
    (25, "redonda", True, True), (26, "redonda", True, False),
])
def test_cabe(longitud, tipografia, icono, esperado):
    assert cabe("A" * longitud, tipografia, icono) == esperado

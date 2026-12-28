from codigo_a_probar.formulario_corregida import texto_admitido
from pytest import mark

@mark.parametrize(
    "longitud, con_icono, admitido",
    [
        (0, True, False), (1, True, True), (25, True, True), (26, True, False),
        (0, False, False), (1, False, True), (30, False, True), (31, False, False),
    ],
)
def test_limites(longitud, con_icono, admitido):
    assert texto_admitido("A" * longitud, con_icono) == admitido

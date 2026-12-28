from codigo_a_probar.etiquetas import crear_etiquetas
from pytest import mark, raises

@mark.parametrize(
    "longitud, icono, cantidad",
    [
        (0, False, 48),
        (26, True, 48),
        (31, False, 48),
        (25, True, 50),
    ],
)
def test_no_valida(longitud, icono, cantidad):
    with raises(ValueError):
        crear_etiquetas("A" * longitud, "recta", "negro", icono, cantidad)

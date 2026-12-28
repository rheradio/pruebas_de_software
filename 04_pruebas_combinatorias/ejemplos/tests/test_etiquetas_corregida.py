from codigo_a_probar.etiquetas_corregida import crear_etiquetas
from tests.casos_acts import lee_casos, resume
from pytest import mark, raises

@mark.parametrize("caso", lee_casos("etiquetas_corregida_t3.csv"), ids=resume)
def test_etiquetas(caso):
    texto = "A" * caso["longitud"]
    etiquetas = crear_etiquetas(
        texto, caso["tipografia"], caso["color"], caso["icono"], caso["cantidad"]
    )
    assert len(etiquetas) == caso["cantidad"]
    for etiqueta in etiquetas:
        assert etiqueta["texto"] == texto
        assert etiqueta["color_texto"] != caso["color"]

@mark.parametrize(
    "longitud, tipografia, icono, cantidad",
    [
        (0, "recta", False, 48),
        (26, "recta", True, 48),
        (31, "recta", False, 48),
        (21, "redonda", True, 48),
        (26, "redonda", False, 48),
        (25, "recta", True, 50),
    ],
)
def test_no_valida(longitud, tipografia, icono, cantidad):
    with raises(ValueError):
        crear_etiquetas("A" * longitud, tipografia, "negro", icono, cantidad)

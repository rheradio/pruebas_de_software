from codigo_a_probar.etiquetas_corregida import crear_etiquetas
from tests.casos_acts import lee_casos, resume
from pytest import mark, raises

TEXTOS = {
    "t1": "A", "t20": "A" * 20, "t25": "A" * 25, "t30": "A" * 30,
    "enie": "Begoña", "tilde": "María",
}

@mark.parametrize("caso", lee_casos("etiquetas_t2.csv"), ids=resume)
def test_etiquetas(caso):
    texto = TEXTOS[caso["texto"]]
    etiquetas = crear_etiquetas(
        texto, caso["tipografia"], caso["color"], caso["icono"], caso["cantidad"]
    )
    assert len(etiquetas) == caso["cantidad"]
    for etiqueta in etiquetas:
        assert etiqueta["texto"] == texto
        assert etiqueta["color_texto"] != caso["color"]

@mark.parametrize("texto", ["", "A" * 31, "   ", "Ana\n", "Ana®"])
def test_no_valido(texto):
    with raises(ValueError):
        crear_etiquetas(texto, "recta", "negro", False, 48)

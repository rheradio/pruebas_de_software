from codigo_a_probar.etiquetas import crear_etiquetas
from hypothesis import given
from hypothesis.strategies import booleans, sampled_from, text
from pytest import mark, raises
from tests.casos_acts import lee_casos, resume

@mark.parametrize("caso", lee_casos("etiquetas_t3.csv"), ids=resume)
def test_casos_acts(caso):
    texto = "A" * caso["longitud"]
    etiquetas = crear_etiquetas(
        texto, caso["tipografia"], caso["color"], caso["icono"], caso["cantidad"]
    )
    assert len(etiquetas) == caso["cantidad"]
    assert etiquetas[0]["texto"] == texto

@given(text(min_size=1, max_size=20), sampled_from(["blanco", "negro"]), booleans())
def test_el_texto_contrasta_con_la_etiqueta(texto, color, icono):
    etiquetas = crear_etiquetas(texto, "redonda", color, icono, 48)
    assert etiquetas[0]["color_texto"] != color

@given(text(min_size=31), booleans())
def test_se_rechazan_los_textos_largos(texto, icono):
    with raises(ValueError):
        crear_etiquetas(texto, "recta", "blanco", icono, 48)

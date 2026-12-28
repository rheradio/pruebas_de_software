from codigo_a_probar.etiquetas_v2 import crear_etiquetas
from tests.casos_acts import lee_casos, resume
from pytest import mark

@mark.parametrize("caso", lee_casos("etiquetas_v2_t3.csv"), ids=resume)
def test_etiquetas(caso):
    texto = "A" * caso["longitud"]
    etiquetas = crear_etiquetas(
        texto, caso["tipografia"], caso["color"], caso["icono"], caso["cantidad"]
    )
    assert len(etiquetas) == caso["cantidad"]
    for etiqueta in etiquetas:
        assert etiqueta["texto"] == texto
        assert etiqueta["color_texto"] != caso["color"]

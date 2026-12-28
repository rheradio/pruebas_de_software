from codigo_a_probar.etiquetas import crear_etiquetas
from pytest import mark
from tests.casos_acts import lee_casos, resume

@mark.parametrize("caso", lee_casos("etiquetas_corregida_t3.csv"), ids=resume)
def test_etiquetas(caso):
    texto = "A" * caso["longitud"]
    etiquetas = crear_etiquetas(
        texto, caso["tipografia"], caso["color"], caso["icono"], caso["cantidad"]
    )
    assert len(etiquetas) == caso["cantidad"]
    assert etiquetas[0]["texto"] == texto

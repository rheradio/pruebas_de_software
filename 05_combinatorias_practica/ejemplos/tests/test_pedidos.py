from codigo_a_probar.pedidos import lee_texto
from tests.casos_acts import lee_casos, resume
from pytest import mark

@mark.parametrize("caso", lee_casos("taller_t2.csv"), ids=resume)
def test_lee_texto(caso):
    datos = "Begoña".encode("utf-8")
    assert lee_texto(datos, caso["sistema"], caso["pedidos"]) == "Begoña"

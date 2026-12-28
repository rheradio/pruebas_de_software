"""Las mismas pruebas, con las versiones corregidas."""
from codigo_a_probar.formulario_corregida import Formulario
from codigo_a_probar.pedidos_corregida import lee_texto
from pytest import mark
from secuencias import juego_de_secuencias
from tests.casos_acts import lee_casos, resume

EVENTOS = ["pon_icono", "elige_redonda", "pide_96", "aplica_cupon"]

@mark.parametrize("caso", lee_casos("taller_t2.csv"), ids=resume)
def test_lee_texto(caso):
    datos = "Begoña".encode("utf-8")
    assert lee_texto(datos, caso["sistema"], caso["pedidos"]) == "Begoña"

@mark.parametrize("secuencia", juego_de_secuencias(EVENTOS, 3), ids="-".join)
def test_da_igual_el_orden(secuencia):
    formulario = Formulario()
    for evento in secuencia:
        getattr(formulario, evento)()
    assert formulario.maximo == 20
    assert formulario.precio == 16

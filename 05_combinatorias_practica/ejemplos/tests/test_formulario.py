from codigo_a_probar.formulario import Formulario
from pytest import mark

@mark.parametrize(
    "secuencia",
    [
        ("pon_icono", "elige_redonda", "pide_96", "aplica_cupon"),
        ("aplica_cupon", "pide_96", "elige_redonda", "pon_icono"),
    ],
)
def test_da_igual_el_orden(secuencia):
    formulario = Formulario()
    for evento in secuencia:
        getattr(formulario, evento)()
    assert formulario.maximo == 20
    assert formulario.precio == 16

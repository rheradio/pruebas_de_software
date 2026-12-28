from codigo_a_probar.envio_socios_corregida import gastos_de_envio
from pytest import mark

@mark.parametrize(
    "importe, peninsula, socio, gastos",
    [(60, True, False, 0), (20, True, True, 0), (20, True, False, 5), (60, False, True, 9)],
    ids=["R1", "R2", "R3", "R4"],
)
def test_reglas(importe, peninsula, socio, gastos):
    assert gastos_de_envio(importe, peninsula, socio) == gastos

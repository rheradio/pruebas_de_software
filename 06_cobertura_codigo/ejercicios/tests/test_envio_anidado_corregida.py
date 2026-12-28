import pytest
from codigo_a_probar.envio_anidado_corregida import gastos_de_envio

@pytest.mark.parametrize("importe, peninsula, socio, esperado", [
    (60, True, True, 0),
    (20, True, False, 5),
    (20, False, False, 9),
    (60, True, False, 0),
])
def test_gastos_de_envio(importe, peninsula, socio, esperado):
    assert gastos_de_envio(importe, peninsula, socio) == esperado

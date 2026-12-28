"""Las cuatro filas de MC/DC, con importes cualesquiera."""
import pytest
from codigo_a_probar.envio_socios import gastos_de_envio

@pytest.mark.parametrize("importe, peninsula, socio, esperado", [
    (60, False, False, 9),
    (20, True, False, 5),
    (20, True, True, 0),
    (60, True, False, 0),
])
def test_gastos_de_envio(importe, peninsula, socio, esperado):
    assert gastos_de_envio(importe, peninsula, socio) == esperado

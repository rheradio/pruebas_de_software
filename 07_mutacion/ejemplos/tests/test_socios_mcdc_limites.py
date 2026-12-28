"""Las cuatro filas de MC/DC, con los importes en el límite."""
import pytest
from codigo_a_probar.envio_socios import gastos_de_envio

@pytest.mark.parametrize("importe, peninsula, socio, esperado", [
    (50, False, False, 9),
    (49.99, True, False, 5),
    (49.99, True, True, 0),
    (50, True, False, 0),
])
def test_gastos_de_envio(importe, peninsula, socio, esperado):
    assert gastos_de_envio(importe, peninsula, socio) == esperado

"""Las cuatro filas que exige MC/DC para la decisión A y (B o C)."""
import pytest
from codigo_a_probar.envio_socios_corregida import gastos_de_envio

@pytest.mark.parametrize("importe, peninsula, socio, esperado", [
    (60, False, False, 9),
    (20, True, False, 5),
    (20, True, True, 0),
    (60, True, False, 0),
], ids=["FTF", "TFF", "TFT", "TTF"])
def test_gastos_de_envio(importe, peninsula, socio, esperado):
    assert gastos_de_envio(importe, peninsula, socio) == esperado

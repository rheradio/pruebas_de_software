"""Las tres pruebas del Tema 6 que recorren todas las ramas."""
import pytest
from codigo_a_probar.envio_socios import gastos_de_envio

@pytest.mark.parametrize("importe, peninsula, socio, esperado", [
    (60, True, True, 0),
    (20, True, False, 5),
    (20, False, False, 9),
])
def test_gastos_de_envio(importe, peninsula, socio, esperado):
    assert gastos_de_envio(importe, peninsula, socio) == esperado

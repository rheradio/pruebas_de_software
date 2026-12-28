from unittest.mock import patch
from codigo_a_probar.envio import gastos_de_envio

def test_a():
    with patch("codigo_a_probar.envio.gastos_de_envio", return_value=6.5) as gastos:
        assert gastos(20, "28040") == 6.5

def test_b():
    with patch("codigo_a_probar.envio.consulta_tarifa", return_value=6.5):
        assert gastos_de_envio(60, "28040") == 0

def test_c():
    with patch("codigo_a_probar.envio.consulta_tarifa") as consulta:
        gastos_de_envio(20, "28040")
    consulta.assert_called_once_with("28040")

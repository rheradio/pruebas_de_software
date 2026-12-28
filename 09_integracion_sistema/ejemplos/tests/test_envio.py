from unittest.mock import patch
from codigo_a_probar.envio import gastos_de_envio
from requests import Timeout

CONSULTA = "codigo_a_probar.envio.consulta_tarifa"

def test_precio_del_transportista():
    with patch(CONSULTA, return_value=6.5):
        assert gastos_de_envio(20, "28040") == 6.5

def test_transportista_sin_respuesta():
    with patch(CONSULTA, side_effect=Timeout):
        assert gastos_de_envio(20, "28040") == 9

def test_envio_gratuito():
    with patch(CONSULTA) as consulta:
        assert gastos_de_envio(50, "28040") == 0
    consulta.assert_not_called()

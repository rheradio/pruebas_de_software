from unittest.mock import patch
from codigo_a_probar.envio import gastos_de_envio

def test_c():
    with patch("codigo_a_probar.envio.consulta_tarifa", return_value=6.5) as consulta:
        assert gastos_de_envio(20, "28040") == 6.5
    consulta.assert_called_once_with("28040")

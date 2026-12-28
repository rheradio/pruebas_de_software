from unittest.mock import Mock
from codigo_a_probar.compra_corregida import confirma

PEDIDO = {"correo": "begona@example.com", "tarjeta": "4000 0000 0000 0002", "importe": 24.5}

def test_pago_aceptado():
    cobra, envia_correo = Mock(return_value=True), Mock()
    assert confirma(PEDIDO, cobra, envia_correo) == "confirmado"
    cobra.assert_called_once_with("4000 0000 0000 0002", 24.5)
    envia_correo.assert_called_once()

def test_pago_rechazado():
    cobra, envia_correo = Mock(return_value=False), Mock()
    assert confirma(PEDIDO, cobra, envia_correo) == "rechazado"
    envia_correo.assert_not_called()

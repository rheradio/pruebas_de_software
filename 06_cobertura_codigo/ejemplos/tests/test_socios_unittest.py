import unittest
from codigo_a_probar.envio_socios import gastos_de_envio

class PruebasGastosDeEnvio(unittest.TestCase):
    def test_gastos_de_envio(self):
        self.assertEqual(gastos_de_envio(60, True, True), 0)
        self.assertEqual(gastos_de_envio(20, True, False), 5)
        self.assertEqual(gastos_de_envio(20, False, False), 9)

from codigo_a_probar.textos import nombre_propio
from unittest import TestCase

class TestNombres(TestCase):
    def test_nombre(self):
        self.assertEqual(nombre_propio("ana gil"), "Ana Gil")

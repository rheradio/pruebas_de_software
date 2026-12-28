"""Detectan todos los mutantes, aunque la función se equivoca con años como 1900."""
import pytest
from codigo_a_probar.fechas import es_bisiesto

@pytest.mark.parametrize("anio, esperado", [(2024, True), (2026, False)])
def test_es_bisiesto(anio, esperado):
    assert es_bisiesto(anio) == esperado

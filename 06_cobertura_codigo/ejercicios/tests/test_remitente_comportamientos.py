"""Una prueba para cada comportamiento, con los valores límite."""
import pytest
from codigo_a_probar.remitente import texto_etiqueta

@pytest.mark.parametrize("nombre, apellido, mayusculas, esperado", [
    ("Begoña", "Ruiz", False, "Begoña Ruiz"),
    ("Begoña", "", False, "Begoña"),
    ("Begoña", "Ruiz", True, "BEGOÑA RUIZ"),
    ("A" * 30, "", False, "A" * 30),
], ids=["con_apellido", "sin_apellido", "mayusculas", "30_caracteres"])
def test_texto_etiqueta(nombre, apellido, mayusculas, esperado):
    assert texto_etiqueta(nombre, apellido, mayusculas) == esperado

def test_31_caracteres():
    with pytest.raises(ValueError):
        texto_etiqueta("A" * 31, "", False)

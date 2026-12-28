import pytest
from codigo_a_probar.remitente import texto_etiqueta

@pytest.mark.parametrize("nombre, apellido, mayusculas, esperado", [
    ("Begoña", "Ruiz", False, "Begoña Ruiz"),
    ("Inés", "Gil", False, "Inés Gil"),
])
def test_texto_etiqueta(nombre, apellido, mayusculas, esperado):
    assert texto_etiqueta(nombre, apellido, mayusculas) == esperado

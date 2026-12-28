"""Una sola prueba más basta para llegar al 100 %, aunque comprueba muy poco."""
import pytest
from codigo_a_probar.remitente import texto_etiqueta

def test_sin_mayusculas():
    assert texto_etiqueta("Begoña", "Ruiz", False) == "Begoña Ruiz"
    assert texto_etiqueta("Inés", "Gil", False) == "Inés Gil"

def test_todo_lo_que_faltaba():
    with pytest.raises(ValueError):
        texto_etiqueta("A" * 31, "", True)

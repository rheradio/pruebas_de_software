from codigo_a_probar.textos import nombre_propio
from pytest import raises

def test_nombre_en_minusculas():
    assert nombre_propio("ana gil") == "Ana Gil"

def test_texto_vacio():
    with raises(ValueError, match="vacío"):
        nombre_propio("")

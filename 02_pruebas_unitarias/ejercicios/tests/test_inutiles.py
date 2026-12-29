from codigo_a_probar.textos import nombre_propio
from pytest import raises

def test_a():
    nombre_propio("ana gil") == "Ana Gil"

def test_b():
    assert nombre_propio("ana gil"), "Ana Gil"

def test_c():
    with raises(Exception):
        assert nombre_propio("") == "Ana Gil"

def prueba_d():
    assert nombre_propio("ana gil") == "Ana Gil"

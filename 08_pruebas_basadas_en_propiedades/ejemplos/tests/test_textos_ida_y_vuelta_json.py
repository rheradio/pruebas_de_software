from hypothesis import given
from hypothesis.strategies import lists, text
import json
import string

def guarda(textos):
    return json.dumps(textos)

def recupera(guardado):
    return json.loads(guardado)

@given(lists(text(string.printable), min_size=1))
def test_ida_y_vuelta(textos):
    assert recupera(guarda(textos)) == textos

@given(lists(text()))
def test_ida_y_vuelta_con_cualquier_caracter(textos):
    assert recupera(guarda(textos)) == textos

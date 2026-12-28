from hypothesis import given
from hypothesis.strategies import lists, text
import string

def guarda(textos):
    return ";".join(textos)

def recupera(guardado):
    return guardado.split(";")

@given(lists(text(string.printable), min_size=1))
def test_ida_y_vuelta(textos):
    assert recupera(guarda(textos)) == textos

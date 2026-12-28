from codigo_a_probar.suma_corregida import suma_digitos
from hypothesis import given
from hypothesis.strategies import integers, lists
from pytest import mark, raises

numeros = lists(integers(0, 9), min_size=1, max_size=6)

def a_entero(digitos):
    return int("".join(str(digito) for digito in digitos))

@given(numeros, numeros)
def test_suma_digitos(lista1, lista2):
    suma = suma_digitos(lista1, lista2)
    assert a_entero(suma) == a_entero(lista1) + a_entero(lista2)
    # Solo se añade un dígito por la izquierda cuando queda una llevada
    longitud = max(len(lista1), len(lista2))
    assert len(suma) == longitud or suma[0] == 1

@mark.parametrize("lista1, lista2", [([-1], [0]), ([10], [0]), ([0], [-1]), ([0], [10])])
def test_digitos_no_validos(lista1, lista2):
    with raises(ValueError):
        suma_digitos(lista1, lista2)

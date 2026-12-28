from codigo_a_probar.suma_corregida import suma_digitos
from hypothesis import given
from hypothesis.strategies import integers, lists

numeros = lists(integers(0, 9), min_size=1, max_size=6)

def a_entero(digitos):
    return int("".join(str(digito) for digito in digitos))

@given(numeros, numeros)
def test_suma_digitos(lista1, lista2):
    suma = suma_digitos(lista1, lista2)
    assert a_entero(suma) == a_entero(lista1) + a_entero(lista2)

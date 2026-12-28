from codigo_a_probar.es_palindromo import es_palindromo

from hypothesis import given
from hypothesis.strategies import text, integers, composite
import string

@composite
def palindromos(generar):
    subcadena = generar(text(string.printable))
    subcadena_al_reves = subcadena[::-1]
    numero = generar(integers())
    if numero % 2 == 0:
        cadena = subcadena + subcadena_al_reves
    else:
        cadena = (
            subcadena
            + generar(text(string.printable, min_size=1, max_size=1))
            + subcadena_al_reves
        )
    return cadena

@given(palindromos())
def test_es_palindromo(cadena):
    print(cadena)
    assert es_palindromo(cadena)

@composite
def no_palindromos(generar):
    subcadena1 = generar(text(string.printable, min_size=1))
    subcadena2 = generar(
        text(string.printable, min_size=1, max_size=1).filter(
            lambda x: x not in set(subcadena1)
        )
    )
    return subcadena1 + subcadena2

@given(no_palindromos())
def test_no_es_palindromo(cadena):
    assert not es_palindromo(cadena)

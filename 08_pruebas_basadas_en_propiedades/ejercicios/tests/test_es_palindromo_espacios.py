from codigo_a_probar.es_palindromo import es_palindromo

from hypothesis import given
from hypothesis.strategies import text, integers, lists, composite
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

@composite
def palindromos_con_espacios_aleatorios(generar):
    cadena = generar(palindromos())
    lista_espacios = generar(
        lists(integers(min_value=0, max_value=len(cadena)), min_size=1, unique=True)
    )
    for posicion in lista_espacios:
        cadena = cadena[:posicion] + " " + cadena[posicion:]
    return cadena

@given(palindromos_con_espacios_aleatorios())
def test_es_palindromo_con_espacios_aleatorios(cadena):
    assert es_palindromo(cadena)

from codigo_a_probar.comprimir_descomprimir_corregida import comprimir, descomprimir

from hypothesis import given
from hypothesis.strategies import text
import string

@given(text(alphabet=string.ascii_letters))
def test_comprimir_descomprimir(cadena_entrada):
    comprimida = comprimir(cadena_entrada)
    descomprimida = descomprimir(comprimida)
    assert cadena_entrada == descomprimida
    print(f"cadena a comprimir: '{cadena_entrada}'")
    print(f"cadena comprimida: '{comprimida}'")

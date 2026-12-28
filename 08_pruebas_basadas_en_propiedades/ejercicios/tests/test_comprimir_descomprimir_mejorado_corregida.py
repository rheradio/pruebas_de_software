from codigo_a_probar.comprimir_descomprimir_corregida import comprimir, descomprimir

from hypothesis import given
from hypothesis.strategies import from_regex

@given(from_regex(r"([a-zA-Z]*([a-zA-Z])\2+)*", fullmatch=True))
def test_codificar_decodificar(cadena_entrada):
    comprimida = comprimir(cadena_entrada)
    descomprimida = descomprimir(comprimida)
    assert cadena_entrada == descomprimida
    print(f"cadena a comprimir: '{cadena_entrada}'")
    print(f"cadena comprimida: '{comprimida}'")

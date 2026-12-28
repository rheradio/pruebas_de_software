import pytest
from codigo_a_probar.suma import suma_digitos

@pytest.mark.parametrize("lista1, lista2, esperado", [
    ([2, 5], [1, 7], [4, 2]),
    ([1, 2], [3], [1, 5]),
    ([9], [9], [1, 8]),
    ([0], [1, 2], [1, 2]),
])
def test_suma(lista1, lista2, esperado):
    assert suma_digitos(lista1, lista2) == esperado

@pytest.mark.parametrize("lista1, lista2", [([-1], [2]), ([10], [2]), ([1], [-1]), ([1], [10])])
def test_digito_no_valido(lista1, lista2):
    with pytest.raises(ValueError):
        suma_digitos(lista1, lista2)

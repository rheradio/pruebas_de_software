import pytest
from codigo_a_probar.suma import suma_digitos

def test_suma():
    assert suma_digitos([1], [2]) == [3]

def test_digito_no_valido():
    with pytest.raises(ValueError):
        suma_digitos([-1], [2])

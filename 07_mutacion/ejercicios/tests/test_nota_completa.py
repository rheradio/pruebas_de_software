import pytest
from codigo_a_probar.nota import nota_final

@pytest.mark.parametrize("teoria, practica, con_retraso, esperado", [
    (0, 1, True, 0),
    (8, 6, False, 7.4),
    (1, 0, False, 0.7),
])
def test_nota_final(teoria, practica, con_retraso, esperado):
    assert nota_final(teoria, practica, con_retraso) == esperado

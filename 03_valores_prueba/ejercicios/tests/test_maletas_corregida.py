from codigo_a_probar.maletas_corregida import precio_maleta
from pytest import mark, raises

@mark.parametrize(
    "peso, precio",
    [(0.1, 0), (10, 0), (10.1, 25), (23, 25), (23.1, 60), (32, 60)],
)
def test_precio(peso, precio):
    assert precio_maleta(peso) == precio

def test_demasiado_pesada():
    with raises(ValueError, match="32 kg"):
        precio_maleta(32.1)

def test_la_bascula_muestra_lo_mismo():
    assert precio_maleta(22.96) == precio_maleta(23.04)

from codigo_a_probar.reparto_corregida import repartir

def test_reparto_exacto():
    assert repartir(900, 3) == [300, 300, 300]

def test_sobra_un_centimo():
    assert repartir(1000, 3) == [334, 333, 333]

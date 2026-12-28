from codigo_a_probar.chistes_corregida import chiste

def test_categoria_valida():
    assert len(chiste("science")) > 0

def test_categoria_no_valida():
    assert chiste("nada") == "No hay chistes de esa categoría"

from codigo_a_probar.precios import precio

def test_48_etiquetas():
    assert precio(48) == 10

def test_96_etiquetas():
    assert precio(96) == 18

def test_envio_urgente():
    assert precio(48, urgente=True) == 14

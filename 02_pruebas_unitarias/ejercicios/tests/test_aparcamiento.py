from codigo_a_probar.aparcamiento import tarifa

def test_media_hora_gratis():
    assert tarifa(30) == 0

def test_primera_hora():
    assert tarifa(45) == 2

def test_hora_empezada():
    assert tarifa(90) == 4

def test_maximo():
    assert tarifa(600) == 15

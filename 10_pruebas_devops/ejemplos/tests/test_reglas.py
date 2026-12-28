from codigo_a_probar.reglas import coincide

DATOS = ["explorer.exe", "escritura"]

def test_coincide():
    assert coincide(["explorer.exe", "*", "*"], DATOS)

def test_no_coincide():
    assert not coincide(["explorer.exe", "lectura", "*"], DATOS)

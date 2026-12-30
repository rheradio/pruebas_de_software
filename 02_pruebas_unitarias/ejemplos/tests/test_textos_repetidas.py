from codigo_a_probar.textos import nombre_propio

def test_mayusculas():
    assert nombre_propio("BEGOÑA FERNÁNDEZ") == "Begoña Fernández"

def test_espacios():
    assert nombre_propio("  ana   gil ") == "Ana Gil"

def test_empieza_por_enlace():
    assert nombre_propio("de la torre") == "De la Torre"

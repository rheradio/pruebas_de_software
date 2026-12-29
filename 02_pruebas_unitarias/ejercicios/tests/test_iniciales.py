from codigo_a_probar.iniciales import iniciales

def test_nombre():
    assert iniciales("Ana") == "A"

def test_nombre_y_apellido():
    assert iniciales("Ana Gil") == "AG"

def test_dos_espacios():
    assert iniciales("Ana  Gil") == "AG"

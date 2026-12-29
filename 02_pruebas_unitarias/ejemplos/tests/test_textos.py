from codigo_a_probar.textos import nombre_propio

def test_nombre_y_apellido():
    assert nombre_propio("begoña fernández") == "Begoña Fernández"

def test_apellido_con_particulas():
    assert nombre_propio("maría de la o ruiz") == "María de la O Ruiz"

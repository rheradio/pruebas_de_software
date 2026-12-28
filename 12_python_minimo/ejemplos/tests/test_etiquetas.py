from codigo_a_probar.etiquetas import no_caben

def test_no_caben():
    assert no_caben(["Begoña", "Luis", "Colegio Miguel de Cervantes"], 25) == 1

from codigo_a_probar.propulsion import escribe_impulsos

def test_escribe_impulsos(tmp_path):
    ruta = tmp_path / "impulsos.txt"
    escribe_impulsos(ruta, [(10, 2), (5, 1)])
    assert ruta.read_text() == "20\n5\n"

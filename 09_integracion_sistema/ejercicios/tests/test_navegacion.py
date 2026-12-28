from codigo_a_probar.navegacion import cambio_de_velocidad

def test_cambio_de_velocidad(tmp_path):
    ruta = tmp_path / "impulsos.txt"
    ruta.write_text("20\n5\n")
    assert cambio_de_velocidad(ruta, 500) == 0.05

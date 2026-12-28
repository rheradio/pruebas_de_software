from codigo_a_probar.navegacion import cambio_de_velocidad
from codigo_a_probar.propulsion_corregida import escribe_impulsos
from pytest import approx

def test_del_encendido_a_la_velocidad(tmp_path):
    ruta = tmp_path / "impulsos.txt"
    escribe_impulsos(ruta, [(10, 2), (5, 1)])
    # Un impulso de 25 libras durante un segundo equivale a 111.2 newtons
    assert cambio_de_velocidad(ruta, 500) == approx(111.2 / 500)

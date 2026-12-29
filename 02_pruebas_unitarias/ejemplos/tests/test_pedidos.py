from codigo_a_probar.pedidos import leer_pedidos, total_etiquetas
from pytest import fixture

@fixture
def fichero(tmp_path):
    ruta = tmp_path / "pedidos.csv"
    ruta.write_text("Begoña;48\nMaría de la O;96\n", encoding="utf-8")
    return ruta

def test_leer_pedidos(fichero):
    assert leer_pedidos(fichero) == [("Begoña", 48), ("María de la O", 96)]

def test_total_etiquetas(fichero):
    assert total_etiquetas(fichero) == 144

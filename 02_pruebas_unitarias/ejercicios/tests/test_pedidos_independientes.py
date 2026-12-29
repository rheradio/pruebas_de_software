from codigo_a_probar.pedidos import guardar_pedido, leer_pedidos
from pytest import fixture

@fixture
def ruta(tmp_path):
    return tmp_path / "pedidos.csv"

def test_guardar_pedido(ruta):
    guardar_pedido(ruta, "Ana", 48)
    assert leer_pedidos(ruta) == [("Ana", 48)]

def test_leer_pedidos(ruta):
    ruta.write_text("Ana;48\nLuis;96\n", encoding="utf-8")
    assert leer_pedidos(ruta) == [("Ana", 48), ("Luis", 96)]

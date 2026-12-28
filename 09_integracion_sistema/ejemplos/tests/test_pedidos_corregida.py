import sqlite3
from codigo_a_probar.pedidos_corregida import busca, crea_tabla, guarda
from pytest import fixture

@fixture
def bd():
    conexion = sqlite3.connect(":memory:")
    crea_tabla(conexion)
    yield conexion
    conexion.close()

def test_guarda_y_busca(bd):
    guarda(bd, "Begoña", "08001", 45.5)
    assert busca(bd, "Begoña") == [("08001", 45.5)]

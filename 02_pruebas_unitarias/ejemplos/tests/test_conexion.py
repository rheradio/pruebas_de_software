from pytest import fixture
from sqlite3 import connect

@fixture
def conexion(tmp_path):
    base = connect(tmp_path / "pedidos.db")    # antes de la prueba
    yield base                                 # se ejecuta la prueba
    base.close()                               # después de la prueba

def test_base_vacia(conexion):
    tablas = conexion.execute("SELECT name FROM sqlite_master").fetchall()
    assert tablas == []

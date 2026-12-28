import sqlite3
from codigo_a_probar.pedidos_vulnerable import busca, crea_tabla, guarda
from pytest import mark

@mark.parametrize("cliente", ["O'Donnell", "' OR '1'='1"])
def test_un_cliente_no_ve_pedidos_ajenos(cliente):
    bd = sqlite3.connect(":memory:")
    crea_tabla(bd)
    guarda(bd, "Begoña", "08001", 45.5)
    assert busca(bd, cliente) == []

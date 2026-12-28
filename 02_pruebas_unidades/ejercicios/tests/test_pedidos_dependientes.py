from codigo_a_probar.pedidos import guardar_pedido, leer_pedidos

def test_guardar_pedido():
    guardar_pedido("pedidos.csv", "Ana", 48)
    assert leer_pedidos("pedidos.csv") == [("Ana", 48)]

def test_leer_pedidos():
    assert leer_pedidos("pedidos.csv") == [("Ana", 48)]

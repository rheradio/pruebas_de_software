def anade(precio, pedido=[]):
    pedido.append(precio)
    return pedido

def anade_corregida(precio, pedido=None):
    if pedido is None:
        pedido = []
    pedido.append(precio)
    return pedido

def test_las_llamadas_comparten_la_lista():
    assert anade(10) == [10]
    assert anade(18) == [10, 18]

def test_cada_llamada_crea_su_lista():
    assert anade_corregida(10) == [10]
    assert anade_corregida(18) == [18]

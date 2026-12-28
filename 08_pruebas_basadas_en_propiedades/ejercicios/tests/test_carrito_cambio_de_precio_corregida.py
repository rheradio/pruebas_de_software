from codigo_a_probar.carrito_compra_corregida import Carrito, Producto

def test_cambio_de_precio():
    carrito, manzana = Carrito(), Producto("manzana", 1)
    carrito.anadir_producto(manzana, 2)
    manzana.precio = 2
    carrito.eliminar_producto(manzana)
    assert carrito.productos == {}
    assert carrito.valor_total == 0

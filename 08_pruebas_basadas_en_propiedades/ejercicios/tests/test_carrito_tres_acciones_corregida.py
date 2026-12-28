from codigo_a_probar.carrito_compra_corregida import Carrito, Producto
from hypothesis import given
from hypothesis.strategies import integers, lists, sampled_from, tuples

acciones = sampled_from(["añadir", "eliminar", "cambiar precio"])
sucesiones = lists(tuples(acciones, integers(0, 2), integers(1, 10)))

@given(sucesiones)
def test_carrito(pasos):
    productos = [Producto("manzana", 1), Producto("naranja", 2), Producto("piña", 5)]
    carrito, modelo = Carrito(), {}
    for accion, i, cantidad in pasos:
        if accion == "añadir":
            carrito.anadir_producto(productos[i], cantidad)
            modelo[i] = modelo.get(i, 0) + cantidad
        elif accion == "cambiar precio":
            productos[i].precio = cantidad
        elif i in modelo:
            carrito.eliminar_producto(productos[i])
            del modelo[i]
    assert carrito.productos == {productos[i].nombre: n for i, n in modelo.items()}
    assert carrito.valor_total == sum(productos[i].precio * n for i, n in modelo.items())

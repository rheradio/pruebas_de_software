class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.valor_total = 0
        self.productos = {}

    def anadir_producto(self, producto, cantidad):
        assert producto is not None
        assert cantidad > 0
        if producto.nombre in self.productos:
            cantidad_en_carrito = self.productos[producto.nombre]
        else:
            cantidad_en_carrito = 0
        self.productos[producto.nombre] = cantidad_en_carrito + cantidad
        self.valor_total -= cantidad_en_carrito * producto.precio
        self.valor_total += self.productos[producto.nombre] * producto.precio

    def eliminar_producto(self, producto):
        assert producto is not None
        assert producto.nombre in self.productos
        cantidad_en_carrito = self.productos[producto.nombre]
        self.valor_total -= cantidad_en_carrito * producto.precio
        del self.productos[producto.nombre]

    def imprimir(self):
        print("= Carrito de compra =======================================")
        print("Articulos en el carrito:")
        for nombre, cantidad in self.productos.items():
            print(f"\t{nombre}: {cantidad}")
        print(f"Valor total: {self.valor_total}")

if __name__ == "__main__":
    carrito = Carrito()
    manzana = Producto("manzana", 1)
    naranja = Producto("naranja", 2)
    carrito.anadir_producto(manzana, 3)
    carrito.anadir_producto(naranja, 2)
    carrito.anadir_producto(manzana, 1)
    carrito.imprimir()
    carrito.eliminar_producto(manzana)
    carrito.imprimir()

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.lineas = {}        # nombre: (producto, unidades)

    @property
    def productos(self):
        return {nombre: unidades for nombre, (producto, unidades) in self.lineas.items()}

    @property
    def valor_total(self):
        return sum(producto.precio * unidades for producto, unidades in self.lineas.values())

    def anadir_producto(self, producto, cantidad):
        assert producto is not None
        assert cantidad > 0
        unidades = self.productos.get(producto.nombre, 0)
        self.lineas[producto.nombre] = (producto, unidades + cantidad)

    def eliminar_producto(self, producto):
        assert producto is not None
        assert producto.nombre in self.lineas
        del self.lineas[producto.nombre]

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

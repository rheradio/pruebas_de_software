class Pedido:
    def __init__(self, cliente, envio=5):
        self.cliente = cliente
        self.envio = envio
        self.precios = []

    def anade(self, precio):
        self.precios.append(precio)

    @property
    def total(self):
        return sum(self.precios) + self.envio

def test_pedido():
    pedido = Pedido("Begoña")                    # sin new
    pedido.anade(10)
    pedido.anade(18)
    assert pedido.total == 33                    # sin paréntesis
    assert Pedido("Luis") != Pedido("Luis")      # son dos objetos distintos

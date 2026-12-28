class Formulario:
    def __init__(self):
        self.maximo = 30
        self.precio = 10

    def elige_redonda(self):
        self.maximo = 25

    def pon_icono(self):
        self.maximo = self.maximo - 5

    def pide_96(self):
        self.precio = 18

    def aplica_cupon(self):
        self.precio = self.precio - 2

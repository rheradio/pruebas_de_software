class Formulario:
    """Guarda lo que elige el cliente y hace los cálculos al final."""

    def __init__(self):
        self.redonda = False
        self.icono = False
        self.cantidad = 48
        self.cupon = False

    def elige_redonda(self):
        self.redonda = True

    def pon_icono(self):
        self.icono = True

    def pide_96(self):
        self.cantidad = 96

    def aplica_cupon(self):
        self.cupon = True

    @property
    def maximo(self):
        caben = 25 if self.redonda else 30
        return caben - 5 if self.icono else caben

    @property
    def precio(self):
        precio = 18 if self.cantidad == 96 else 10
        return precio - 2 if self.cupon else precio

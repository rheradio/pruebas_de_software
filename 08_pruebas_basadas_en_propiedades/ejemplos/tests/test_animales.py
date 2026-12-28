from hypothesis import given, settings
from hypothesis.strategies import composite, integers, sampled_from, text
import string

class Animal:
    def __init__(self, nombre, tipo, edad):
        self.nombre = nombre
        self.tipo = tipo
        self.edad = edad

    def imprimir(self):
        print(f"Nombre: {self.nombre}, Tipo: {self.tipo}, Edad: {self.edad}")

@composite
def genera_animales(generar):
    nombre = generar(text(alphabet=string.ascii_letters, min_size=2, max_size=10))
    tipo = generar(sampled_from(["ave", "mamifero", "reptil", "anfibio", "pez"]))
    edad = generar(integers(0, 100))
    return Animal(nombre, tipo, edad)

@settings(max_examples=5)
@given(genera_animales())
def test_animales(animal):
    animal.imprimir()

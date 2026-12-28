from codigo_a_probar.triangulos_corregida import clasificar_triangulo
from pytest import mark

@mark.parametrize(
    "a, b, c, esperado",
    [
        (2, 2, 2, "equilátero"),
        (3, 3, 4, "isósceles"), (3, 4, 3, "isósceles"), (4, 3, 3, "isósceles"),
        (2, 3, 4, "escaleno"),
        (2, 3, 5, "no es un triángulo"), (2, 5, 3, "no es un triángulo"),
        (5, 2, 3, "no es un triángulo"), (2, 3, 9, "no es un triángulo"),
        (0, 2, 2, "no es un triángulo"), (-1, 2, 2, "no es un triángulo"),
    ],
)
def test_clasificar_triangulo(a, b, c, esperado):
    assert clasificar_triangulo(a, b, c) == esperado

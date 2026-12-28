from codigo_a_probar.calificaciones_corregida import calificacion
from pytest import mark, raises

@mark.parametrize(
    "nota, esperada",
    [
        (0, "suspenso"), (4.9, "suspenso"), (5, "aprobado"), (6.9, "aprobado"),
        (7, "notable"), (8.9, "notable"), (9, "sobresaliente"), (10, "sobresaliente"),
    ],
)
def test_calificacion(nota, esperada):
    assert calificacion(nota) == esperada

@mark.parametrize("nota", [-0.1, 10.1])
def test_nota_imposible(nota):
    with raises(ValueError):
        calificacion(nota)

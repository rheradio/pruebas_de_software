from datetime import date
from codigo_a_probar.entrega_corregida import fecha_de_entrega
from pytest import mark

@mark.parametrize(
    "pedido, dias, entrega",
    [
        (date(2027, 1, 4), 2, date(2027, 1, 6)),    # del lunes al miércoles
        (date(2027, 1, 7), 1, date(2027, 1, 8)),    # del jueves al viernes
        (date(2027, 1, 9), 1, date(2027, 1, 11)),   # del sábado al lunes
    ],
)
def test_entrega(pedido, dias, entrega):
    assert fecha_de_entrega(pedido, dias) == entrega

def test_pedido_del_viernes():
    assert fecha_de_entrega(date(2027, 1, 8), 1) == date(2027, 1, 11)

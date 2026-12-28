from datetime import date
from codigo_a_probar.entrega import fecha_de_entrega

def test_pedido_del_viernes():
    assert fecha_de_entrega(date(2027, 1, 8), 1) == date(2027, 1, 11)

from codigo_a_probar.reservas_corregida import reservar
from pytest import mark, raises

def test_reserva_posible():
    assert reservar(3, 3) == 0

def test_faltan_asientos():
    with raises(ValueError, match="Solo quedan 3"):
        reservar(3, 4)

@mark.parametrize("asientos", [0, -2])
def test_numero_imposible(asientos):
    with raises(ValueError, match="al menos un asiento"):
        reservar(3, asientos)

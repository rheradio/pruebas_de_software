from codigo_a_probar.cupones import cupon_valido, cupon_valido_en
from datetime import date

def test_depende_del_reloj():
    assert cupon_valido()

def test_ultimo_dia():
    assert cupon_valido_en(date(2030, 12, 31))

def test_dia_siguiente():
    assert not cupon_valido_en(date(2031, 1, 1))

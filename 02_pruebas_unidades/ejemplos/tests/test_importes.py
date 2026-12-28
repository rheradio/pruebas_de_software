from codigo_a_probar.importes import importe
from pytest import approx

def test_importe_exacto():
    assert importe(3, 1.1) == 3.3

def test_importe_aproximado():
    assert importe(3, 1.1) == approx(3.3)

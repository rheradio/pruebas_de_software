from codigo_a_probar.mcd_corregida import mcd

from hypothesis import given
from hypothesis.strategies import integers

@given(integers(-1000, 1000).filter(lambda x: x != 0), integers(-1000, 1000))
def test_gcd(a, b):
    c = mcd(a, b)
    # 1) c es positivo
    assert c > 0
    # 2) c divide a a
    assert a % c == 0
    # 3) c divide a b
    assert b % c == 0
    # 4) No existe otro número mayor que c que divida a ambos a y b
    for i in range(c + 1, min(abs(a), abs(b)) + 1):
        assert (a % i) or (b % i)

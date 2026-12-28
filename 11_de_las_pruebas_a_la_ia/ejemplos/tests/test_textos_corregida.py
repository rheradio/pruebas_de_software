from codigo_a_probar.textos_corregida import cabe
from pytest import mark

# Caracteres que caben, según las reglas de la tienda
LIMITES = [("recta", False, 30), ("recta", True, 25),
           ("redonda", False, 25), ("redonda", True, 20)]

@mark.parametrize("tipografia, icono, maximo", LIMITES)
def test_limites(tipografia, icono, maximo):
    assert not cabe("", tipografia, icono)
    assert cabe("A", tipografia, icono)
    assert cabe("A" * maximo, tipografia, icono)
    assert not cabe("A" * (maximo + 1), tipografia, icono)

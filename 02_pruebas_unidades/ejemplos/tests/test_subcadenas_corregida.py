from codigo_a_probar.subcadenas_corregida import subcadena_entre_marcas
from pytest import mark

def test_dos_fragmentos():
    texto = "Etiquetas para <<Ana>> y <<Luis>>, gracias"
    assert subcadena_entre_marcas(texto, "<<", ">>") == ["Ana", "Luis"]

@mark.timeout(1)
def test_marca_vacia():
    assert subcadena_entre_marcas("Ana y Luis", "", "") == []

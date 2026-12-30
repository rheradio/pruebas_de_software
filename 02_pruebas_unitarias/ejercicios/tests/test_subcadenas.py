from codigo_a_probar.subcadenas import subcadena_entre_marcas
from pytest import mark

@mark.timeout(1)
@mark.parametrize(
    "cadena, inicio, fin, esperado",
    [
        ("Ana y Luis", "<<", ">>", []),
        ("Para <<Ana>>", "<<", ">>", ["Ana"]),
        ("<<Ana>> y <<Luis>>", "<<", ">>", ["Ana", "Luis"]),
        ("<<>>", "<<", ">>", [""]),
        ("Para <<Ana", "<<", ">>", []),
        ("Para Ana>>", "<<", ">>", []),
        ("Para *Ana*", "*", "*", ["Ana"]),
        ("", "<<", ">>", []),
        ("<<Ana>>", "", ">>", []),
    ],
)
def test_subcadena_entre_marcas(cadena, inicio, fin, esperado):
    assert subcadena_entre_marcas(cadena, inicio, fin) == esperado

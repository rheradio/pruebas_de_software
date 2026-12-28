from codigo_a_probar.levenshtein import levenshtein
from pytest import mark

@mark.parametrize(
    "c1, c2, distancia",
    [
        ("", "", 0),
        ("", "elefante", 8),
        ("universidad", "", 11),
        ("casa", "casa", 0),
        ("pez", "cerilla", 6),
    ],
)
def test_levenshtein(c1, c2, distancia):
    assert levenshtein(c1, c2) == distancia

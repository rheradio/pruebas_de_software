from codigo_a_probar.textos_corregida import nombre_propio
from pytest import mark

@mark.parametrize(
    "texto, esperado",
    [
        ("begoña fernández", "Begoña Fernández"),
        ("BEGOÑA FERNÁNDEZ", "Begoña Fernández"),
        ("  ana   gil ", "Ana Gil"),
        ("bo", "Bo"),
        ("ana de la rosa", "Ana de la Rosa"),
        ("de la torre", "De la Torre"),
    ],
)
def test_nombre_propio(texto, esperado):
    assert nombre_propio(texto) == esperado

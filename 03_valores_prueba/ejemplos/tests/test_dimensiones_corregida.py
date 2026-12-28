from codigo_a_probar.formulario_corregida import texto_admitido
from pytest import mark

@mark.parametrize(
    "texto, admitido",
    [
        ("Iñaki Fernández de Toledo", True),
        ("In\u0303aki Ferna\u0301ndez de Toledo", True),
        ("   ", False),
    ],
    ids=["con tildes", "tildes por separado", "solo espacios"],
)
def test_texto(texto, admitido):
    assert texto_admitido(texto, con_icono=True) == admitido

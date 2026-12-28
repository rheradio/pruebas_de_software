from codigo_a_probar.avisos import ENVIADOS, avisa, envia
from pytest import fixture

@fixture(autouse=True)
def sin_correos():
    ENVIADOS.clear()

def test_envia():
    envia("ana@example.com")
    assert ENVIADOS == ["ana@example.com"]

def test_avisa():
    avisa("luis@example.com").join(timeout=5)
    assert ENVIADOS == ["luis@example.com"]

from time import sleep
from codigo_a_probar.avisos import ENVIADOS, avisa, envia

def test_envia():
    envia("ana@example.com")
    assert ENVIADOS == ["ana@example.com"]

def test_avisa():
    avisa("luis@example.com")
    sleep(0.05)
    assert "luis@example.com" in ENVIADOS

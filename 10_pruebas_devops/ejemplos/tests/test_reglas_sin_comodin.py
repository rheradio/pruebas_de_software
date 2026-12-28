from codigo_a_probar.reglas import coincide

DATOS = ["explorer.exe", "escritura"]

def test_ultimo_campo_sin_comodin():
    assert not coincide(["explorer.exe", "*", "remoto"], DATOS)

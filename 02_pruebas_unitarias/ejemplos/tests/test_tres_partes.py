from codigo_a_probar.textos import nombre_propio

def test_espacios_de_mas():
    texto = "  ana   gil "
    esperado = "Ana Gil"
    obtenido = nombre_propio(texto)
    assert obtenido == esperado

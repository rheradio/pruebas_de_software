from codigo_a_probar.saludos_corregida import saludo

def test_por_la_manana():
    assert saludo(13) == "Buenos días"

def test_por_la_tarde():
    assert saludo(14) == "Buenas tardes"

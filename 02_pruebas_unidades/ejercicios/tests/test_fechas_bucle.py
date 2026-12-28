from codigo_a_probar.fechas import es_bisiesto

CASOS = [(2023, False), (2024, True), (1900, False), (2000, True),
         (1800, False), (2100, False), (2200, False), (2400, True)]

def test_es_bisiesto():
    for anio, esperado in CASOS:
        assert es_bisiesto(anio) == esperado

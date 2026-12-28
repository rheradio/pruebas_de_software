from codigo_a_probar.fechas_corregida import es_bisiesto
from pytest import mark

@mark.parametrize(
    "anio, esperado",
    [(2023, False), (2024, True), (1900, False), (2000, True),
     (1800, False), (2100, False), (2200, False), (2400, True)],
    ids=["2023 corriente", "2024 cada 4", "1900 cada 100", "2000 cada 400",
         "1800 cada 100", "2100 cada 100", "2200 cada 100", "2400 cada 400"],
)
def test_es_bisiesto(anio, esperado):
    assert es_bisiesto(anio) == esperado

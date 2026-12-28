from codigo_a_probar.precios import gastos_de_envio, importe
from pytest import mark

@mark.parametrize("paquetes, total", [(1, 10), (4, 40), (5, 45), (6, 54)])
def test_importe(paquetes, total):
    assert importe(paquetes) == total

@mark.parametrize("paquetes, gastos", [(1, 5), (4, 5), (5, 0), (6, 0)])
def test_envio(paquetes, gastos):
    assert gastos_de_envio(paquetes) == gastos

import sqlite3
from statistics import median
from timeit import repeat
from codigo_a_probar.pedidos_con_indice import busca, crea_tabla, guarda

def tiempo_de_busqueda(pedidos):
    bd = sqlite3.connect(":memory:")
    crea_tabla(bd)
    for i in range(pedidos):
        guarda(bd, f"cliente {i}", "28040", 20)
    return median(repeat(lambda: busca(bd, "cliente 7"), number=10, repeat=20))

def test_el_tiempo_no_crece_con_los_pedidos():
    assert tiempo_de_busqueda(100_000) < 10 * tiempo_de_busqueda(1000)

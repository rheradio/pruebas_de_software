"""Tiempo de una búsqueda según el número de pedidos, con índice y sin él."""
import sqlite3
from statistics import median
from timeit import repeat
from codigo_a_probar import pedidos, pedidos_con_indice

def microsegundos(modulo, cuantos):
    bd = sqlite3.connect(":memory:")
    modulo.crea_tabla(bd)
    for i in range(cuantos):
        modulo.guarda(bd, f"cliente {i}", "28040", 20)
    return median(repeat(lambda: modulo.busca(bd, "cliente 7"), number=20, repeat=50)) / 20 * 1e6

if __name__ == "__main__":
    print("pedidos,sin_indice,con_indice")
    for cuantos in (100, 1000, 10_000, 100_000):
        print(f"{cuantos},{microsegundos(pedidos, cuantos):.1f},{microsegundos(pedidos_con_indice, cuantos):.1f}")

"""Comprobar un artículo: combinaciones y número mínimo de pruebas según t."""
from itertools import combinations
from math import prod

from tests.casos_acts import lee_casos

VALORES = [3, 3, 2, 5, 2, 2, 3, 3, 4, 6, 2, 2, 4, 2, 3]

print("Todas las combinaciones:", prod(VALORES))
for t in range(1, 5):
    a_cubrir = sum(prod(grupo) for grupo in combinations(VALORES, t))
    minimo = prod(sorted(VALORES, reverse=True)[:t])
    pruebas = len(lee_casos(f"financiera_t{t}.csv"))
    print(f"t = {t}: {a_cubrir} combinaciones, mínimo {minimo}, ACTS {pruebas}")

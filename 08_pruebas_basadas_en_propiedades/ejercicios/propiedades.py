"""Comprueba qué propiedades incumple cada una de las cuatro funciones que no ordenan bien."""

from collections import Counter
from itertools import product

FUNCIONES = {
    "A": lambda lista: [],
    "B": lambda lista: lista,
    "C": lambda lista: sorted(set(lista)),
    "D": lambda lista: sorted(lista)[:1] * len(lista),
}
PROPIEDADES = {
    "P1": lambda entrada, salida: len(salida) == len(entrada),
    "P2": lambda entrada, salida: all(x <= y for x, y in zip(salida, salida[1:])),
    "P3": lambda entrada, salida: all(x in entrada for x in salida),
    "P4": lambda entrada, salida: Counter(salida) == Counter(entrada),
}

for nombre, funcion in FUNCIONES.items():
    entrada = [3, 1, 3]
    salida = funcion(entrada)
    incumple = [p for p, cumple in PROPIEDADES.items() if not cumple(entrada, salida)]
    # ¿Qué propiedades se incumplen con alguna de las listas de hasta cuatro elementos?
    listas = [list(v) for n in range(5) for v in product(range(4), repeat=n)]
    alguna = [
        p for p, cumple in PROPIEDADES.items()
        if any(not cumple(lista, funcion(lista)) for lista in listas)
    ]
    print(f"{nombre}: {salida} incumple {', '.join(incumple)}; con otras listas, {', '.join(alguna)}")

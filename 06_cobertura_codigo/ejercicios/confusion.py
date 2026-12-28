"""Muestra qué decisiones de dos condiciones no se distinguen de A or B en unas filas."""
from itertools import product

FILAS = [(False, False), (False, True), (True, False), (True, True)]
DECISIONES = {
    "nunca": lambda a, b: False,
    "A and B": lambda a, b: a and b,
    "A and not B": lambda a, b: a and not b,
    "A": lambda a, b: a,
    "not A and B": lambda a, b: not a and b,
    "B": lambda a, b: b,
    "A != B": lambda a, b: a != b,
    "A or B": lambda a, b: a or b,
    "not (A or B)": lambda a, b: not (a or b),
    "A == B": lambda a, b: a == b,
    "not B": lambda a, b: not b,
    "A or not B": lambda a, b: a or not b,
    "not A": lambda a, b: not a,
    "not A or B": lambda a, b: not a or b,
    "not (A and B)": lambda a, b: not (a and b),
    "siempre": lambda a, b: True,
}

def iguales(correcta, filas):
    return [nombre for nombre, decision in DECISIONES.items()
            if all(decision(*fila) == DECISIONES[correcta](*fila) for fila in filas)]

if __name__ == "__main__":
    tablas = {tuple(decision(*fila) for fila in FILAS) for decision in DECISIONES.values()}
    assert tablas == set(product([False, True], repeat=4))  # están las dieciséis
    print("FF y TT:", iguales("A or B", [FILAS[0], FILAS[3]]))
    print("FF, FT y TF:", iguales("A or B", FILAS[:3]))

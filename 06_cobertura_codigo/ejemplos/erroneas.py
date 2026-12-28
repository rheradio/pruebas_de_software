"""Cuenta cuántas de once decisiones erróneas distingue cada juego de la correcta."""
from itertools import combinations, product
from criterios import cumple_dcc, cumple_mcdc, letras, minimos

def correcta(a, b, c):
    return a and (b or c)

ERRONEAS = [
    lambda a, b, c: a and (b and c),
    lambda a, b, c: a or (b or c),
    lambda a, b, c: a or (b and c),
    lambda a, b, c: (a and b) or c,
    lambda a, b, c: a and b,
    lambda a, b, c: a and c,
    lambda a, b, c: b or c,
    lambda a, b, c: not a and (b or c),
    lambda a, b, c: a and (not b or c),
    lambda a, b, c: a and (b or not c),
    lambda a, b, c: not (a and (b or c)),
]

def es_pairwise(filas):
    return all(len({(f[i], f[j]) for f in filas}) == 4 for i, j in combinations(range(3), 2))

def detectadas(filas):
    return sum(any(erronea(*f) != correcta(*f) for f in filas) for erronea in ERRONEAS)

if __name__ == "__main__":
    posibles = list(product([False, True], repeat=3))
    for nombre, criterio in [("DCC", cumple_dcc), ("MC/DC", cumple_mcdc)]:
        for juego in minimos(correcta, criterio, posibles):
            print(nombre, [letras(fila) for fila in juego], detectadas(juego))
    for juego in combinations(posibles, 4):
        if es_pairwise(juego):
            print("pairwise", [letras(fila) for fila in juego], detectadas(juego))
    cuatro = [detectadas(juego) for juego in combinations(posibles, 4)]
    print(f"Cuatro filas cualesquiera: {sum(cuatro) / len(cuatro):.1f} de media")

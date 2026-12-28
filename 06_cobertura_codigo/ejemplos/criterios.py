"""Muestra la tabla de verdad, los pares de independencia y los juegos mínimos de una decisión.

Escriba la suya en la función «decision» y ejecute: python criterios.py
Con más de cuatro condiciones, el programa puede tardar varios minutos.
"""
from itertools import combinations, product
from mcdc import demostradas

def decision(a, b, c):
    return a and (b or c)

def cumple_cc(decision, filas):
    return all(set(valores) == {True, False} for valores in zip(*filas))

def cumple_dcc(decision, filas):
    return cumple_cc(decision, filas) and len({decision(*fila) for fila in filas}) == 2

def cumple_mcdc(decision, filas):
    return len(demostradas(decision, filas)) == len(filas[0])

def minimos(decision, criterio, posibles):
    """Devuelve todos los juegos del menor tamaño que cumplen el criterio."""
    for tamanio in range(2, len(posibles) + 1):
        juegos = [j for j in combinations(posibles, tamanio) if criterio(decision, j)]
        if juegos:
            return juegos
    return []

def letras(fila):
    return "".join("T" if valor else "F" for valor in fila)

if __name__ == "__main__":
    n = decision.__code__.co_argcount
    posibles = list(product([False, True], repeat=n))
    for numero, fila in enumerate(posibles, start=1):
        print(f"{numero:2}  {letras(fila)}  {letras([decision(*fila)])}")
    for una, otra in combinations(posibles, 2):
        for condicion in demostradas(decision, [una, otra]):
            print(f"Par de {condicion}: {letras(una)} y {letras(otra)}")
    for nombre, criterio in [("CC", cumple_cc), ("DCC", cumple_dcc), ("MC/DC", cumple_mcdc)]:
        for juego in minimos(decision, criterio, posibles):
            print(f"{nombre}: {', '.join(letras(fila) for fila in juego)}")

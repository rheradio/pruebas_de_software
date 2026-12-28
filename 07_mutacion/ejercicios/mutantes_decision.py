from itertools import product

def decision(a, b, c):
    return a or (b and c)

def nombre(fila):
    return "".join("T" if valor else "F" for valor in fila)

for i, condicion in enumerate("ABC"):
    for fijo in (True, False):
        filas = [
            nombre(fila) for fila in product([False, True], repeat=3)
            if decision(*fila) != decision(*fila[:i], fijo, *fila[i + 1:])
        ]
        print(f"{condicion} siempre {'verdadera' if fijo else 'falsa'}:", ", ".join(filas))

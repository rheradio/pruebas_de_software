from itertools import combinations, permutations

def ordenes(secuencia, t):
    """Grupos de t eventos, en el orden en que aparecen en la secuencia."""
    return set(combinations(secuencia, t))

def juego_de_secuencias(eventos, t):
    """Secuencias que contienen todos los órdenes posibles de t eventos."""
    pendientes = set(permutations(eventos, t))
    juego = []
    while pendientes:
        mejor = max(
            permutations(eventos), key=lambda s: len(ordenes(s, t) & pendientes)
        )
        juego.append(mejor)
        pendientes = pendientes - ordenes(mejor, t)
    return juego

if __name__ == "__main__":
    for secuencia in juego_de_secuencias(["icono", "redonda", "96", "cupón"], 3):
        print(" > ".join(secuencia))

"""El orden de los eventos: juegos de secuencias que cumplen una condición."""
from itertools import combinations, permutations

def ordenes(secuencia, t):
    """Grupos de t eventos, en el orden en que aparecen en la secuencia."""
    return set(combinations(secuencia, t))

def juego_de_secuencias(eventos, t, es_valida):
    """Secuencias válidas que contienen todos los órdenes posibles de t eventos."""
    validas = [s for s in permutations(eventos) if es_valida(s)]
    pendientes = set().union(*(ordenes(s, t) for s in validas))
    juego = []
    while pendientes:
        mejor = max(validas, key=lambda s: len(ordenes(s, t) & pendientes))
        juego.append(mejor)
        pendientes = pendientes - ordenes(mejor, t)
    return juego

if __name__ == "__main__":
    EVENTOS = ["texto", "tipografía", "icono", "dirección", "pago"]

    def direccion_antes_que_pago(secuencia):
        return secuencia.index("dirección") < secuencia.index("pago")

    for condicion in (lambda secuencia: True, direccion_antes_que_pago):
        validas = [s for s in permutations(EVENTOS) if condicion(s)]
        trios = set().union(*(ordenes(s, 3) for s in validas))
        juego = juego_de_secuencias(EVENTOS, 3, condicion)
        print(f"{len(validas)} secuencias, {len(trios)} tríos, {len(juego)} pruebas")
    for secuencia in juego:
        print(" > ".join(secuencia))

from itertools import combinations

def demostradas(decision, filas):
    """Devuelve las condiciones cuya influencia demuestran las filas."""
    condiciones = set()
    for una, otra in combinations(filas, 2):
        cambian = [i for i, valor in enumerate(una) if valor != otra[i]]
        if len(cambian) == 1 and decision(*una) != decision(*otra):
            condiciones.add("ABCDEFGH"[cambian[0]])
    return sorted(condiciones)

if __name__ == "__main__":
    T, F = True, False

    def con_defecto(a, b, c):
        return a and (b and c)

    def corregida(a, b, c):
        return a and (b or c)

    print(demostradas(con_defecto, [(T, T, T), (T, F, F), (F, F, F)]))
    print(demostradas(corregida, [(F, T, F), (T, F, F), (T, F, T), (T, T, F)]))

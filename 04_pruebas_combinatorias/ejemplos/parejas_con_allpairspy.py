from allpairspy import AllPairs

parametros = [
    [1, 25, 30],
    ["recta", "cursiva", "redonda", "infantil"],
    ["blanco", "negro"],
    [True, False],
    [48, 96],
]

def es_valida(fila):
    return len(fila) < 4 or not (fila[3] and fila[0] > 25)

casos = list(AllPairs(parametros, filter_func=es_valida))

# Las líneas siguientes no aparecen en el libro: comprueban si el juego contiene todas las parejas
from itertools import combinations, product

for caso in casos:
    print(caso)
print(len(casos), "pruebas")

for i, j in combinations(range(len(parametros)), 2):
    for a, b in product(parametros[i], parametros[j]):
        posible = any(
            fila[i] == a and fila[j] == b and es_valida(fila) for fila in product(*parametros)
        )
        if posible and not any(caso[i] == a and caso[j] == b for caso in casos):
            print("Falta la pareja", (a, b))

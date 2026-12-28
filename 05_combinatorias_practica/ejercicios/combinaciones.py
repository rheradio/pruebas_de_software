from itertools import combinations, product

def combinaciones(casos, t):
    """Combinaciones de t valores que aparecen en alguno de los casos."""
    return {grupo for caso in casos for grupo in combinations(caso.items(), t)}

def todos_los_casos(parametros):
    """Todas las formas de dar un valor a cada parámetro."""
    return [dict(zip(parametros, valores)) for valores in product(*parametros.values())]

def cobertura(casos, validos, t):
    """Proporción de las combinaciones válidas que cubre un juego de pruebas."""
    validas = combinaciones(validos, t)
    return len(combinaciones(casos, t) & validas) / len(validas)

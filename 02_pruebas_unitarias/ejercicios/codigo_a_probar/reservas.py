def reservar(libres, asientos):
    if asientos > libres:
        raise ValueError(f"Solo quedan {libres} asientos")
    return libres - asientos

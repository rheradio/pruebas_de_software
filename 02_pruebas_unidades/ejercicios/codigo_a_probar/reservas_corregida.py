def reservar(libres, asientos):
    if asientos < 1:
        raise ValueError("Se debe reservar al menos un asiento")
    if asientos > libres:
        raise ValueError(f"Solo quedan {libres} asientos")
    return libres - asientos

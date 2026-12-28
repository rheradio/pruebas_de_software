def coincide(regla, datos):
    if len(regla) != len(datos):
        raise ValueError(f"La regla tiene {len(regla)} campos y se han recibido {len(datos)} datos")
    for patron, dato in zip(regla, datos):
        if patron != "*" and patron != dato:
            return False
    return True

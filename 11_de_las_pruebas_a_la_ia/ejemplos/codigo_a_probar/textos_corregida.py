MAXIMO = {"recta": 30, "redonda": 25}

def cabe(texto, tipografia, icono):
    """Indica si un texto cabe en una etiqueta."""
    maximo = MAXIMO[tipografia] - (5 if icono else 0)
    return 1 <= len(texto) <= maximo

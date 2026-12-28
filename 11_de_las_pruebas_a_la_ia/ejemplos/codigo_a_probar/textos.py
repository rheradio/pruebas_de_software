MAXIMO = {"recta": 30, "redonda": 25}

def cabe(texto, tipografia, icono):
    """Indica si un texto cabe en una etiqueta."""
    maximo = 25 if icono else MAXIMO[tipografia]
    return 1 <= len(texto) <= maximo

# Caracteres que caben en una etiqueta sin icono
CAPACIDAD = {"recta": 30, "cursiva": 30, "redonda": 25, "infantil": 30}

def crear_etiquetas(texto, tipografia, color, icono, cantidad):
    maximo = 25 if icono or tipografia == "redonda" else 30
    if not 1 <= len(texto) <= maximo:
        raise ValueError(f"El texto debe tener entre 1 y {maximo} caracteres")
    if cantidad not in (48, 96):
        raise ValueError("Solo se venden 48 o 96 etiquetas")
    caben = CAPACIDAD[tipografia]
    if icono:
        caben = caben - 5
    color_texto = "blanco" if color == "negro" else "negro"
    etiqueta = {"texto": texto[:caben], "color_texto": color_texto}
    return [etiqueta] * cantidad

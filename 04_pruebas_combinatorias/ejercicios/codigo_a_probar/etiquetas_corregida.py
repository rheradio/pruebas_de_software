# Caracteres que caben en una etiqueta sin icono
CAPACIDAD = {"recta": 30, "cursiva": 30, "redonda": 25, "infantil": 30}
SIGNOS = " .,-'"

def maximo_caracteres(tipografia, icono):
    maximo = CAPACIDAD[tipografia]
    return maximo - 5 if icono else maximo

def se_puede_imprimir(texto):
    validos = all(letra.isalnum() or letra in SIGNOS for letra in texto)
    return validos and any(letra.isalnum() for letra in texto)

def crear_etiquetas(texto, tipografia, color, icono, cantidad):
    maximo = maximo_caracteres(tipografia, icono)
    if not 1 <= len(texto) <= maximo:
        raise ValueError(f"El texto debe tener entre 1 y {maximo} caracteres")
    if not se_puede_imprimir(texto):
        raise ValueError("El texto contiene caracteres que no se pueden imprimir")
    if cantidad not in (48, 96):
        raise ValueError("Solo se venden 48 o 96 etiquetas")
    color_texto = "blanco" if color == "negro" else "negro"
    etiqueta = {"texto": texto, "color_texto": color_texto}
    return [etiqueta] * cantidad

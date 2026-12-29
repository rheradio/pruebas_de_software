MINUSCULAS = ["de", "del", "la", "las", "los", "y"]

def nombre_propio(texto):
    if texto.strip() == "":
        raise ValueError("El texto está vacío")
    palabras = texto.lower().split()
    for i, palabra in enumerate(palabras):
        if i == 0 or palabra not in MINUSCULAS:
            palabras[i] = palabra.capitalize()
    return " ".join(palabras)

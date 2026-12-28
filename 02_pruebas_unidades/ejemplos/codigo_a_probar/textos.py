def nombre_propio(texto):
    if texto.strip() == "":
        raise ValueError("El texto está vacío")
    palabras = [palabra.capitalize() for palabra in texto.split()]
    return " ".join(palabras)

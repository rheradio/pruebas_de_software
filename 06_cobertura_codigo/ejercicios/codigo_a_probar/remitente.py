def texto_etiqueta(nombre, apellido, mayusculas):
    texto = nombre
    if apellido:
        texto = texto + " " + apellido
    if mayusculas:
        texto = texto.upper()
    if len(texto) > 30:
        raise ValueError("El texto no cabe en la etiqueta")
    return texto

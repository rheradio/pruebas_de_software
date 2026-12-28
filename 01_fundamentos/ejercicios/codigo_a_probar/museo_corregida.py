def precio_entrada(edad, dia):
    if edad < 6 or dia == "miércoles":
        return 0
    if edad < 18 or edad >= 65:
        return 6
    return 12

def descuento(cantidad):
    if cantidad < 48:
        return 0
    if cantidad >= 48 and cantidad < 96:
        return 5
    return 10

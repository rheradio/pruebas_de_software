def es_triangulo(a, b, c):
    if a >= b + c or b >= a + c or c >= a + b:
        return False
    return True

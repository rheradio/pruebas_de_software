def es_triangulo(a, b, c):
    if (a >= b + c or b >= a + c or c >= a + b
            or a <= abs(b - c) or b <= abs(a - c) or c <= abs(a - b)):
        return False
    return True

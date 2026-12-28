def clasificar_triangulo(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return "no es un triángulo"
    if a == b and b == c:
        return "equilátero"
    if a == b or b == c or a == c:
        return "isósceles"
    return "escaleno"

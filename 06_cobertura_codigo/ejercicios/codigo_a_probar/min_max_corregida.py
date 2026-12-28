def min_max(valores):
    if valores == []:
        return None
    minimo = maximo = valores[0]
    i = 1
    while i < len(valores):
        menor, mayor = valores[i], valores[min(i + 1, len(valores) - 1)]
        if menor > mayor:
            menor, mayor = mayor, menor
        if menor < minimo:
            minimo = menor
        if mayor > maximo:
            maximo = mayor
        i = i + 2
    return minimo, maximo

def no_caben(textos, maximo):
    total = 0
    for texto in textos:
        if len(texto) > maximo:
            total += 1
    return total

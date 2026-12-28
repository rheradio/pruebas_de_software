def moda(lista):
    assert lista != []
    assert None not in lista
    maximo = None
    ocurrencias = {}
    for elemento in lista:
        if elemento not in ocurrencias:
            ocurrencias[elemento] = 0
        ocurrencias[elemento] += 1
        if maximo is None or ocurrencias[elemento] > ocurrencias[maximo]:
            maximo = elemento
    return maximo

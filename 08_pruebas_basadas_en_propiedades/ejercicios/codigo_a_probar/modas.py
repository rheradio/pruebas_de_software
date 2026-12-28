def modas(lista):
    assert lista != []
    assert None not in lista
    maximo = None
    modas = []
    ocurrencias = {}
    for elemento in lista:
        if elemento not in ocurrencias:
            ocurrencias[elemento] = 0
        ocurrencias[elemento] += 1
        if maximo is None or ocurrencias[elemento] > maximo:
            maximo = ocurrencias[elemento]
    for elemento in lista:
        if ocurrencias[elemento] == maximo and elemento not in modas:
            modas.append(elemento)
    return sorted(modas)

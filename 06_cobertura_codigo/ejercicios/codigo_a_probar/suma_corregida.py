def suma_digitos(lista1, lista2):
    lista1, lista2 = lista1[::-1], lista2[::-1]
    resultado, llevada = [], 0
    for i in range(max(len(lista1), len(lista2))):
        digito1 = lista1[i] if i < len(lista1) else 0
        digito2 = lista2[i] if i < len(lista2) else 0
        if digito1 < 0 or digito1 > 9 or digito2 < 0 or digito2 > 9:
            raise ValueError("Cada dígito debe estar entre 0 y 9")
        total = digito1 + digito2 + llevada
        resultado.insert(0, total % 10)
        llevada = total // 10
    if llevada > 0:
        resultado.insert(0, llevada)
    return resultado

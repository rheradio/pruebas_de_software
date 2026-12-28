def levenshtein(c1, c2):
    fila = list(range(len(c2) + 1))
    for i, letra1 in enumerate(c1, start=1):
        nueva = [i]
        for j, letra2 in enumerate(c2, start=1):
            cambio = 0 if letra1 == letra2 else 1
            nueva.append(min(fila[j] + 1, nueva[j - 1] + 1, fila[j - 1] + cambio))
        fila = nueva
    return fila[-1]

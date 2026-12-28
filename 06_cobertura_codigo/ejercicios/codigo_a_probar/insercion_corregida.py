def ordena(valores):
    for i in range(1, len(valores)):
        actual = valores[i]
        j = i - 1
        while j >= 0 and valores[j] > actual:
            valores[j + 1] = valores[j]
            j = j - 1
        valores[j + 1] = actual
    return valores

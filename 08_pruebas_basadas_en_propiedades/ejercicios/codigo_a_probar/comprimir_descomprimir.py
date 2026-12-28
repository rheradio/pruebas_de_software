def comprimir(cadena_entrada):
    salida = ""
    num_caracteres = 1
    caracter = cadena_entrada[0]
    for i in range(1, len(cadena_entrada)):
        if cadena_entrada[i] == caracter:
            num_caracteres += 1
        else:
            salida += f"{caracter}"
            if num_caracteres > 1:
                salida += f"-{num_caracteres}"
            else:
                salida += ""
            caracter = cadena_entrada[i]
            num_caracteres = 1
    salida += f"{caracter}"
    if num_caracteres > 1:
        salida += f"-{num_caracteres}"
    return salida


def descomprimir(cadena_entrada):
    salida = ""
    for i in range(len(cadena_entrada)):
        if cadena_entrada[i] != "-":
            if i > 1 and cadena_entrada[i - 1] == "-":
                for j in range(int(cadena_entrada[i]) - 1):
                    salida += cadena_entrada[i - 2]
            else:
                salida += cadena_entrada[i]
    return salida

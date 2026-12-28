def comprimir(cadena_entrada):
    if cadena_entrada == "":
        return ""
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
    i = 0
    while i < len(cadena_entrada):
        if cadena_entrada[i] != "-":
            if i > 1 and cadena_entrada[i - 1] == "-":
                num_caracteres = cadena_entrada[i]
                j = i + 1
                while j < len(cadena_entrada) and cadena_entrada[j].isnumeric():
                    num_caracteres += cadena_entrada[j]
                    j += 1
                for k in range(int(num_caracteres) - 1):
                    salida += cadena_entrada[i - 2]
                i += j - i - 1
            else:
                salida += cadena_entrada[i]
        i += 1
    return salida

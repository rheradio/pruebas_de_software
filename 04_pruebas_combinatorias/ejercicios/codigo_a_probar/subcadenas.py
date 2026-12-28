def subcadena_entre_marcas(cadena, marca_inicio, marca_fin):
    if marca_inicio == "" or marca_fin == "":
        return []
    resultado = []
    posicion = 0
    while posicion < len(cadena) - len(marca_fin):
        inicio = cadena.find(marca_inicio, posicion)
        if inicio == -1:
            break
        inicio += len(marca_inicio)
        fin = cadena.find(marca_fin, inicio)
        if fin == -1:
            break
        resultado.append(cadena[inicio:fin])
        posicion += fin + len(marca_fin)
    return resultado

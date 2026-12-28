def cambio_de_velocidad(ruta, kilos):
    with open(ruta) as fichero:
        impulso = sum(float(linea) for linea in fichero)
    return impulso / kilos

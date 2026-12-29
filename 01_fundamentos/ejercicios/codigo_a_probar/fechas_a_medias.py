def es_bisiesto(anio):
    if anio % 4 == 0:
        if anio % 100 == 0:
            return False
        return True
    return False

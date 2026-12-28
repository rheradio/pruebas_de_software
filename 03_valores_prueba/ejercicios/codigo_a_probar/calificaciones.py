def calificacion(nota):
    if nota < 0 or nota > 10:
        raise ValueError("La nota debe estar entre 0 y 10")
    if nota < 5:
        return "suspenso"
    if nota < 7:
        return "aprobado"
    if nota <= 9:
        return "notable"
    return "sobresaliente"

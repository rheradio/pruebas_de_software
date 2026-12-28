DIAS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"]
AJUSTE = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]

def dia_semana(dia, mes, anio):
    if mes < 3:
        anio = anio - 1
    bisiestos = anio // 4 - anio // 100 + anio // 400
    return DIAS[(anio + bisiestos + AJUSTE[mes - 1] + dia) % 7]

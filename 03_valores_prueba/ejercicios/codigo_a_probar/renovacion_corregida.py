def renovar(fecha):
    if fecha.month == 2 and fecha.day == 29:
        fecha = fecha.replace(day=28)
    return fecha.replace(year=fecha.year + 1)

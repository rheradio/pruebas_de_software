from datetime import date, timedelta
from codigo_a_probar.calendario import dia_semana

DIAS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
fallos = []
fecha = date(1900, 1, 1)
while fecha <= date(2099, 12, 31):
    if dia_semana(fecha.day, fecha.month, fecha.year) != DIAS[fecha.weekday()]:
        fallos.append(fecha)
    fecha = fecha + timedelta(days=1)
print(len(fallos), "fallos en los meses", {fecha.month for fecha in fallos})

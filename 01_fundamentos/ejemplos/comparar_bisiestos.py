from calendar import isleap
from codigo_a_probar.fechas import es_bisiesto

fallos = []
for anio in range(1, 10000):
    if es_bisiesto(anio) != isleap(anio):
        fallos.append(anio)
print(len(fallos), "fallos:", fallos[:6], "...")

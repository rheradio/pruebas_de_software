"""JHipster: pruebas al azar que hacen falta para dar con el defecto más raro."""
from math import ceil, log

MOSO = 0.0049   # proporción de configuraciones con MongoDB e inicio de sesión social

n = ceil(log(0.05) / log(1 - MOSO))
print(f"{n} configuraciones, {n * 10 / 60:.0f} horas")
print(f"Con 41, la probabilidad es del {1 - (1 - MOSO)**41:.0%}")

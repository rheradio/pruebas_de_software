"""¿Qué pareja tiene la culpa? Falla la quinta prueba."""
from combinaciones import combinaciones
from tests.casos_acts import lee_casos

casos = lee_casos("navegadores.csv")
fallidos = [casos[4]]
superados = [caso for caso in casos if caso not in fallidos]
for pareja in sorted(combinaciones(fallidos, 2) - combinaciones(superados, 2)):
    print(" + ".join(valor for _, valor in pareja))

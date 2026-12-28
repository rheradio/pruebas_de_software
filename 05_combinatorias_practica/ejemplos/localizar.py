from codigo_a_probar.pedidos import lee_texto
from combinaciones import combinaciones
from tests.casos_acts import lee_casos

def funciona(caso):
    datos = "Begoña".encode("utf-8")
    return lee_texto(datos, caso["sistema"], caso["pedidos"]) == "Begoña"

casos = lee_casos("taller_t2.csv")
superados = [caso for caso in casos if funciona(caso)]
fallidos = [caso for caso in casos if not funciona(caso)]
for pareja in sorted(combinaciones(fallidos, 2) - combinaciones(superados, 2)):
    print(pareja)

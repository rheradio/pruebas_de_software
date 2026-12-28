from combinaciones import cobertura, combinaciones, todos_los_casos
from tests.casos_acts import lee_casos

parametros = {
    "sistema": ["windows", "macos", "linux"],
    "pedidos": ["fichero", "mysql", "postgresql"],
    "impresora": ["laser", "termica"],
    "conexion": ["usb", "red"],
    "procesador": ["intel", "arm"],
}
plataformas = todos_los_casos(parametros)
probadas = lee_casos("taller_probadas.csv")
for t in (1, 2, 3):
    print(f"t = {t}: {cobertura(probadas, plataformas, t):.0%}")

faltan = combinaciones(plataformas, 2) - combinaciones(probadas, 2)
print("Parejas que faltan:", len(faltan))
print((("sistema", "windows"), ("pedidos", "fichero")) in faltan)

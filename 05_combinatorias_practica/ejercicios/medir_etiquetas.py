"""Medir los juegos del Tema 4: qué cubren las 4 pruebas de t = 1 y las 12 de t = 2."""
from combinaciones import cobertura, todos_los_casos
from tests.casos_acts import lee_casos

parametros = {
    "longitud": [1, 25, 30],
    "tipografia": ["recta", "cursiva", "redonda", "infantil"],
    "color": ["blanco", "negro"],
    "icono": [True, False],
    "cantidad": [48, 96],
}
validos = [
    caso for caso in todos_los_casos(parametros)
    if not (caso["icono"] and caso["longitud"] > 25)
]
for fichero in ("etiquetas_t1.csv", "etiquetas_t2.csv"):
    casos = lee_casos(fichero)
    medidas = [f"{cobertura(casos, validos, t):.0%}" for t in (1, 2, 3)]
    print(fichero, len(casos), "pruebas:", ", ".join(medidas))

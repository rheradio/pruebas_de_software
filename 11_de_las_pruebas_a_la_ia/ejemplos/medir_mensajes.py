from codigo_a_probar.clasificador import lee_mensajes
from combinaciones import cobertura, combinaciones, todos_los_casos

mensajes = lee_mensajes("mensajes.csv")
todos = todos_los_casos({"ciudad": ["Madrid", "Bilbao", "Sevilla"],
                         "clase": ["elogio", "queja"]})
print(f"{cobertura(mensajes, todos, 2):.0%}")
print(combinaciones(todos, 2) - combinaciones(mensajes, 2))

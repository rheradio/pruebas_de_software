"""¿Azar o combinaciones? Comprueba los cálculos con una simulación."""
import random
from math import ceil, log

from combinaciones import cobertura, todos_los_casos

NO_LA_CUBRE = 1 - 1 / 4**2   # una prueba no contiene una pareja concreta

print("Parejas:", 10 * 4**2)
print(f"16 pruebas la cubren con probabilidad {1 - NO_LA_CUBRE**16:.1%}")
print(f"Parejas sin cubrir, de media: {160 * NO_LA_CUBRE**16:.0f}")
n = ceil(log(0.01) / log(NO_LA_CUBRE))
print(f"Para llegar al 99%: {n} pruebas; faltan {160 * NO_LA_CUBRE**n:.1f} parejas de media")

todos = todos_los_casos({f"p{i}": [1, 2, 3, 4] for i in range(1, 6)})
random.seed(2027)
juegos = [cobertura(random.choices(todos, k=16), todos, 2) for _ in range(200)]
print(f"Simulación con 200 juegos de 16 pruebas: {sum(juegos) / len(juegos):.1%}")

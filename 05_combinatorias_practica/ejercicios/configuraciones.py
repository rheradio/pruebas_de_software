"""BusyBox, la aplicación del banco y los programas de grafos: configuraciones válidas y cobertura."""
from combinaciones import cobertura, todos_los_casos
from tests.casos_acts import lee_casos

SI_NO = [True, False]
BUSYBOX = ["STATIC", "PIE", "FEATURE_PREFER_APPLETS", "BUILD_LIBBUSYBOX",
           "FEATURE_INDIVIDUAL", "FEATURE_SHARED_BUSYBOX"]
ALGORITMOS = ["numeracion", "conexas", "fuertemente_conexas", "ciclos",
              "prim", "kruskal", "camino_minimo"]

def busybox_valida(c):
    if c["PIE"] and c["STATIC"]:
        return False
    if c["BUILD_LIBBUSYBOX"]:
        return not (c["FEATURE_PREFER_APPLETS"] or c["PIE"] or c["STATIC"])
    return not (c["FEATURE_INDIVIDUAL"] or c["FEATURE_SHARED_BUSYBOX"])

def grafos_valida(c):
    dirigido = c["tipo"] == "dirigido"
    busqueda = c["busqueda"]
    permitidos = {
        "numeracion": busqueda != "ninguna",
        "conexas": not dirigido and busqueda != "ninguna",
        "fuertemente_conexas": dirigido and busqueda == "profundidad",
        "ciclos": busqueda == "profundidad",
        "prim": not dirigido and c["pesos"] and busqueda == "ninguna",
        "kruskal": not dirigido and c["pesos"] and busqueda == "ninguna",
        "camino_minimo": dirigido and c["pesos"] and busqueda == "ninguna",
    }
    elegidos = [a for a in ALGORITMOS if c[a]]
    return bool(elegidos) and all(permitidos[a] for a in elegidos)

def resume_juego(fichero, validas, es_valida):
    casos = lee_casos(fichero)
    utiles = [caso for caso in casos if es_valida(caso)]   # las demás no se pueden ejecutar
    parejas = cobertura(utiles, validas, 2)
    print(f"  {fichero}: {len(utiles)} de {len(casos)} pruebas válidas, parejas {parejas:.0%}")

if __name__ == "__main__":
    todas = todos_los_casos({opcion: SI_NO for opcion in BUSYBOX})
    validas = [c for c in todas if busybox_valida(c)]
    print("BusyBox:", len(validas), "válidas de", len(todas))
    resume_juego("busybox_t2.csv", validas, busybox_valida)

    parametros = {o: SI_NO for o in ("modo_oscuro", "avisos", "letra_grande", "ahorro_datos")}
    parametros["desbloqueo"] = ["huella", "cara", "pin", "ninguno"]
    parametros["tarjeta"] = ["credito", "debito", "ninguna"]
    validas = todos_los_casos(parametros)
    falla = lambda c: c["modo_oscuro"] and c["desbloqueo"] == "cara"
    print("Banco:", len(validas), "configuraciones; fallan", sum(map(falla, validas)))
    for fichero in ("banco_t1.csv", "banco_cara_primero_t1.csv", "banco_t2.csv"):
        resume_juego(fichero, validas, lambda c: True)
        print("    pruebas que descubren el fallo:", sum(map(falla, lee_casos(fichero))))

    parametros = {"tipo": ["dirigido", "no_dirigido"], "pesos": SI_NO}
    parametros["busqueda"] = ["profundidad", "anchura", "ninguna"]
    parametros |= {algoritmo: SI_NO for algoritmo in ALGORITMOS}
    todas = todos_los_casos(parametros)
    validas = [c for c in todas if grafos_valida(c)]
    print("Grafos:", len(validas), "válidas de", len(todas))
    for fichero in ("grafos_t1.csv", "grafos_t2.csv", "grafos_t3.csv", "grafos_sin_restricciones_t2.csv"):
        resume_juego(fichero, validas, grafos_valida)

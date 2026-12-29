def leer_pedidos(ruta):
    pedidos = []
    with open(ruta, encoding="utf-8") as fichero:
        for linea in fichero:
            texto, cantidad = linea.strip().split(";")
            pedidos.append((texto, int(cantidad)))
    return pedidos

def total_etiquetas(ruta):
    return sum(cantidad for texto, cantidad in leer_pedidos(ruta))

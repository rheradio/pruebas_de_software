def guardar_pedido(ruta, texto, cantidad):
    with open(ruta, "a", encoding="utf-8") as fichero:
        fichero.write(f"{texto};{cantidad}\n")

def leer_pedidos(ruta):
    pedidos = []
    with open(ruta, encoding="utf-8") as fichero:
        for linea in fichero:
            if linea.strip() != "":
                texto, cantidad = linea.strip().split(";")
                pedidos.append((texto, int(cantidad)))
    return pedidos

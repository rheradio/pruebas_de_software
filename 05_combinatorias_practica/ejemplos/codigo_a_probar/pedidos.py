# Codificación con la que cada sistema lee los ficheros si no se indica otra
POR_DEFECTO = {"windows": "cp1252", "macos": "utf-8", "linux": "utf-8"}

def lee_texto(datos, sistema, pedidos):
    if pedidos == "fichero":
        return datos.decode(POR_DEFECTO[sistema])
    return datos.decode("utf-8")

def importe_sin_descuento(paquetes):
    return 10 * paquetes

def importe(paquetes):
    total = importe_sin_descuento(paquetes)
    return 0.9 * total if paquetes >= 5 else total

def gastos_de_envio(paquetes):
    return 0 if importe_sin_descuento(paquetes) >= 50 else 5

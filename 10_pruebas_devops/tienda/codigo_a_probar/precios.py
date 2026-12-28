def importe(paquetes):
    total = 10 * paquetes
    if paquetes >= 5:          # nuevo: descuento del 10%
        total = 0.9 * total    # nuevo
    return total

def gastos_de_envio(paquetes):
    return 0 if importe(paquetes) >= 50 else 5

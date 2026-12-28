def descuento(importe, socio):
    if socio:
        if importe > 50:
            return importe * 0.10
    return 0

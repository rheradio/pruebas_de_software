from datetime import timedelta

def fecha_de_entrega(pedido, dias):
    entrega = pedido
    while dias > 0:
        entrega = entrega + timedelta(days=1)
        if entrega.weekday() < 5:
            dias = dias - 1
    return entrega

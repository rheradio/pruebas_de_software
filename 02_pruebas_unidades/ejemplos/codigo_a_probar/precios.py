PRECIOS = {48: 10, 96: 18}

def precio(unidades, urgente=False):
    total = PRECIOS[unidades]
    if urgente:
        total = total + 4
    return total

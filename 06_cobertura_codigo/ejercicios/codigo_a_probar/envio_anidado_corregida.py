def gastos_de_envio(importe, peninsula, socio):
    if peninsula:
        if importe >= 50:
            return 0
        if socio:
            return 0
        return 5
    return 9

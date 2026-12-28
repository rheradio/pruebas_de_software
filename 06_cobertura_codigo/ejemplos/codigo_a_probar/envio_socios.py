def gastos_de_envio(importe, peninsula, socio):
    if peninsula and (importe >= 50 and socio):
        return 0
    if peninsula:
        return 5
    return 9

def gastos_de_envio(importe, islas):
    gastos = 5
    if islas:
        gastos = gastos + 4
    if importe >= 50:
        gastos = 0
    return gastos

def confirma(pedido, cobra, envia_correo):
    envia_correo(pedido["correo"], "Hemos recibido su pedido")
    if not cobra(pedido["tarjeta"], pedido["importe"]):
        return "rechazado"
    return "confirmado"

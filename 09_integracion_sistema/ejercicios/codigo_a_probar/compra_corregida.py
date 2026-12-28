def confirma(pedido, cobra, envia_correo):
    if not cobra(pedido["tarjeta"], pedido["importe"]):
        return "rechazado"
    envia_correo(pedido["correo"], "Hemos recibido su pedido")
    return "confirmado"

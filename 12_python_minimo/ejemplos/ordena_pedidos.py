pedidos = [("Begoña", 48), ("Ana", 12), ("Luis", 96)]

def cantidad(pedido):
    return pedido[1]

print(sorted(pedidos, key=cantidad))
print(sorted(pedidos, key=lambda pedido: pedido[1]))

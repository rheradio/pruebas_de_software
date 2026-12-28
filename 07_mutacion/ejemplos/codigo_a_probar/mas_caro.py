def mas_caro(precios):
    maximo = precios[0]
    for precio in precios:
        # gremlin: pardon[equivalent] si dos precios son iguales, da lo mismo
        if precio > maximo:
            maximo = precio
    return maximo

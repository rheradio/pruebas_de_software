def dos_veces(funcion):
    def nueva():
        funcion()
        funcion()
    return nueva

@dos_veces
def saluda():
    print("Hola")

saluda()

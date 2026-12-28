NEWTONS_POR_LIBRA = 4.448

def escribe_impulsos(ruta, encendidos):
    with open(ruta, "w") as fichero:
        for segundos, libras in encendidos:
            newtons = libras * NEWTONS_POR_LIBRA
            fichero.write(f"{segundos * newtons}\n")

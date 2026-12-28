def escribe_impulsos(ruta, encendidos):
    with open(ruta, "w") as fichero:
        for segundos, libras in encendidos:
            fichero.write(f"{segundos * libras}\n")

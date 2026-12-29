from codigo_a_probar.fechas import es_bisiesto

def prueba(anio, esperado):
    obtenido = es_bisiesto(anio)
    if obtenido == esperado:
        print(anio, "correcto")
    else:
        print(anio, "incorrecto: devuelve", obtenido, "y se esperaba", esperado)

prueba(2023, False)
prueba(2024, True)
prueba(1900, False)

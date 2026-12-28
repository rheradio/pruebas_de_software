def cantidad(linea):
    try:
        texto, numero = linea.split(";")
        return int(numero)
    except ValueError:
        return 0

def test_cantidad():
    assert cantidad("Begoña;48") == 48
    assert cantidad("Begoña;muchas") == 0        # int("muchas") lanza ValueError
    assert cantidad("Begoña") == 0               # falta un valor para repartir entre dos

def test_ficheros(tmp_path):                     # tmp_path es una carpeta vacía
    ruta = tmp_path / "pedidos.csv"
    with open(ruta, "w", encoding="utf-8") as fichero:
        fichero.write("Begoña;48\nLuis;12\n")
    with open(ruta, encoding="utf-8") as fichero:
        assert sum(cantidad(linea) for linea in fichero) == 60

def test_operaciones():
    linea = "  begoña;48\n"                        # \n es un salto de línea
    assert linea.strip() == "begoña;48"            # sin los espacios de los extremos
    assert linea.strip().split(";") == ["begoña", "48"]
    assert " ".join(["Luis", "Pérez"]) == "Luis Pérez"
    assert "begoña".capitalize() == "Begoña"
    assert "ñ" in linea and linea.find("z") == -1
    assert "A" * 3 + "B" == "AAAB"                 # repite y concatena

def test_formato():
    libres, precio, cobertura = 3, 6.5, 0.256
    assert f"Quedan {libres} asientos" == "Quedan 3 asientos"
    assert f"{precio:.2f} euros" == "6.50 euros"   # dos decimales
    assert f"{cobertura:.0%}" == "26%"             # porcentaje sin decimales

def test_segmentos():
    texto = "etiqueta"
    assert texto[1:4] == "tiq" and texto[:3] == "eti" and texto[3:] == "queta"
    assert texto[-1] == "a" and texto[::-1] == "ateuqite"
    assert texto[2:99] == "iqueta"                 # no falla; texto[99], sí

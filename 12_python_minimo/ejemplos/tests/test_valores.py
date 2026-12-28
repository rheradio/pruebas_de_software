def test_numeros():
    assert 7 / 2 == 3.5                          # entre enteros, el resultado es real
    assert 7 // 2 == 3 and 7 % 2 == 1            # cociente entero y resto
    assert -7 // 2 == -4 and -7 % 2 == 1         # en Java, -3 y -1
    assert 10 ** 20 + 1 > 10 ** 20               # potencias; los enteros no se desbordan
    assert int(3.99) == 3 and int("48") == 48    # quita los decimales; convierte un texto
    assert round(2.5) == 2 and round(3.5) == 4   # en Java, 3 y 4

def test_condiciones():
    edad, cupon = 17, None                       # dos asignaciones en una línea
    assert 0 <= edad < 18                        # 0 <= edad and edad < 18
    assert not (edad < 14 or edad > 65)
    assert cupon is None and edad is not None
    assert (cupon or "ninguno") == "ninguno"     # None equivale a False

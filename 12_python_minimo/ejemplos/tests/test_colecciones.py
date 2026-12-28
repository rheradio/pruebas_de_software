def test_listas_y_tuplas():
    pedidos = [("Begoña", 48), ("Luis", 12)]     # una lista de tuplas
    pedidos.append(("Ángel", 30))                # los paréntesis interiores crean la tupla
    assert len(pedidos) == 3 and pedidos[-1] == ("Ángel", 30)
    texto, cantidad = pedidos[0]                 # reparte la tupla entre dos variables
    assert texto == "Begoña" and cantidad == 48
    assert [0] * 3 + [5] == [0, 0, 0, 5]         # repite y concatena

def test_diccionarios_y_conjuntos():
    precios = {"vinilo": 10, "tela": 14}
    precios["papel"] = 6                         # añade la clave o cambia su valor
    assert precios["tela"] == 14 and precios.get("lona", 0) == 0
    del precios["tela"]                          # borra la clave y su valor
    assert "tela" not in precios and list(precios) == ["vinilo", "papel"]
    todas, probadas = {"usb", "red", "wifi"}, {"usb"}
    assert todas - probadas == {"red", "wifi"} and todas & probadas == {"usb"}

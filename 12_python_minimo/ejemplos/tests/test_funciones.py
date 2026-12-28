def gastos_de_envio(importe, islas=False, limite=50):
    """Devuelve los gastos de envío de un pedido, en euros."""
    if importe >= limite:
        return 0
    return 9 if islas else 5

def test_argumentos():
    assert gastos_de_envio(20) == 5              # islas=False y limite=50
    assert gastos_de_envio(20, True) == 9        # por posición
    assert gastos_de_envio(20, limite=15) == 0   # por nombre
    fila, caso = (20, True), {"importe": 60, "islas": True}
    assert gastos_de_envio(*fila) == 9           # gastos_de_envio(20, True)
    assert gastos_de_envio(**caso) == 0          # gastos_de_envio(importe=60, islas=True)

def test_funciones_como_argumentos():
    textos = ["Begoña", "Luis", "Ángel"]
    assert max(textos, key=len) == "Begoña"
    assert sorted(textos, key=lambda texto: texto[-1]) == ["Begoña", "Ángel", "Luis"]

def test_comprensiones():
    precios = {"vinilo": 10, "tela": 14, "papel": 6}
    assert [n.upper() for n in precios if len(n) > 4] == ["VINILO", "PAPEL"]
    assert {len(n) for n in precios} == {4, 5, 6}         # conjunto
    assert {n: p * 2 for n, p in precios.items() if p < 12} == {"vinilo": 20, "papel": 12}
    assert sum(p for p in precios.values()) == 30         # sin crear la lista
    assert any(p > 12 for p in precios.values())          # alguno
    assert not all(p > 12 for p in precios.values())      # todos

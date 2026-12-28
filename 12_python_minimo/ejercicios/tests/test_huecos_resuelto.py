from pytest import mark

@mark.parametrize("obtenido, esperado", [
    (17 // 5, 3),
    (1 < 3 < 2, False),
    ([] or "nada", "nada"),
    ("Begoña"[1:3], "eg"),
    ("Luis;12".split(";")[1], "12"),
    (f"{0.5:.0%}", "50%"),
    ({"vinilo": 10}.get("tela", 0), 0),
    (len({3, 5, 3}), 2),
    ([3, 1, 2].sort(), None),
    (list(range(2, 5)), [2, 3, 4]),
    ([n * 2 for n in (1, 5, 8) if n > 4], [10, 16]),
    (max(["usb", "wifi"], key=len), "wifi"),
])
def test_huecos(obtenido, esperado):
    assert obtenido == esperado

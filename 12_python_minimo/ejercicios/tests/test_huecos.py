from pytest import mark

___ = "?"

@mark.parametrize("obtenido, esperado", [
    (17 // 5, ___),
    (1 < 3 < 2, ___),
    ([] or "nada", ___),
    ("Begoña"[1:3], ___),
    ("Luis;12".split(";")[1], ___),
    (f"{0.5:.0%}", ___),
    ({"vinilo": 10}.get("tela", 0), ___),
    (len({3, 5, 3}), ___),
    ([3, 1, 2].sort(), ___),
    (list(range(2, 5)), ___),
    ([n * 2 for n in (1, 5, 8) if n > 4], ___),
    (max(["usb", "wifi"], key=len), ___),
])
def test_huecos(obtenido, esperado):
    assert obtenido == esperado

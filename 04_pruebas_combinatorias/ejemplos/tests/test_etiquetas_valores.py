from codigo_a_probar.etiquetas import crear_etiquetas
from pytest import mark

@mark.parametrize(
    "longitud, tipografia, color, icono, cantidad",
    [
        (25, "recta", "negro", False, 96),
        (30, "cursiva", "blanco", False, 48),
        (1, "redonda", "negro", True, 48),
        (30, "infantil", "negro", False, 48),
    ],
)
def test_cada_valor(longitud, tipografia, color, icono, cantidad):
    texto = "A" * longitud
    etiquetas = crear_etiquetas(texto, tipografia, color, icono, cantidad)
    assert len(etiquetas) == cantidad
    for etiqueta in etiquetas:
        assert etiqueta["texto"] == texto
        assert etiqueta["color_texto"] != color

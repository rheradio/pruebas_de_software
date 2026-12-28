from codigo_a_probar.tienda_corregida import app
from pytest import mark

cliente = app.test_client()
VALIDO = {"texto": "Ana", "tipografia": "recta", "color": "negro", "cantidad": "48"}

def test_peticion_valida():
    assert cliente.post("/pedido", data=VALIDO).status_code == 200

@mark.parametrize(
    "campo, valor",
    [
        ("texto", ""),
        ("tipografia", "medieval"),
        ("color", "rosa"),
        ("cantidad", "47"),
        ("cantidad", "muchas"),
    ],
)
def test_valor_no_valido(campo, valor):
    assert cliente.post("/pedido", data=VALIDO | {campo: valor}).status_code == 400

@mark.parametrize("campo", VALIDO)
def test_campo_ausente(campo):
    datos = {nombre: valor for nombre, valor in VALIDO.items() if nombre != campo}
    assert cliente.post("/pedido", data=datos).status_code == 400

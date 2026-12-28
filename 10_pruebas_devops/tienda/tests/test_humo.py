from codigo_a_probar.tienda import app
from pytest import mark

cliente = app.test_client()

@mark.humo
def test_se_abre_la_pagina():
    assert cliente.get("/").status_code == 200

@mark.humo
def test_se_hace_un_pedido():
    pedido = {"texto": "Ana", "tipografia": "recta", "color": "blanco", "cantidad": 48}
    assert cliente.post("/pedido", data=pedido).status_code == 200

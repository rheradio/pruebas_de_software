from codigo_a_probar.tienda import app

cliente = app.test_client()

def test_texto_demasiado_largo():
    datos = {"texto": "A" * 31, "tipografia": "recta", "color": "negro", "cantidad": 48}
    respuesta = cliente.post("/pedido", data=datos)
    assert respuesta.status_code == 400
    assert "entre 1 y 30 caracteres" in respuesta.text

def test_presupuesto_para_un_colegio():
    assert cliente.get("/colegios/4").json == {"importe": 40, "envio": 5}

from codigo_a_probar.tienda_corregida import app
from pytest import mark
from tests.casos_acts import lee_casos, resume

cliente = app.test_client()

@mark.parametrize("caso", lee_casos("etiquetas_corregida_t3.csv"), ids=resume)
def test_pedido(caso):
    texto = "A" * caso["longitud"]
    datos = {"texto": texto} | {n: caso[n] for n in ("tipografia", "color", "cantidad")}
    respuesta = cliente.post("/pedido", data=datos | ({"icono": "on"} if caso["icono"] else {}))
    assert respuesta.status_code == 200
    assert f">{texto}</span>" in respuesta.text

def test_texto_demasiado_largo():
    datos = {"texto": "A" * 31, "tipografia": "recta", "color": "negro", "cantidad": 48}
    respuesta = cliente.post("/pedido", data=datos)
    assert respuesta.status_code == 400
    assert "entre 1 y 30 caracteres" in respuesta.text

def test_longitud_del_campo():
    assert 'maxlength="30"' in cliente.get("/").text

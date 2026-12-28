from codigo_a_probar.transportista_corregida import app
from hypothesis import given
from hypothesis.strategies import characters, text

cliente = app.test_client()

@given(text())
def test_no_se_interrumpe(cp):
    respuesta = cliente.get("/tarifas", query_string={"cp": cp})
    assert respuesta.status_code in (200, 400)

@given(text(characters(categories=["N"]), min_size=5, max_size=5))
def test_solo_cifras_del_0_al_9(cp):
    respuesta = cliente.get("/tarifas", query_string={"cp": cp})
    valido = all(cifra in "0123456789" for cifra in cp)
    assert respuesta.status_code == (200 if valido else 400)

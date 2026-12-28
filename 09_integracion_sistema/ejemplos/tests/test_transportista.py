from codigo_a_probar.transportista import app
from pytest import mark

cliente = app.test_client()

@mark.parametrize("cp, precio", [("28040", 650), ("07001", 1290), ("35001", 1590)])
def test_precio(cp, precio):
    respuesta = cliente.get("/tarifas", query_string={"cp": cp})
    assert respuesta.status_code == 200
    assert respuesta.json["precio"] == precio

@mark.parametrize("cp", ["", "2804", "280400", "28o40"])
def test_codigo_postal_no_valido(cp):
    respuesta = cliente.get("/tarifas", query_string={"cp": cp})
    assert respuesta.status_code == 400
    assert "error" in respuesta.json

import json
from pathlib import Path
from codigo_a_probar.transportista import app

CONTRATO = json.loads(Path("contrato.json").read_text(encoding="utf-8"))

def test_formato():
    respuesta = app.test_client().get("/tarifas", query_string=CONTRATO["peticion"])
    precio = respuesta.json["precio"]
    assert isinstance(precio, int)
    assert 100 <= precio <= 10000

import json
from pathlib import Path
from unittest.mock import patch
from codigo_a_probar.envio_corregida import consulta_tarifa
from codigo_a_probar.transportista import app

CONTRATO = json.loads(Path("contrato_corregido.json").read_text(encoding="utf-8"))

def test_tienda():
    with patch("codigo_a_probar.envio_corregida.requests.get") as get:
        get.return_value.json.return_value = CONTRATO["respuesta"]
        assert consulta_tarifa("28040") == 6.5
    assert get.call_args.kwargs["params"] == CONTRATO["peticion"]

def test_transportista():
    respuesta = app.test_client().get("/tarifas", query_string=CONTRATO["peticion"])
    assert respuesta.json["precio"] == CONTRATO["respuesta"]["precio"]

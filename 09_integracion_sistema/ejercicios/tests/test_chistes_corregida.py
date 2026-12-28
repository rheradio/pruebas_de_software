from unittest.mock import patch
from codigo_a_probar.chistes_corregida import chiste
from requests import Timeout

GET = "codigo_a_probar.chistes_corregida.requests.get"

def test_categoria_valida():
    with patch(GET) as get:
        get.return_value.status_code = 200
        get.return_value.json.return_value = {"value": "Un chiste"}
        assert chiste("science") == "Un chiste"

def test_categoria_no_valida():
    with patch(GET) as get:
        get.return_value.status_code = 404
        assert chiste("nada") == "No hay chistes de esa categoría"

def test_sin_respuesta():
    with patch(GET, side_effect=Timeout):
        assert chiste("science") == "Hoy no hay chistes"

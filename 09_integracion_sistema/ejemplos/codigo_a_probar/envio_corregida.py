import requests

URL = "https://transportista.example/tarifas"

def consulta_tarifa(codigo_postal):
    respuesta = requests.get(URL, params={"cp": codigo_postal}, timeout=3)
    respuesta.raise_for_status()
    return respuesta.json()["precio"] / 100

def gastos_de_envio(importe, codigo_postal):
    if importe >= 50:
        return 0
    try:
        return consulta_tarifa(codigo_postal)
    except requests.RequestException:
        return 9

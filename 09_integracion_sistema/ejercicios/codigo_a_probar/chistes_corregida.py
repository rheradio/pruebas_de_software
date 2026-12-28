import requests

URL = "https://api.chucknorris.io/jokes/random"

def chiste(categoria):
    try:
        respuesta = requests.get(URL, params={"category": categoria}, timeout=5)
        if respuesta.status_code == 404:
            return "No hay chistes de esa categoría"
        respuesta.raise_for_status()
        return respuesta.json()["value"]
    except requests.RequestException:
        return "Hoy no hay chistes"

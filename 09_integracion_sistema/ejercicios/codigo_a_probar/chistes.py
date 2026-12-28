import requests

URL = "https://api.chucknorris.io/jokes/random"

def chiste(categoria):
    respuesta = requests.get(URL, params={"category": categoria}, timeout=5)
    if respuesta.status_code == 404:
        return "No hay chistes de esa categoría"
    return respuesta.json()["value"]

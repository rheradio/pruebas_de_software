from codigo_a_probar.clasificador import entrena, lee_mensajes
from pytest import mark

modelo = entrena(lee_mensajes("mensajes_ampliados.csv"))

def clasifica(mensaje):
    return str(modelo.predict([mensaje])[0])

@mark.parametrize("ciudad", ["Bilbao", "Sevilla"])
def test_la_ciudad_no_influye(ciudad):
    mensaje = "Las etiquetas han llegado a {} y son preciosas"
    assert clasifica(mensaje.format(ciudad)) == clasifica(mensaje.format("Madrid"))

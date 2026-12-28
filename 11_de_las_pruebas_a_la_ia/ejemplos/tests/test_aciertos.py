from codigo_a_probar.clasificador import entrena, lee_mensajes
from pytest import mark

modelo = entrena(lee_mensajes("mensajes.csv"))

@mark.parametrize("fichero", ["mensajes.csv", "mensajes_nuevos.csv"])
def test_aciertos(fichero):
    for m in lee_mensajes(fichero):
        assert modelo.predict([m["mensaje"]])[0] == m["clase"], m["mensaje"]

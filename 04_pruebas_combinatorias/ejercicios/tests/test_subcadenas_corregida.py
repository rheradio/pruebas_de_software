from codigo_a_probar.subcadenas_corregida import subcadena_entre_marcas
from tests.casos_acts import lee_casos, resume
from pytest import mark

CONTENIDO = {"vacio": "", "letra": "x", "frase": "dos palabras"}
MARCAS = {"distintas": ("<", ">"), "iguales": ("*", "*")}

@mark.parametrize("caso", lee_casos("subcadenas_t2.csv"), ids=resume)
def test_subcadenas(caso):
    contenido = CONTENIDO[caso["contenido"]]
    inicio, fin = MARCAS[caso["marcas"]]
    inicio = inicio * caso["longitud_marca"]
    fin = fin * caso["longitud_marca"]
    separador = "entre" if caso["entre"] else ""
    trozos = [inicio + contenido + fin] * caso["veces"]
    cadena = separador.join(trozos)
    if caso["antes"]:
        cadena = "antes" + cadena
    if caso["despues"]:
        cadena = cadena + "después"
    assert subcadena_entre_marcas(cadena, inicio, fin) == [contenido] * caso["veces"]

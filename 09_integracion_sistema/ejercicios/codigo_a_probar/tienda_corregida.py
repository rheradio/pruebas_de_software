from codigo_a_probar.etiquetas import CAPACIDAD, crear_etiquetas
from flask import Flask, render_template, request

app = Flask(__name__)

@app.get("/")
def formulario():
    return render_template("formulario.html")

OPCIONES = {
    "tipografia": list(CAPACIDAD),
    "color": ["blanco", "negro"],
    "cantidad": ["48", "96"],
}

@app.post("/pedido")
def pedido():
    datos = request.form
    for campo, valores in OPCIONES.items():
        if datos[campo] not in valores:
            aviso = f"Valor no válido en el campo {campo}"
            return render_template("formulario.html", aviso=aviso), 400
    try:
        etiquetas = crear_etiquetas(
            datos["texto"],
            datos["tipografia"],
            datos["color"],
            "icono" in datos,
            int(datos["cantidad"]),
        )
    except ValueError as error:
        return render_template("formulario.html", aviso=error), 400
    return render_template("pedido.html", etiquetas=etiquetas, datos=datos)

from codigo_a_probar.etiquetas import crear_etiquetas
from flask import Flask, render_template, request

app = Flask(__name__)

@app.get("/")
def formulario():
    return render_template("formulario.html")

@app.post("/pedido")
def pedido():
    datos = request.form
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

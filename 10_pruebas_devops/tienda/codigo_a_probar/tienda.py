from codigo_a_probar.etiquetas import CAPACIDAD, crear_etiquetas
from codigo_a_probar.precios import gastos_de_envio, importe
from flask import Flask, render_template, request

app = Flask(__name__)
MAXIMO = max(CAPACIDAD.values())

@app.get("/")
def formulario():
    return render_template("formulario.html", maximo=MAXIMO)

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
        return render_template("formulario.html", maximo=MAXIMO, aviso=error), 400
    return render_template("pedido.html", etiquetas=etiquetas, datos=datos)

@app.get("/colegios/<int:paquetes>")
def presupuesto(paquetes):
    return {"importe": importe(paquetes), "envio": gastos_de_envio(paquetes)}

from flask import Flask, render_template, request

app = Flask(__name__)
PRECIO = {"presencial": 300, "mixta": 240, "en_linea": 180}
OPCIONES = ("manual", "certificado", "correo", "domicilio", "urgente")

@app.get("/")
def formulario():
    return render_template("matricula.html")

@app.post("/matricula")
def matricula():
    datos = request.form
    return render_template(
        "resumen.html",
        modalidad=datos["modalidad"],
        sede=datos.get("sede") or "ninguna",
        opciones=[opcion for opcion in OPCIONES if opcion in datos],
        precio=PRECIO[datos["modalidad"]],
    )

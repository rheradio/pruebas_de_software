from flask import Flask, render_template, request

app = Flask(__name__)
PRECIO = {"presencial": 300, "mixta": 240, "en_linea": 180}
OPCIONES = ("manual", "certificado", "correo", "domicilio", "urgente")

SEDES = ("Madrid", "Barcelona", "Valencia", "Sevilla")

def incumplimientos(datos):
    avisos = []
    en_linea = datos["modalidad"] == "en_linea"
    if datos["modalidad"] not in PRECIO:
        avisos.append("La modalidad no existe")
    if en_linea and datos.get("sede"):
        avisos.append("La modalidad en línea no tiene sede")
    if not en_linea and datos.get("sede") not in SEDES:
        avisos.append("Falta la sede")
    if "certificado" in datos and "correo" not in datos:
        avisos.append("El certificado se envía por correo electrónico")
    if ("domicilio" in datos or "urgente" in datos) and "manual" not in datos:
        avisos.append("El envío a domicilio es para el manual")
    return avisos

@app.get("/")
def formulario():
    return render_template("matricula_corregida.html")

@app.post("/matricula")
def matricula():
    datos = request.form
    avisos = incumplimientos(datos)
    if avisos:
        return render_template("matricula_corregida.html", avisos=avisos), 400
    return render_template(
        "resumen.html",
        modalidad=datos["modalidad"],
        sede=datos.get("sede") or "ninguna",
        opciones=[opcion for opcion in OPCIONES if opcion in datos],
        precio=PRECIO[datos["modalidad"]],
    )

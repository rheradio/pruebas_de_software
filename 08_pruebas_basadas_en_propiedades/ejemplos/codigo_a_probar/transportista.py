from flask import Flask, request

app = Flask(__name__)
ISLAS = {"07": 1290, "35": 1590, "38": 1590}

@app.get("/tarifas")
def tarifas():
    cp = request.args.get("cp", "")
    if len(cp) != 5 or not cp.isdigit():
        return {"error": "El código postal tiene cinco cifras"}, 400
    return {"precio": ISLAS.get(cp[:2], 650), "dias": 2}

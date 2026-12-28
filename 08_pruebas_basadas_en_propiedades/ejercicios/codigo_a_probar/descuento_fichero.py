import json
from pathlib import Path

DATOS = json.loads(Path(__file__).with_name("descuento.json").read_text(encoding="utf-8"))

def descuento(cantidad):
    if cantidad > DATOS["minimo"]:
        return 10
    return 0

import csv
from pathlib import Path

CARPETA = Path(__file__).parent.parent / "acts"

def convierte(valor):
    if valor in ("true", "false"):
        return valor == "true"
    return int(valor) if valor.lstrip("-").isdigit() else valor

def lee_casos(fichero):
    with open(CARPETA / fichero, encoding="utf-8") as f:
        lineas = [linea for linea in f if linea.strip() and not linea.startswith("#")]
    return [
        {nombre: convierte(valor) for nombre, valor in fila.items()}
        for fila in csv.DictReader(lineas)
    ]

def resume(caso):
    return "-".join(str(valor) for valor in caso.values())

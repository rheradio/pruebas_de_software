"""Puntuación de mutación de los juegos de los Temas 3, 4 y 6 que recorren todas las ramas."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CODIGO = Path(__file__).resolve().parents[2]
JUEGOS = [
    ("03_valores_prueba/ejemplos", "formulario_corregida",
     ["test_limites_corregida", "test_dimensiones_corregida"]),
    ("03_valores_prueba/ejercicios", "calificaciones_corregida", ["test_calificaciones_corregida"]),
    ("03_valores_prueba/ejercicios", "cuentas_corregida", ["test_cuentas_corregida"]),
    ("03_valores_prueba/ejercicios", "mcd_restas_corregida", ["test_mcd_restas_corregida"]),
    ("03_valores_prueba/ejercicios", "min_max_corregida", ["test_min_max_corregida"]),
    ("03_valores_prueba/ejercicios", "renovacion_corregida", ["test_renovacion_corregida"]),
    ("03_valores_prueba/ejercicios", "triangulos_corregida", ["test_triangulos_corregida"]),
    ("04_pruebas_combinatorias/ejercicios", "devoluciones_corregida", ["test_devoluciones_corregida"]),
    ("04_pruebas_combinatorias/ejercicios", "levenshtein", ["test_levenshtein"]),
    ("06_cobertura_codigo/ejercicios", "nota", ["test_nota"]),
    ("06_cobertura_codigo/ejercicios", "remitente", ["test_remitente_completo"]),
    ("06_cobertura_codigo/ejercicios", "remitente", ["test_remitente_comportamientos"]),
    ("06_cobertura_codigo/ejercicios", "insercion_corregida", ["test_insercion_corregida"]),
    ("06_cobertura_codigo/ejercicios", "suma_corregida", ["test_suma_corregida"]),
    ("06_cobertura_codigo/ejercicios", "triangulos", ["test_triangulos"]),
    ("06_cobertura_codigo/ejercicios", "triangulos_simplificada", ["test_triangulos_simplificada"]),
]

def analiza(proyecto, modulo, pruebas):
    """Ejecuta pytest-gremlins en una copia del proyecto y devuelve los datos de su informe."""
    with tempfile.TemporaryDirectory() as carpeta:
        copia = Path(carpeta) / "proyecto"
        shutil.copytree(CODIGO / proyecto, copia)
        comando = [sys.executable, "-m", "pytest", *[f"tests/{prueba}.py" for prueba in pruebas],
                 "--gremlins", f"--gremlin-targets=codigo_a_probar/{modulo}.py",
                 "--gremlin-report=json", "--gremlin-parallel"]
        subprocess.run(comando, cwd=copia, capture_output=True)
        informe = (copia / "coverage/gremlins/gremlins.json").read_text(encoding="utf-8")
        return json.loads(informe)["summary"]

if __name__ == "__main__":
    total = detectados = 0
    for proyecto, modulo, pruebas in JUEGOS:
        datos = analiza(proyecto, modulo, pruebas)
        n = datos["zapped"] + datos["timeout"]
        total, detectados = total + datos["total"], detectados + n
        print(f"{pruebas[0]:32} {n:3} de {datos['total']:3}")
    print(f"{'Total':32} {detectados:3} de {total:3}")

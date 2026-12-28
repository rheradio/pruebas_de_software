from pathlib import Path

PRUEBAS = [(20, False, 5), (20, True, 9), (60, True, 0)]
CAMBIOS = [("+ 4", "- 4"), (">= 50", "> 50"), (">= 50", "< 50"),
           (">= 50", ">= 49"), (">= 50", ">= 51"), ("return gastos", "return None")]

def detecta(funcion):
    return any(funcion(importe, islas) != esperado for importe, islas, esperado in PRUEBAS)

programa = Path("codigo_a_probar/envio.py").read_text(encoding="utf-8")
for antes, despues in CAMBIOS:
    mutante = {}
    exec(programa.replace(antes, despues), mutante)
    resultado = "detectado" if detecta(mutante["gastos_de_envio"]) else "superviviente"
    print(f"{antes} -> {despues}: {resultado}")

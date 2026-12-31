# Tema 1. Fundamentos de las pruebas de software

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 1.1 | Función que decide si un año es bisiesto. También falla con 1900. | [`codigo_a_probar/fechas.py`](ejemplos/codigo_a_probar/fechas.py) |
| 1.2 | Prueba de la función con tres años. | [`probar_bisiestos.py`](ejemplos/probar_bisiestos.py) |
| 1.3 | Comparación con la función de Python, que actúa como oráculo. | [`comparar_bisiestos.py`](ejemplos/comparar_bisiestos.py) |

El programa [`probar_bisiestos.py`](ejemplos/probar_bisiestos.py) corresponde a la Sección 1.2. Prueba `es_bisiesto` con tres años, sin utilizar ninguna librería. Se ejecuta con `python probar_bisiestos.py`.

El programa [`comparar_bisiestos.py`](ejemplos/comparar_bisiestos.py) corresponde a la Sección 1.6. Compara `es_bisiesto` con la biblioteca de Python. Se ejecuta con `python comparar_bisiestos.py`. La versión corregida está en `codigo_a_probar/fechas_corregida.py`.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 1.1. Un envío a Tenerife | [`codigo_a_probar/envios.py`](ejercicios/codigo_a_probar/envios.py)<br>[`codigo_a_probar/envios_corregida.py`](ejercicios/codigo_a_probar/envios_corregida.py) | – |
| 1.2. El defecto que se esconde | [`codigo_a_probar/fechas_a_medias.py`](ejercicios/codigo_a_probar/fechas_a_medias.py) | – |
| 1.9. Lo que falta en el código | [`codigo_a_probar/museo.py`](ejercicios/codigo_a_probar/museo.py)<br>[`codigo_a_probar/museo_corregida.py`](ejercicios/codigo_a_probar/museo_corregida.py) | – |
| 1.10. ¿En qué día cae? | [`codigo_a_probar/calendario.py`](ejercicios/codigo_a_probar/calendario.py)<br>[`codigo_a_probar/calendario_corregida.py`](ejercicios/codigo_a_probar/calendario_corregida.py)<br>[`recorrer_fechas.py`](ejercicios/recorrer_fechas.py) (la pista del enunciado)<br>[`comparar_dias.py`](ejercicios/comparar_dias.py) | – |

## Notas

- Este tema todavía no utiliza pytest. Los programas se ejecutan con `python`, desde la carpeta `ejemplos` o `ejercicios`.

# Tema 6. Cobertura del código

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 6.1 | Función que calcula los gastos de envío. Contiene un defecto. | [`codigo_a_probar/envio.py`](ejemplos/codigo_a_probar/envio.py) |
| 6.2 | Gastos de envío con la nueva regla. Contiene un defecto. | [`codigo_a_probar/envio_socios.py`](ejemplos/codigo_a_probar/envio_socios.py) |
| 6.3 | Condiciones cuya influencia demuestra un juego de pruebas. | [`mcdc.py`](ejemplos/mcdc.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_envio.py`](ejemplos/tests/test_envio.py) | 2 superadas | No se ejecuta la línea del recargo: la cobertura es del 82 % |
| [`test_envio_grafos.py`](ejemplos/tests/test_envio_grafos.py) | 3 superadas, 1 fallida | Los pedidos de los tres grafos de flujo. Solo el de 20 € a las islas descubre el defecto |
| [`test_envio_corregida.py`](ejemplos/tests/test_envio_corregida.py) | 4 superadas | Los mismos pedidos, con la versión corregida |
| [`test_envio_socios.py`](ejemplos/tests/test_envio_socios.py) | 3 superadas | Tienen un 100 % de cobertura de sentencias y de decisiones, pero no descubren el defecto |
| [`test_envio_socios_mcdc.py`](ejemplos/tests/test_envio_socios_mcdc.py) | 2 superadas, 2 fallidas | Las cuatro filas que exige MC/DC descubren el defecto |
| [`test_envio_socios_mcdc_corregida.py`](ejemplos/tests/test_envio_socios_mcdc_corregida.py) | 4 superadas | Las mismas filas, con la versión corregida |
| [`test_socios_unittest.py`](ejemplos/tests/test_socios_unittest.py) | 1 superada | Las pruebas de `test_envio_socios.py`, escritas con unittest para pymcdc |

El programa [`criterios.py`](ejemplos/criterios.py) corresponde a la Sección 6.4. Muestra la tabla de verdad, los pares de independencia y los juegos mínimos de una decisión, que se escribe en la función `decision`.

El programa [`erroneas.py`](ejemplos/erroneas.py) corresponde a la Sección 6.4.2. Cuenta cuántas decisiones erróneas descubre cada juego.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 6.1. Una práctica entregada con retraso | [`codigo_a_probar/nota.py`](ejercicios/codigo_a_probar/nota.py) | [`test_nota.py`](ejercicios/tests/test_nota.py): 2 superadas (recorren todas las ramas) |
| 6.2. Leer un informe de cobertura | [`codigo_a_probar/remitente.py`](ejercicios/codigo_a_probar/remitente.py) | [`test_remitente.py`](ejercicios/tests/test_remitente.py): 2 superadas (las del enunciado, con una cobertura del 67 %)<br>[`test_remitente_completo.py`](ejercicios/tests/test_remitente_completo.py): 2 superadas (llegan al 100 %, pero comprueban muy poco)<br>[`test_remitente_comportamientos.py`](ejercicios/tests/test_remitente_comportamientos.py): 5 superadas (una prueba para cada comportamiento) |
| 6.3. Decisiones que se confunden | [`confusion.py`](ejercicios/confusion.py) | – |
| 6.5. Ordenación por inserción | [`codigo_a_probar/insercion.py`](ejercicios/codigo_a_probar/insercion.py)<br>[`codigo_a_probar/insercion_corregida.py`](ejercicios/codigo_a_probar/insercion_corregida.py) | [`test_insercion.py`](ejercicios/tests/test_insercion.py): 2 superadas (las del enunciado)<br>[`test_insercion_mcdc.py`](ejercicios/tests/test_insercion_mcdc.py): 2 superadas, 1 fallida (con la fila FT, la lista no queda ordenada)<br>[`test_insercion_corregida.py`](ejercicios/tests/test_insercion_corregida.py): 3 superadas (versión corregida) |
| 6.6. Mínimo y máximo, de dos en dos (II) | [`codigo_a_probar/min_max.py`](ejercicios/codigo_a_probar/min_max.py)<br>[`codigo_a_probar/min_max_corregida.py`](ejercicios/codigo_a_probar/min_max_corregida.py) | [`test_min_max.py`](ejercicios/tests/test_min_max.py): 2 superadas (recorren todas las ramas)<br>[`test_min_max_bucle.py`](ejercicios/tests/test_min_max_bucle.py): 4 superadas, 1 fallida (la longitud par descubre el defecto)<br>[`test_min_max_corregida.py`](ejercicios/tests/test_min_max_corregida.py): 5 superadas (versión corregida) |
| 6.7. Suma de dos listas de dígitos | [`codigo_a_probar/suma.py`](ejercicios/codigo_a_probar/suma.py)<br>[`codigo_a_probar/suma_corregida.py`](ejercicios/codigo_a_probar/suma_corregida.py) | [`test_suma.py`](ejercicios/tests/test_suma.py): 2 superadas (las del enunciado)<br>[`test_suma_llevada.py`](ejercicios/tests/test_suma_llevada.py): 6 superadas, 1 fallida (se pierde la última llevada)<br>[`test_suma_corregida.py`](ejercicios/tests/test_suma_corregida.py): 7 superadas (versión corregida) |
| 6.8. Condiciones que sobran | [`codigo_a_probar/triangulos.py`](ejercicios/codigo_a_probar/triangulos.py)<br>[`codigo_a_probar/triangulos_simplificada.py`](ejercicios/codigo_a_probar/triangulos_simplificada.py) | [`test_triangulos.py`](ejercicios/tests/test_triangulos.py): 4 superadas (seis condiciones)<br>[`test_triangulos_simplificada.py`](ejercicios/tests/test_triangulos_simplificada.py): 4 superadas (tres condiciones) |
| 6.9. La misma función, escrita de otro modo | [`codigo_a_probar/envio_anidado.py`](ejercicios/codigo_a_probar/envio_anidado.py)<br>[`codigo_a_probar/envio_anidado_corregida.py`](ejercicios/codigo_a_probar/envio_anidado_corregida.py) | [`test_envio_anidado.py`](ejercicios/tests/test_envio_anidado.py): 3 superadas (las tres pruebas de la tienda)<br>[`test_envio_anidado_rama.py`](ejercicios/tests/test_envio_anidado_rama.py): 3 superadas, 1 fallida (la rama que faltaba descubre el defecto)<br>[`test_envio_anidado_corregida.py`](ejercicios/tests/test_envio_anidado_corregida.py): 4 superadas (versión corregida) |

## Notas

- Los programas que no son pruebas se ejecutan con `python`, desde la carpeta `ejemplos` o `ejercicios`. Por ejemplo, `python criterios.py`.
- Para medir la cobertura de un programa, se añaden tres opciones a `pytest`. Por ejemplo, `pytest tests/test_envio.py --cov=codigo_a_probar.envio --cov-branch --cov-report=term-missing`.
- Las decisiones del Ejercicio 6.4 se comprueban con `ejemplos/criterios.py`.
- pymcdc guarda junto al programa un fichero con la extensión `.mdc`, que se puede borrar.

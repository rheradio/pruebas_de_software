# Tema 3. Valores de prueba

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 3.1 | Función que decide si se admite el texto de una etiqueta. Contiene un defecto. | [`codigo_a_probar/formulario.py`](ejemplos/codigo_a_probar/formulario.py) |
| 3.2 | Pruebas con los valores límite de la longitud. | [`tests/test_limites.py`](ejemplos/tests/test_limites.py) |
| 3.3 | Pruebas de tres dimensiones secundarias. | [`tests/test_dimensiones.py`](ejemplos/tests/test_dimensiones.py) |
| 3.4 | Versión que supera las pruebas de las dos secciones. | [`codigo_a_probar/formulario_corregida.py`](ejemplos/codigo_a_probar/formulario_corregida.py) |
| 3.5 | Una prueba por cada regla de la tabla de decisión. | [`tests/test_envio_socios.py`](ejemplos/tests/test_envio_socios.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_limites.py`](ejemplos/tests/test_limites.py) | 6 superadas, 2 fallidas | Los valores límite descubren que falta el signo `=` |
| [`test_limites_corregida.py`](ejemplos/tests/test_limites_corregida.py) | 8 superadas | Los mismos casos, con la versión corregida |
| [`test_dimensiones.py`](ejemplos/tests/test_dimensiones.py) | 1 superada, 2 fallidas | Tildes guardadas por separado y textos que solo contienen espacios |
| [`test_dimensiones_corregida.py`](ejemplos/tests/test_dimensiones_corregida.py) | 3 superadas | Los mismos casos, con la versión corregida |
| [`test_envio_socios.py`](ejemplos/tests/test_envio_socios.py) | 2 superadas, 2 fallidas | Dos reglas de la tabla de decisión no se cumplen |
| [`test_envio_socios_corregida.py`](ejemplos/tests/test_envio_socios_corregida.py) | 4 superadas | Las mismas reglas, con la versión corregida |

El programa [`codigo_a_probar/formulario_limites.py`](ejemplos/codigo_a_probar/formulario_limites.py) corresponde a la Sección 3.4. Es la función del primer listado, con `<=` en lugar de `<`.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 3.1. La maleta de 23.0 kilos | [`codigo_a_probar/maletas.py`](ejercicios/codigo_a_probar/maletas.py)<br>[`codigo_a_probar/maletas_corregida.py`](ejercicios/codigo_a_probar/maletas_corregida.py) | [`test_maletas.py`](ejercicios/tests/test_maletas.py): 7 superadas, 1 fallida (dos maletas que marcan 23.0 en la báscula pagan distinto)<br>[`test_maletas_corregida.py`](ejercicios/tests/test_maletas_corregida.py): 8 superadas (versión corregida) |
| 3.3. Las notas de un examen | [`codigo_a_probar/calificaciones.py`](ejercicios/codigo_a_probar/calificaciones.py)<br>[`codigo_a_probar/calificaciones_corregida.py`](ejercicios/codigo_a_probar/calificaciones_corregida.py) | [`test_calificaciones.py`](ejercicios/tests/test_calificaciones.py): 9 superadas, 1 fallida (la nota 9 se califica como notable)<br>[`test_calificaciones_corregida.py`](ejercicios/tests/test_calificaciones_corregida.py): 10 superadas (versión corregida) |
| 3.6. Dos rechazos en una prueba | [`codigo_a_probar/cuentas.py`](ejercicios/codigo_a_probar/cuentas.py)<br>[`codigo_a_probar/cuentas_corregida.py`](ejercicios/codigo_a_probar/cuentas_corregida.py) | [`test_cuentas_dos_rechazos.py`](ejercicios/tests/test_cuentas_dos_rechazos.py): 1 superada (la prueba del enunciado, que no descubre nada)<br>[`test_cuentas.py`](ejercicios/tests/test_cuentas.py): 4 superadas, 1 fallida (el programa acepta cualquier clave)<br>[`test_cuentas_corregida.py`](ejercicios/tests/test_cuentas_corregida.py): 5 superadas (versión corregida) |
| 3.7. Un año después | [`codigo_a_probar/renovacion.py`](ejercicios/codigo_a_probar/renovacion.py)<br>[`codigo_a_probar/renovacion_corregida.py`](ejercicios/codigo_a_probar/renovacion_corregida.py) | [`test_renovacion.py`](ejercicios/tests/test_renovacion.py): 4 superadas, 1 fallida (`ValueError` con el 29 de febrero)<br>[`test_renovacion_corregida.py`](ejercicios/tests/test_renovacion_corregida.py): 5 superadas (versión corregida) |
| 3.8. Clasificar triángulos | [`codigo_a_probar/triangulos.py`](ejercicios/codigo_a_probar/triangulos.py)<br>[`codigo_a_probar/triangulos_corregida.py`](ejercicios/codigo_a_probar/triangulos_corregida.py) | [`test_triangulos.py`](ejercicios/tests/test_triangulos.py): 10 superadas, 1 fallida (no reconoce el isósceles de lados 3, 4 y 3)<br>[`test_triangulos_corregida.py`](ejercicios/tests/test_triangulos_corregida.py): 11 superadas (versión corregida) |
| 3.9. Restar hasta llegar a cero | [`codigo_a_probar/mcd_restas.py`](ejercicios/codigo_a_probar/mcd_restas.py)<br>[`codigo_a_probar/mcd_restas_corregida.py`](ejercicios/codigo_a_probar/mcd_restas_corregida.py) | [`test_mcd_restas.py`](ejercicios/tests/test_mcd_restas.py): 5 superadas, 1 fallida (bucle infinito si el primer número es cero)<br>[`test_mcd_restas_corregida.py`](ejercicios/tests/test_mcd_restas_corregida.py): 6 superadas (versión corregida) |
| 3.10. Mínimo y máximo, de dos en dos | [`codigo_a_probar/min_max.py`](ejercicios/codigo_a_probar/min_max.py)<br>[`codigo_a_probar/min_max_corregida.py`](ejercicios/codigo_a_probar/min_max_corregida.py) | [`test_min_max.py`](ejercicios/tests/test_min_max.py): 6 superadas, 4 fallidas (no examina el último elemento si el número de elementos es par)<br>[`test_min_max_corregida.py`](ejercicios/tests/test_min_max_corregida.py): 10 superadas (versión corregida) |

## Notas

- `test_mcd_restas.py` contiene a propósito un bucle infinito, que pytest-timeout interrumpe al cabo de un segundo. En Windows se detiene toda la ejecución. Para ejecutar las demás pruebas, escriba `pytest -k "not mcd_restas"`.

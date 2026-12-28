# Tema 2. Pruebas de unidades con pytest

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 2.1 | Función que corrige las mayúsculas y los espacios de un nombre. | [`codigo_a_probar/textos.py`](ejemplos/codigo_a_probar/textos.py) |
| 2.2 | Dos pruebas de `nombre_propio`. | [`tests/test_textos.py`](ejemplos/tests/test_textos.py) |
| 2.3 | Comparación exacta y aproximada de números reales. | [`tests/test_importes.py`](ejemplos/tests/test_importes.py) |
| 2.4 | Prueba de que un texto en blanco produce una excepción. | [`tests/test_textos_vacio.py`](ejemplos/tests/test_textos_vacio.py) |
| 2.5 | Una prueba con seis casos. | [`tests/test_textos_casos.py`](ejemplos/tests/test_textos_casos.py) |
| 2.6 | Versión corregida, que respeta las partículas. | [`codigo_a_probar/textos_corregida.py`](ejemplos/codigo_a_probar/textos_corregida.py) |
| 2.7 | Funciones que leen los pedidos de un fichero y suman las etiquetas. | [`codigo_a_probar/pedidos.py`](ejemplos/codigo_a_probar/pedidos.py) |
| 2.8 | Dos pruebas que utilizan la misma fixture. | [`tests/test_pedidos.py`](ejemplos/tests/test_pedidos.py) |
| 2.9 | Función que extrae los fragmentos situados entre dos marcas. | [`codigo_a_probar/subcadenas.py`](ejemplos/codigo_a_probar/subcadenas.py) |
| 2.10 | Dos pruebas, la segunda con un tiempo máximo de un segundo. | [`tests/test_subcadenas.py`](ejemplos/tests/test_subcadenas.py) |
| 2.11 | Función con una precondición y una poscondición. | [`codigo_a_probar/descuentos.py`](ejemplos/codigo_a_probar/descuentos.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_textos.py`](ejemplos/tests/test_textos.py) | 1 superada, 1 fallida | Primeras pruebas; una descubre el defecto de las partículas |
| [`test_textos_vacio.py`](ejemplos/tests/test_textos_vacio.py) | 1 superada | Comprobación de una excepción |
| [`test_textos_casos.py`](ejemplos/tests/test_textos_casos.py) | 4 superadas, 2 fallidas | Seis casos con `@mark.parametrize`; fallan los dos que contienen partículas |
| [`test_textos_corregida.py`](ejemplos/tests/test_textos_corregida.py) | 6 superadas | Los mismos casos, con la versión corregida |
| [`test_importes.py`](ejemplos/tests/test_importes.py) | 1 superada, 1 fallida | Números reales: `==` falla y `approx`, no |
| [`test_pedidos.py`](ejemplos/tests/test_pedidos.py) | 2 superadas | Dos pruebas que comparten una fixture |
| [`test_subcadenas.py`](ejemplos/tests/test_subcadenas.py) | 1 superada, 1 fallida | Un bucle infinito, interrumpido por pytest-timeout |
| [`test_subcadenas_corregida.py`](ejemplos/tests/test_subcadenas_corregida.py) | 2 superadas | La versión que admite marcas vacías |
| [`test_descuentos.py`](ejemplos/tests/test_descuentos.py) | 2 superadas | Función con una precondición y una poscondición |
| [`test_precios.py`](ejemplos/tests/test_precios.py) | 3 superadas | Pruebas escritas antes que el código (TDD) |

El programa [`codigo_a_probar/precios.py`](ejemplos/codigo_a_probar/precios.py) corresponde a la Sección 2.9. Es el código final de la figura que muestra las tres vueltas de TDD.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 2.2. Leer un informe | [`codigo_a_probar/iniciales.py`](ejercicios/codigo_a_probar/iniciales.py)<br>[`codigo_a_probar/iniciales_corregida.py`](ejercicios/codigo_a_probar/iniciales_corregida.py) | [`test_iniciales.py`](ejercicios/tests/test_iniciales.py): 2 superadas, 1 fallida (`IndexError` con dos espacios seguidos) |
| 2.3. Pruebas que no prueban nada | [`codigo_a_probar/textos.py`](ejercicios/codigo_a_probar/textos.py) | [`test_inutiles.py`](ejercicios/tests/test_inutiles.py): 3 superadas (solo se ejecutan tres, y ninguna comprueba el resultado) |
| 2.4. ¿Cuántos años fallan? | [`codigo_a_probar/fechas.py`](ejercicios/codigo_a_probar/fechas.py)<br>[`codigo_a_probar/fechas_corregida.py`](ejercicios/codigo_a_probar/fechas_corregida.py) | [`test_fechas_bucle.py`](ejercicios/tests/test_fechas_bucle.py): 1 fallida (el bucle del enunciado, que se detiene en 1900)<br>[`test_fechas.py`](ejercicios/tests/test_fechas.py): 4 superadas, 4 fallidas (fallan los cuatro años que son múltiplos de 100 y no de 400)<br>[`test_fechas_corregida.py`](ejercicios/tests/test_fechas_corregida.py): 8 superadas (versión corregida) |
| 2.5. Fragmentos entre marcas | [`codigo_a_probar/subcadenas.py`](ejercicios/codigo_a_probar/subcadenas.py) | [`test_subcadenas.py`](ejercicios/tests/test_subcadenas.py): 9 superadas |
| 2.6. La línea en blanco | [`codigo_a_probar/pedidos.py`](ejercicios/codigo_a_probar/pedidos.py)<br>[`codigo_a_probar/pedidos_corregida.py`](ejercicios/codigo_a_probar/pedidos_corregida.py) | [`test_pedidos.py`](ejercicios/tests/test_pedidos.py): 2 superadas, 1 fallida (`ValueError` con la línea en blanco)<br>[`test_pedidos_corregida.py`](ejercicios/tests/test_pedidos_corregida.py): 3 superadas (versión corregida) |
| 2.7. Pruebas que dependen unas de otras | [`codigo_a_probar/pedidos.py`](ejercicios/codigo_a_probar/pedidos.py) | [`test_pedidos_dependientes.py`](ejercicios/tests/test_pedidos_dependientes.py): 2 superadas (la primera vez; después fallan las dos, hasta que se borra `pedidos.csv`)<br>[`test_pedidos_independientes.py`](ejercicios/tests/test_pedidos_independientes.py): 2 superadas (solución) |
| 2.8. Asientos de menos | [`codigo_a_probar/reservas.py`](ejercicios/codigo_a_probar/reservas.py)<br>[`codigo_a_probar/reservas_corregida.py`](ejercicios/codigo_a_probar/reservas_corregida.py) | [`test_reservas.py`](ejercicios/tests/test_reservas.py): 2 superadas, 2 fallidas (se pueden reservar 0 asientos, o -2)<br>[`test_reservas_corregida.py`](ejercicios/tests/test_reservas_corregida.py): 4 superadas (versión corregida) |
| 2.9. Repartir la cuenta | [`codigo_a_probar/reparto.py`](ejercicios/codigo_a_probar/reparto.py)<br>[`codigo_a_probar/reparto_corregida.py`](ejercicios/codigo_a_probar/reparto_corregida.py) | [`test_reparto_corregida.py`](ejercicios/tests/test_reparto_corregida.py): 2 superadas |
| 2.10. Rojo, verde, mejora | [`codigo_a_probar/aparcamiento.py`](ejercicios/codigo_a_probar/aparcamiento.py) | [`test_aparcamiento.py`](ejercicios/tests/test_aparcamiento.py): 4 superadas |

## Notas

- `test_subcadenas.py` contiene a propósito un bucle infinito. En Linux y macOS falla solo esa prueba; en Windows, pytest-timeout detiene toda la ejecución. Para ejecutar las demás, añada `--deselect tests/test_subcadenas.py::test_marca_vacia`.

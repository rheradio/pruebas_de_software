# Tema 11. Relación entre las pruebas de software y la IA generativa

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 11.1 | Función que comprueba si un texto cabe en una etiqueta. | [`codigo_a_probar/textos.py`](ejemplos/codigo_a_probar/textos.py) |
| 11.2 | Las pruebas que acompañan a la función. | [`tests/test_textos_asistente.py`](ejemplos/tests/test_textos_asistente.py) |
| 11.3 | Pruebas escritas a partir de las reglas, sin leer la función. | [`tests/test_textos.py`](ejemplos/tests/test_textos.py) |
| 11.4 | Modelo que distingue las quejas de los elogios. | [`codigo_a_probar/clasificador.py`](ejemplos/codigo_a_probar/clasificador.py) |
| 11.5 | Prueba metamórfica: cambiar la ciudad no debe cambiar la respuesta. | [`tests/test_clasificador.py`](ejemplos/tests/test_clasificador.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_textos_asistente.py`](ejemplos/tests/test_textos_asistente.py) | 10 superadas | Las pruebas del asistente copian el defecto de la función y, por ese motivo, se superan |
| [`test_textos.py`](ejemplos/tests/test_textos.py) | 3 superadas, 1 fallida | Las pruebas escritas a partir de las reglas descubren el defecto |
| [`test_textos_corregida.py`](ejemplos/tests/test_textos_corregida.py) | 4 superadas | Las mismas pruebas, con la función corregida |
| [`test_textos_asistente_corregida.py`](ejemplos/tests/test_textos_asistente_corregida.py) | 9 superadas, 1 fallida | Con la función corregida, falla la prueba que había copiado el defecto |
| [`test_aciertos.py`](ejemplos/tests/test_aciertos.py) | 2 superadas | El modelo acierta con los doce mensajes que conoce y con otros seis |
| [`test_clasificador.py`](ejemplos/tests/test_clasificador.py) | 1 superada, 1 fallida | La respuesta cambia al sustituir Madrid por Sevilla |
| [`test_clasificador_ampliado.py`](ejemplos/tests/test_clasificador_ampliado.py) | 2 superadas | La misma prueba, después de añadir dos elogios de Sevilla |

El programa [`medir_mensajes.py`](ejemplos/medir_mensajes.py) corresponde a la Sección 11.6. Calcula qué parejas de ciudad y clase contienen los mensajes de entrenamiento, con las funciones de `ejemplos/combinaciones.py`, que son las del Tema 5.

## Notas

- Las funciones y las pruebas que el libro atribuye a un asistente se han preparado para ilustrar los problemas que se explican. No son la respuesta literal de ningún modelo.
- `mensajes.csv` contiene los doce mensajes con los que se entrena el modelo; `mensajes_nuevos.csv`, los seis que no conoce, y `mensajes_ampliados.csv`, los doce primeros y dos elogios de Sevilla.
- `medir_mensajes.py` se ejecuta desde la carpeta `ejemplos`, con `python medir_mensajes.py`.

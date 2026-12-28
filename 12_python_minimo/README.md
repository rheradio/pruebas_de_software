# Apéndice B. El Python que necesita para entender este libro

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Lugar | Contenido | Fichero |
|---|---|---|
| Figura B.1 | Una función en Python y en Java | [`codigo_a_probar/etiquetas.py`](ejemplos/codigo_a_probar/etiquetas.py)<br>[`java/Etiquetas.java`](ejemplos/java/Etiquetas.java)<br>[`tests/test_etiquetas.py`](ejemplos/tests/test_etiquetas.py) |
| Listado B.1 | Números y condiciones | [`tests/test_valores.py`](ejemplos/tests/test_valores.py) |
| Listado B.2 | Cadenas, formatos y segmentos | [`tests/test_cadenas.py`](ejemplos/tests/test_cadenas.py) |
| Listado B.3 | Listas, tuplas, diccionarios y conjuntos | [`tests/test_colecciones.py`](ejemplos/tests/test_colecciones.py) |
| Listado B.4 | Comprensiones | [`tests/test_bucles.py`](ejemplos/tests/test_bucles.py) |
| Listado B.5 | Formas de pasar los argumentos | [`tests/test_funciones.py`](ejemplos/tests/test_funciones.py) |
| Listado B.6 | Captura de una excepción, y escritura y lectura de un fichero | [`tests/test_excepciones.py`](ejemplos/tests/test_excepciones.py) |
| Listado B.7 | Una clase y su prueba | [`tests/test_pedido.py`](ejemplos/tests/test_pedido.py) |
| Figura B.3 | Dos nombres para la misma lista | [`tests/test_dos_nombres.py`](ejemplos/tests/test_dos_nombres.py) |
| Figura B.4 | Un bucle y la comprensión equivalente | [`tests/test_comprension.py`](ejemplos/tests/test_comprension.py) |
| Sección B.6 | Un valor por defecto que cambia, y su solución | [`tests/test_valor_por_defecto.py`](ejemplos/tests/test_valor_por_defecto.py) |
| Sección B.9 | Fechas, rutas y combinaciones con la biblioteca de Python | [`tests/test_biblioteca.py`](ejemplos/tests/test_biblioteca.py) |

Al ejecutar `pytest` se superan las 19 pruebas. Para aprender, cambie un valor, prediga qué ocurrirá y compruébelo.

El programa de Java se ejecuta desde la carpeta `ejemplos` con `java java/Etiquetas.java`, y escribe el valor 1.

## Ejercicio

El fichero [`tests/test_huecos.py`](ejercicios/tests/test_huecos.py) contiene las doce expresiones de la Tabla B.5, con un hueco (`___`) en el lugar de cada valor. Sustituya los huecos por sus respuestas y ejecute `pytest tests/test_huecos.py`. Hasta entonces, fallan las doce pruebas.

Las respuestas están en [`tests/test_huecos_resuelto.py`](ejercicios/tests/test_huecos_resuelto.py) (12 superadas).

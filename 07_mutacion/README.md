# Tema 7. Pruebas de mutación

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 7.1 | Función que calcula los gastos de envío. | [`codigo_a_probar/envio.py`](ejemplos/codigo_a_probar/envio.py) |
| 7.2 | Una herramienta de mutación mínima. | [`mutar_a_mano.py`](ejemplos/mutar_a_mano.py) |
| 7.3 | Precio más alto de un carrito. | [`codigo_a_probar/mas_caro.py`](ejemplos/codigo_a_probar/mas_caro.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_envio.py`](ejemplos/tests/test_envio.py) | 3 superadas | Recorren todas las ramas, pero solo detectan 3 de los 6 mutantes |
| [`test_envio_limites.py`](ejemplos/tests/test_envio_limites.py) | 5 superadas | Con los dos valores límite se detectan los 6 |
| [`test_fechas.py`](ejemplos/tests/test_fechas.py) | 2 superadas | Detectan los 5 mutantes de un programa que se equivoca con años como 1900 |
| [`test_mas_caro.py`](ejemplos/tests/test_mas_caro.py) | 1 superada | El mutante equivalente está marcado en el programa |
| [`test_socios.py`](ejemplos/tests/test_socios.py) | 3 superadas | Las tres pruebas de la tienda: 5 de 9 mutantes |
| [`test_socios_mcdc.py`](ejemplos/tests/test_socios_mcdc.py) | 4 superadas | MC/DC, con importes de 20 € y 60 €: 6 de 9 mutantes |
| [`test_socios_mcdc_limites.py`](ejemplos/tests/test_socios_mcdc_limites.py) | 4 superadas | MC/DC, con importes de 49.99 € y 50 €: 9 de 9 mutantes |

El programa [`puntuaciones.py`](ejemplos/puntuaciones.py) corresponde a la Sección 7.6. Calcula la puntuación de los dieciséis juegos de los Temas 3, 4 y 6. Tarda alrededor de un minuto.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 7.2. Comprobaciones débiles | [`codigo_a_probar/envio.py`](ejercicios/codigo_a_probar/envio.py) | [`test_envio_sin_assert.py`](ejercicios/tests/test_envio_sin_assert.py): 3 superadas (0 de 6 mutantes)<br>[`test_envio_no_es_none.py`](ejercicios/tests/test_envio_no_es_none.py): 3 superadas (1 de 6)<br>[`test_envio_valores_posibles.py`](ejercicios/tests/test_envio_valores_posibles.py): 3 superadas (2 de 6) |
| 7.3. El algoritmo de Euclides | [`codigo_a_probar/mcd.py`](ejercicios/codigo_a_probar/mcd.py) | [`test_mcd.py`](ejercicios/tests/test_mcd.py): 2 superadas (las del enunciado)<br>[`test_mcd_completa.py`](ejercicios/tests/test_mcd_completa.py): 3 superadas (con la prueba que faltaba y un tiempo máximo) |
| 7.4. La práctica con retraso, otra vez | [`codigo_a_probar/nota.py`](ejercicios/codigo_a_probar/nota.py) | [`test_nota.py`](ejercicios/tests/test_nota.py): 2 superadas (las del enunciado: 7 de 9 mutantes)<br>[`test_nota_completa.py`](ejercicios/tests/test_nota_completa.py): 3 superadas (con la prueba que faltaba: 8 de 9; el otro es equivalente) |
| 7.5. Descuento por cantidad | [`codigo_a_probar/descuento.py`](ejercicios/codigo_a_probar/descuento.py)<br>[`codigo_a_probar/descuento_simplificada.py`](ejercicios/codigo_a_probar/descuento_simplificada.py) | [`test_descuento.py`](ejercicios/tests/test_descuento.py): 4 superadas (15 de 16 mutantes; el otro es equivalente)<br>[`test_descuento_simplificada.py`](ejercicios/tests/test_descuento_simplificada.py): 4 superadas (sin la condición que sobra, 11 de 11) |
| 7.6. Dos defectos que se compensan | [`codigo_a_probar/media.py`](ejercicios/codigo_a_probar/media.py)<br>[`codigo_a_probar/media_dos_cambios.py`](ejercicios/codigo_a_probar/media_dos_cambios.py) | [`test_media.py`](ejercicios/tests/test_media.py): 1 superada (detecta los dos defectos por separado)<br>[`test_media_dos_cambios.py`](ejercicios/tests/test_media_dos_cambios.py): 1 superada, 1 fallida (con los dos cambios a la vez, la primera prueba se supera y la segunda los descubre) |
| 7.7. Los mutantes de una decisión | [`mutantes_decision.py`](ejercicios/mutantes_decision.py) | – |
| 7.8. Mutar el control de acceso | [`codigo_a_probar/acceso.py`](ejercicios/codigo_a_probar/acceso.py)<br>[`acts/acceso_denegado.txt`](ejercicios/acts/acceso_denegado.txt)<br>[`acts/acceso_denegado_t3.csv`](ejercicios/acts/acceso_denegado_t3.csv) | [`test_permitido.py`](ejercicios/tests/test_permitido.py): 5 superadas (10 de 15 mutantes)<br>[`test_denegado.py`](ejercicios/tests/test_denegado.py): 52 superadas (8 de 15)<br>[`test_denegado_estricto.py`](ejercicios/tests/test_denegado_estricto.py): 52 superadas (9 de 15; con las que permiten la entrada, los 15) |
| 7.10. Las pruebas de la suma | [`codigo_a_probar/suma.py`](ejercicios/codigo_a_probar/suma.py) | [`test_suma.py`](ejercicios/tests/test_suma.py): 7 superadas (las del Tema 6: 27 de 30 mutantes)<br>[`test_suma_completa.py`](ejercicios/tests/test_suma_completa.py): 8 superadas (con una prueba más, los 30) |

## Notas

- Para analizar un programa con pytest-gremlins se indican las pruebas y el módulo. Por ejemplo, `pytest tests/test_envio.py --gremlins --gremlin-targets=codigo_a_probar/envio.py`. Con `--gremlin-report=html` se obtiene, además, un informe en `coverage/gremlins/index.html`.
- Sin la opción `--gremlins`, las pruebas se ejecutan como en los demás temas.
- Los programas que no son pruebas se ejecutan con `python`, desde la carpeta `ejemplos` o `ejercicios`. Por ejemplo, `python mutar_a_mano.py`.

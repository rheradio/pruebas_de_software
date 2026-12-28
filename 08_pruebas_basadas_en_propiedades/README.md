# Tema 8. Pruebas basadas en propiedades

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 8.1 | Implementación del algoritmo de ordenación de listas `quicksort`. | [`codigo_a_probar/quicksort.py`](ejemplos/codigo_a_probar/quicksort.py) |
| 8.2 | Pruebas para el Listado 8.1, planteadas como una enumeración de casos. | [`tests/test_quicksort_casos.py`](ejemplos/tests/test_quicksort_casos.py) |
| 8.3 | Código equivalente al Listado 8.2, menos redundante gracias a `@mark.parametrize`. | [`tests/test_quicksort_parametrize.py`](ejemplos/tests/test_quicksort_parametrize.py) |
| 8.4 | Prueba de `quicksort` con *fuzzing*. | [`tests/test_quicksort_fuzzing.py`](ejemplos/tests/test_quicksort_fuzzing.py) |
| 8.5 | Prueba diff de `quicksort`. | [`tests/test_quicksort_diff.py`](ejemplos/tests/test_quicksort_diff.py) |
| 8.6 | Prueba PBT de `quicksort`. | [`tests/test_quicksort_pbt.py`](ejemplos/tests/test_quicksort_pbt.py) |
| 8.7 | Los textos de un pedido deben recuperarse tal como se guardaron. | [`tests/test_textos_ida_y_vuelta.py`](ejemplos/tests/test_textos_ida_y_vuelta.py) |
| 8.8 | Prueba metamórfica: pedir una etiqueta más no puede costar menos. | [`tests/test_precio_metamorfica.py`](ejemplos/tests/test_precio_metamorfica.py) |
| 8.9 | Ejemplo de definición de una estrategia propia con `@composite`. | [`tests/test_animales.py`](ejemplos/tests/test_animales.py) |
| 8.10 | API del transportista. | [`codigo_a_probar/transportista.py`](ejemplos/codigo_a_probar/transportista.py) |
| 8.11 | Prueba fuzz de la API y prueba de una propiedad. | [`tests/test_transportista.py`](ejemplos/tests/test_transportista.py) |
| 8.12 | Gestión de un carrito de la compra para una aplicación en línea. | [`codigo_a_probar/carrito_compra.py`](ejemplos/codigo_a_probar/carrito_compra.py) |
| 8.13 | Prueba del Listado 8.12 con PBT. | [`tests/test_carrito_compra.py`](ejemplos/tests/test_carrito_compra.py) |
| 8.14 | Prueba de los gastos de envío con una estrategia para cada clase de equivalencia. | [`tests/test_envio_por_clases.py`](ejemplos/tests/test_envio_por_clases.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_quicksort_casos.py`](ejemplos/tests/test_quicksort_casos.py) | 4 superadas | Enumeración de casos |
| [`test_quicksort_parametrize.py`](ejemplos/tests/test_quicksort_parametrize.py) | 4 superadas | Los mismos casos, con `@mark.parametrize` |
| [`test_quicksort_fuzzing.py`](ejemplos/tests/test_quicksort_fuzzing.py) | 1 superada | Prueba *fuzz* |
| [`test_quicksort_diff.py`](ejemplos/tests/test_quicksort_diff.py) | 1 superada | Prueba *diff*, con `sorted` como referencia |
| [`test_quicksort_pbt.py`](ejemplos/tests/test_quicksort_pbt.py) | 1 superada | Las propiedades de una lista ordenada |
| [`test_textos_ida_y_vuelta.py`](ejemplos/tests/test_textos_ida_y_vuelta.py) | 1 fallida | Los textos de un pedido, separados por punto y coma: un texto que contiene el separador se recupera partido en dos |
| [`test_textos_ida_y_vuelta_json.py`](ejemplos/tests/test_textos_ida_y_vuelta_json.py) | 2 superadas | El mismo par de ida y vuelta, con el módulo `json` |
| [`test_precio_metamorfica.py`](ejemplos/tests/test_precio_metamorfica.py) | 1 fallida | Relación metamórfica: 47 etiquetas cuestan más que 48. El programa aplica bien la tarifa; el problema está en ella |
| [`test_quicksort_simplificacion.py`](ejemplos/tests/test_quicksort_simplificacion.py) | 1 fallida | Pasos con los que Hypothesis simplifica un caso que falla (Figura 8.5), con el programa `quicksort_con_defecto.py`; se ven con `pytest -s` |
| [`test_animales.py`](ejemplos/tests/test_animales.py) | 1 superada | Estrategia propia con `@composite` |
| [`test_transportista.py`](ejemplos/tests/test_transportista.py) | 1 superada, 1 fallida | Prueba *fuzz* de la API del transportista, que se supera, y prueba de una propiedad, que descubre el defecto |
| [`test_transportista_corregida.py`](ejemplos/tests/test_transportista_corregida.py) | 2 superadas | Las mismas pruebas, con la versión corregida |
| [`test_carrito_compra.py`](ejemplos/tests/test_carrito_compra.py) | 1 superada | El carrito de la compra, comparado con un modelo más sencillo |
| [`test_envio_una_estrategia.py`](ejemplos/tests/test_envio_una_estrategia.py) | 1 superada | Una sola estrategia para todos los importes: solo descubre el defecto en el 13% de las ejecuciones |
| [`test_envio_por_clases.py`](ejemplos/tests/test_envio_por_clases.py) | 1 superada, 1 fallida | Una estrategia para cada clase de equivalencia: descubre siempre el defecto del límite de 50 € |
| [`test_envio_por_clases_corregida.py`](ejemplos/tests/test_envio_por_clases_corregida.py) | 2 superadas | Las mismas pruebas, con la versión corregida |

El programa [`tests/medir_deteccion.py`](ejemplos/tests/medir_deteccion.py) corresponde a la Sección 8.7. Obtiene los datos de la figura que compara las dos estrategias. Se ejecuta con `python -m tests.medir_deteccion` y tarda alrededor de medio minuto.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 8.1. El programa que se sabe las respuestas | [`codigo_a_probar/quicksort_respuestas.py`](ejercicios/codigo_a_probar/quicksort_respuestas.py) | [`test_quicksort_respuestas.py`](ejercicios/tests/test_quicksort_respuestas.py): 5 superadas, 2 fallidas (las cuatro pruebas con casos y la prueba *fuzz* se superan; la prueba *diff* y la basada en propiedades fallan) |
| 8.2. Un valor entre diez mil | [`codigo_a_probar/descuento.py`](ejercicios/codigo_a_probar/descuento.py)<br>[`codigo_a_probar/descuento_corregida.py`](ejercicios/codigo_a_probar/descuento_corregida.py)<br>[`codigo_a_probar/descuento_fichero.py`](ejercicios/codigo_a_probar/descuento_fichero.py)<br>[`codigo_a_probar/descuento.json`](ejercicios/codigo_a_probar/descuento.json)<br>[`tests/medir_deteccion.py`](ejercicios/tests/medir_deteccion.py) | [`test_descuento.py`](ejercicios/tests/test_descuento.py): 1 fallida (descubre el defecto casi siempre: 992 de cada 1000 ejecuciones)<br>[`test_descuento_fichero.py`](ejercicios/tests/test_descuento_fichero.py): 1 superada (solo lo descubre en 50 de cada 1000)<br>[`test_descuento_por_clases.py`](ejercicios/tests/test_descuento_por_clases.py): 1 superada, 1 fallida (una estrategia para cada clase: lo descubre siempre)<br>[`test_descuento_por_clases_corregida.py`](ejercicios/tests/test_descuento_por_clases_corregida.py): 2 superadas (versión corregida) |
| 8.3. Cuatro funciones que no ordenan bien | [`propiedades.py`](ejercicios/propiedades.py) | – |
| 8.4. El MCD de dos números | [`codigo_a_probar/mcd.py`](ejercicios/codigo_a_probar/mcd.py)<br>[`codigo_a_probar/mcd_corregida.py`](ejercicios/codigo_a_probar/mcd_corregida.py) | [`test_mcd.py`](ejercicios/tests/test_mcd.py): 1 fallida (`ZeroDivisionError` cuando uno de los números es cero)<br>[`test_mcd_corregida.py`](ejercicios/tests/test_mcd_corregida.py): 1 superada (versión corregida) |
| 8.5. Palíndromos | [`codigo_a_probar/es_palindromo.py`](ejercicios/codigo_a_probar/es_palindromo.py)<br>[`codigo_a_probar/es_palindromo_corregida.py`](ejercicios/codigo_a_probar/es_palindromo_corregida.py) | [`test_es_palindromo.py`](ejercicios/tests/test_es_palindromo.py): 2 superadas (las dos propiedades no descubren el defecto)<br>[`test_es_palindromo_espacios.py`](ejercicios/tests/test_es_palindromo_espacios.py): 1 fallida (al añadir espacios, se descubre)<br>[`test_es_palindromo_corregida.py`](ejercicios/tests/test_es_palindromo_corregida.py): 3 superadas (versión corregida) |
| 8.6. Pares de ida y vuelta | [`codigo_a_probar/comprimir_descomprimir.py`](ejercicios/codigo_a_probar/comprimir_descomprimir.py)<br>[`codigo_a_probar/comprimir_descomprimir_corregida.py`](ejercicios/codigo_a_probar/comprimir_descomprimir_corregida.py) | [`test_comprimir_descomprimir.py`](ejercicios/tests/test_comprimir_descomprimir.py): 1 fallida (`IndexError` con la cadena vacía)<br>[`test_comprimir_descomprimir_corregida.py`](ejercicios/tests/test_comprimir_descomprimir_corregida.py): 1 superada (versión corregida)<br>[`test_comprimir_descomprimir_mejorado.py`](ejercicios/tests/test_comprimir_descomprimir_mejorado.py): 1 fallida (estrategia que genera más repeticiones; descubre que falla cuando un carácter se repite diez veces o más)<br>[`test_comprimir_descomprimir_mejorado_corregida.py`](ejercicios/tests/test_comprimir_descomprimir_mejorado_corregida.py): 1 superada (versión corregida) |
| 8.7. Moda de una lista de enteros | [`codigo_a_probar/moda.py`](ejercicios/codigo_a_probar/moda.py)<br>[`codigo_a_probar/modas.py`](ejercicios/codigo_a_probar/modas.py) | [`test_moda.py`](ejercicios/tests/test_moda.py): 2 superadas, 1 fallida (una lista puede tener varias modas)<br>[`test_moda_print.py`](ejercicios/tests/test_moda_print.py): 2 superadas, 1 fallida (la misma prueba, con mensajes que explican el fallo; se ven con `pytest -s`)<br>[`test_modas.py`](ejercicios/tests/test_modas.py): 3 superadas (función que devuelve todas las modas) |
| 8.8. Suma de dos listas de dígitos con PBT | [`codigo_a_probar/suma.py`](ejercicios/codigo_a_probar/suma.py)<br>[`codigo_a_probar/suma_corregida.py`](ejercicios/codigo_a_probar/suma_corregida.py) | [`test_suma.py`](ejercicios/tests/test_suma.py): 1 fallida (la última llevada se pierde)<br>[`test_suma_corregida.py`](ejercicios/tests/test_suma_corregida.py): 1 superada (versión corregida: 23 de 30 mutantes)<br>[`test_suma_corregida_completa.py`](ejercicios/tests/test_suma_corregida_completa.py): 5 superadas (con una propiedad y cuatro casos más, los 30) |
| 8.10. El carrito que debía dinero | [`codigo_a_probar/carrito_compra.py`](ejercicios/codigo_a_probar/carrito_compra.py)<br>[`codigo_a_probar/carrito_compra_corregida.py`](ejercicios/codigo_a_probar/carrito_compra_corregida.py) | [`test_carrito_cambio_de_precio.py`](ejercicios/tests/test_carrito_cambio_de_precio.py): 1 fallida (el fallo de la clienta: un carrito vacío con un total de −2 €)<br>[`test_carrito_tres_acciones.py`](ejercicios/tests/test_carrito_tres_acciones.py): 1 fallida (la prueba del tema, con una tercera acción que cambia el precio)<br>[`test_carrito_cambio_de_precio_corregida.py`](ejercicios/tests/test_carrito_cambio_de_precio_corregida.py): 1 superada (versión corregida)<br>[`test_carrito_tres_acciones_corregida.py`](ejercicios/tests/test_carrito_tres_acciones_corregida.py): 1 superada (versión corregida) |

## Notas

- Hypothesis genera los datos al azar, de modo que el ejemplo que muestra al fallar una prueba puede ser distinto del que aparece en el libro.
- Hypothesis guarda en la carpeta `.hypothesis` las entradas que han hecho fallar una prueba y las repite en la siguiente ejecución. Para empezar de cero, basta con borrar la carpeta.

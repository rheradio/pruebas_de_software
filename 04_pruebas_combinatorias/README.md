# Tema 4. Pruebas combinatorias

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 4.1 | Función que prepara un pedido de etiquetas. Contiene, al menos, un defecto. | [`codigo_a_probar/etiquetas.py`](ejemplos/codigo_a_probar/etiquetas.py) |
| 4.2 | Cuatro pruebas que utilizan cada valor al menos una vez. | [`tests/test_etiquetas_valores.py`](ejemplos/tests/test_etiquetas_valores.py) |
| 4.3 | Fichero `etiquetas.txt`, con los parámetros y los valores de prueba. | [`acts/etiquetas_sin_restricciones.txt`](ejemplos/acts/etiquetas_sin_restricciones.txt) |
| 4.4 | Pruebas con valores no válidos, de uno en uno. | [`tests/test_no_validas.py`](ejemplos/tests/test_no_validas.py) |
| 4.5 | Lectura de los juegos de pruebas que genera `ACTS` (fichero `tests/casos_acts.py`). | [`tests/casos_acts.py`](ejemplos/tests/casos_acts.py) |
| 4.6 | Prueba de las etiquetas con el juego generado por `ACTS`. | [`tests/test_etiquetas.py`](ejemplos/tests/test_etiquetas.py) |
| 4.7 | Primera corrección de `crear_etiquetas`. | [`codigo_a_probar/etiquetas_v2.py`](ejemplos/codigo_a_probar/etiquetas_v2.py) |
| 4.8 | Versión corregida de `crear_etiquetas`. | [`codigo_a_probar/etiquetas_corregida.py`](ejemplos/codigo_a_probar/etiquetas_corregida.py) |
| 4.9 | El programa debe rechazar lo que las restricciones excluyen. | [`tests/test_etiquetas_corregida.py`](ejemplos/tests/test_etiquetas_corregida.py) |
| 4.10 | Control de acceso a un edificio. Contiene un defecto. | [`codigo_a_probar/acceso.py`](ejemplos/codigo_a_probar/acceso.py) |
| 4.11 | Especificación de los accesos que se deben denegar. | [`acts/acceso_denegado.txt`](ejemplos/acts/acceso_denegado.txt) |
| 4.12 | Pruebas de los accesos que se deben permitir. | [`tests/test_acceso.py`](ejemplos/tests/test_acceso.py) |
| 4.13 | Pruebas de los accesos que se deben denegar, en el mismo fichero. | [`tests/test_acceso.py`](ejemplos/tests/test_acceso.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_etiquetas_valores.py`](ejemplos/tests/test_etiquetas_valores.py) | 4 superadas | Aunque se usan todos los valores, no se descubre el defecto |
| [`test_no_validas.py`](ejemplos/tests/test_no_validas.py) | 3 superadas, 1 fallida | El programa no comprueba la cantidad |
| [`test_etiquetas.py`](ejemplos/tests/test_etiquetas.py) | 11 superadas, 1 fallida | Un texto de 30 caracteres no cabe con la tipografía redonda |
| [`test_etiquetas_v2_t2.py`](ejemplos/tests/test_etiquetas_v2_t2.py) | 11 superadas | Primera corrección: las parejas (*t* = 2) no descubren nada |
| [`test_etiquetas_v2_t3.py`](ejemplos/tests/test_etiquetas_v2_t3.py) | 30 superadas, 1 fallida | Primera corrección: los tríos (*t* = 3) descubren que falta el espacio del icono |
| [`test_etiquetas_corregida.py`](ejemplos/tests/test_etiquetas_corregida.py) | 37 superadas | Versión corregida: se cumplen las restricciones y se rechaza lo que las incumple |
| [`test_acceso.py`](ejemplos/tests/test_acceso.py) | 55 superadas, 2 fallidas | El programa trata el sábado como día laborable |
| [`test_acceso_corregida.py`](ejemplos/tests/test_acceso_corregida.py) | 57 superadas | Versión corregida |

Estos son los juegos de pruebas que ha generado ACTS, en `ejemplos/acts`:

| Sección | Contenido | Entrada | Salida |
|---|---|---|---|
| 4.2 | Panel de 34 interruptores | [`panel34.txt`](ejemplos/acts/panel34.txt) | [`panel34_t2.csv`](ejemplos/acts/panel34_t2.csv) (14 pruebas), [`panel34_t3.csv`](ejemplos/acts/panel34_t3.csv) (34 pruebas) |
| 4.4 | Etiquetas, sin restricciones | [`etiquetas_sin_restricciones.txt`](ejemplos/acts/etiquetas_sin_restricciones.txt) | [`etiquetas_sin_restricciones_t2.csv`](ejemplos/acts/etiquetas_sin_restricciones_t2.csv) (12 pruebas) |
| 4.5 | Etiquetas | [`etiquetas.txt`](ejemplos/acts/etiquetas.txt) | [`etiquetas_t1.csv`](ejemplos/acts/etiquetas_t1.csv) (4 pruebas), [`etiquetas_t2.csv`](ejemplos/acts/etiquetas_t2.csv) (12 pruebas) |
| 4.7 | Etiquetas, tras la primera corrección | [`etiquetas_v2.txt`](ejemplos/acts/etiquetas_v2.txt) | [`etiquetas_v2_t2.csv`](ejemplos/acts/etiquetas_v2_t2.csv) (11 pruebas) |
| 4.7 | El juego anterior, ampliado con `-Dmode=extend` | [`etiquetas_v2_ampliar.txt`](ejemplos/acts/etiquetas_v2_ampliar.txt) | [`etiquetas_v2_t3.csv`](ejemplos/acts/etiquetas_v2_t3.csv) (31 pruebas) |
| 4.7 | Etiquetas, versión corregida | [`etiquetas_corregida.txt`](ejemplos/acts/etiquetas_corregida.txt) | [`etiquetas_corregida_t3.csv`](ejemplos/acts/etiquetas_corregida_t3.csv) (31 pruebas) |
| 4.8 | Control de acceso, en un solo juego | [`acceso.txt`](ejemplos/acts/acceso.txt) | [`acceso_t3.csv`](ejemplos/acts/acceso_t3.csv) (48 pruebas) |
| 4.8 | Accesos que se deben denegar | [`acceso_denegado.txt`](ejemplos/acts/acceso_denegado.txt) | [`acceso_denegado_t3.csv`](ejemplos/acts/acceso_denegado_t3.csv) (52 pruebas) |
| 4.9 | Cuatro interruptores | [`panel4.txt`](ejemplos/acts/panel4.txt) | [`panel4_t2.csv`](ejemplos/acts/panel4_t2.csv) (6 pruebas) |

El programa [`parejas_con_allpairspy.py`](ejemplos/parejas_con_allpairspy.py) corresponde a la Sección 4.10. Genera las parejas con allpairspy y muestra la que falta. Se ejecuta con `python parejas_con_allpairspy.py`.

El programa [`pict/etiquetas.txt`](ejemplos/pict/etiquetas.txt) corresponde a la Sección 4.10. Las etiquetas, en la notación de PICT. Se ejecuta con `pict etiquetas.txt /o:2`.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 4.1. ¿Hasta dónde llega este juego? | [`acts/pago.txt`](ejercicios/acts/pago.txt)<br>[`acts/pago_t2.csv`](ejercicios/acts/pago_t2.csv) | – |
| 4.2. Billetes de tren | [`acts/tren.txt`](ejercicios/acts/tren.txt)<br>[`acts/tren_t2.csv`](ejercicios/acts/tren_t2.csv) | – |
| 4.3. Un interruptor más | [`acts/panel5.txt`](ejercicios/acts/panel5.txt)<br>[`acts/panel5_t2.csv`](ejercicios/acts/panel5_t2.csv) | – |
| 4.4. Tres quejas de los usuarios | [`acts/videollamada.txt`](ejercicios/acts/videollamada.txt)<br>[`acts/videollamada_t2.csv`](ejercicios/acts/videollamada_t2.csv) | – |
| 4.5. Más textos para las etiquetas | [`acts/etiquetas.txt`](ejercicios/acts/etiquetas.txt)<br>[`acts/etiquetas_t2.csv`](ejercicios/acts/etiquetas_t2.csv)<br>[`codigo_a_probar/etiquetas.py`](ejercicios/codigo_a_probar/etiquetas.py)<br>[`codigo_a_probar/etiquetas_corregida.py`](ejercicios/codigo_a_probar/etiquetas_corregida.py) | [`test_etiquetas.py`](ejercicios/tests/test_etiquetas.py): 25 superadas, 3 fallidas (el programa acepta textos que no se pueden imprimir)<br>[`test_etiquetas_corregida.py`](ejercicios/tests/test_etiquetas_corregida.py): 28 superadas (versión corregida) |
| 4.6. El modelo que no avisa | [`acts/matricula_con_defectos.txt`](ejercicios/acts/matricula_con_defectos.txt)<br>[`acts/matricula_con_defectos_t2.csv`](ejercicios/acts/matricula_con_defectos_t2.csv)<br>[`acts/matricula.txt`](ejercicios/acts/matricula.txt)<br>[`acts/matricula_t2.csv`](ejercicios/acts/matricula_t2.csv) | – |
| 4.7. Una pizza a medida | [`acts/pizza.txt`](ejercicios/acts/pizza.txt)<br>[`acts/pizza_t1.csv`](ejercicios/acts/pizza_t1.csv)<br>[`acts/pizza_t2.csv`](ejercicios/acts/pizza_t2.csv) | – |
| 4.8. Distancia de Levenshtein | [`acts/levenshtein.txt`](ejercicios/acts/levenshtein.txt)<br>[`acts/levenshtein_t3.csv`](ejercicios/acts/levenshtein_t3.csv)<br>[`codigo_a_probar/levenshtein.py`](ejercicios/codigo_a_probar/levenshtein.py) | [`test_levenshtein.py`](ejercicios/tests/test_levenshtein.py): 5 superadas |
| 4.9. Subcadenas entre marcas | [`acts/subcadenas.txt`](ejercicios/acts/subcadenas.txt)<br>[`acts/subcadenas_t2.csv`](ejercicios/acts/subcadenas_t2.csv)<br>[`codigo_a_probar/subcadenas.py`](ejercicios/codigo_a_probar/subcadenas.py)<br>[`codigo_a_probar/subcadenas_corregida.py`](ejercicios/codigo_a_probar/subcadenas_corregida.py) | [`test_subcadenas.py`](ejercicios/tests/test_subcadenas.py): 10 superadas, 2 fallidas (la función se salta el tercer fragmento)<br>[`test_subcadenas_corregida.py`](ejercicios/tests/test_subcadenas_corregida.py): 12 superadas (versión corregida) |
| 4.10. ¿Puede devolver Begoña sus etiquetas? | [`acts/devolucion_rechazada.txt`](ejercicios/acts/devolucion_rechazada.txt)<br>[`acts/devolucion_rechazada_t3.csv`](ejercicios/acts/devolucion_rechazada_t3.csv)<br>[`codigo_a_probar/devoluciones.py`](ejercicios/codigo_a_probar/devoluciones.py)<br>[`codigo_a_probar/devoluciones_corregida.py`](ejercicios/codigo_a_probar/devoluciones_corregida.py) | [`test_devoluciones.py`](ejercicios/tests/test_devoluciones.py): 25 superadas, 7 fallidas (una regla es demasiado estricta y otra, demasiado permisiva)<br>[`test_devoluciones_corregida.py`](ejercicios/tests/test_devoluciones_corregida.py): 32 superadas (versión corregida) |

## Notas

- En los dos proyectos, `tests/casos_acts.py` contiene las funciones que leen los ficheros `.csv`.
- En los nombres de los ficheros `.csv`, `t2` indica que el juego se ha generado con *t* = 2.

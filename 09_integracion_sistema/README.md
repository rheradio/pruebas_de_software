# Tema 9. Pruebas de integración y de sistema

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 9.1 | Gastos de envío que dependen de otra empresa. | [`codigo_a_probar/envio.py`](ejemplos/codigo_a_probar/envio.py) |
| 9.2 | Pruebas de los gastos de envío, sin conexión. | [`tests/test_envio.py`](ejemplos/tests/test_envio.py) |
| 9.3 | Pruebas de la API del transportista. | [`tests/test_transportista.py`](ejemplos/tests/test_transportista.py) |
| 9.4 | El contrato, comprobado en los dos lados. | [`tests/test_contrato.py`](ejemplos/tests/test_contrato.py) |
| 9.5 | Un pedido debe recuperarse tal como se guardó. | [`tests/test_pedidos.py`](ejemplos/tests/test_pedidos.py) |
| 9.6 | Las pruebas de `ACTS`, en el navegador. | [`tests/test_formulario.py`](ejemplos/tests/test_formulario.py) |
| 9.7 | Prueba de rendimiento que compara dos tiempos. | [`tests/test_rendimiento.py`](ejemplos/tests/test_rendimiento.py) |
| 9.8 | Intento de inyección en una consulta. | [`tests/test_seguridad.py`](ejemplos/tests/test_seguridad.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_envio.py`](ejemplos/tests/test_envio.py) | 3 superadas | Dobles de prueba: se superan, aunque el transportista y la tienda utilicen unidades distintas |
| [`test_transportista.py`](ejemplos/tests/test_transportista.py) | 7 superadas | Pruebas de la API del transportista |
| [`test_contrato.py`](ejemplos/tests/test_contrato.py) | 1 superada, 1 fallida | La prueba del lado del transportista descubre que devuelve céntimos |
| [`test_contrato_corregido.py`](ejemplos/tests/test_contrato_corregido.py) | 2 superadas | Con el nuevo contrato y la tienda corregida |
| [`test_pedidos.py`](ejemplos/tests/test_pedidos.py) | 1 fallida | El código postal 08001 pierde el cero |
| [`test_pedidos_corregida.py`](ejemplos/tests/test_pedidos_corregida.py) | 1 superada | Con una columna de tipo `TEXT` |
| [`test_etiquetas.py`](ejemplos/tests/test_etiquetas.py) | 31 superadas | Las 31 pruebas de ACTS, sobre la función |
| [`test_tienda.py`](ejemplos/tests/test_tienda.py) | 32 superadas | Las 31 pruebas, sobre el servidor, sin navegador |
| [`test_formulario.py`](ejemplos/tests/test_formulario.py) | 25 superadas, 6 fallidas | Las 31 pruebas, en el navegador: el formulario corta los textos de 30 caracteres |
| [`test_tienda_corregida.py`](ejemplos/tests/test_tienda_corregida.py) | 33 superadas | Comprueba también el límite del formulario, sin abrir el navegador |
| [`test_formulario_corregido.py`](ejemplos/tests/test_formulario_corregido.py) | 31 superadas | Las 31 pruebas en el navegador, con la tienda corregida |
| [`test_rendimiento.py`](ejemplos/tests/test_rendimiento.py) | 1 fallida | La búsqueda tarda cien veces más cuando hay cien veces más pedidos |
| [`test_rendimiento_con_indice.py`](ejemplos/tests/test_rendimiento_con_indice.py) | 1 superada | La misma prueba, con un índice en la tabla |
| [`test_seguridad.py`](ejemplos/tests/test_seguridad.py) | 2 superadas | Dos intentos de inyección, que la función resiste |
| [`test_seguridad_vulnerable.py`](ejemplos/tests/test_seguridad_vulnerable.py) | 2 fallidas | Los mismos intentos, con una consulta que une textos: fallan los dos |

Estos son los juegos de pruebas que ha generado ACTS, en `ejemplos/acts`:

| Sección | Contenido | Entrada | Salida |
|---|---|---|---|
| 9.6 | La tienda de etiquetas, con las restricciones del Tema 4 | [`etiquetas_corregida.txt`](ejemplos/acts/etiquetas_corregida.txt) | [`etiquetas_corregida_t3.csv`](ejemplos/acts/etiquetas_corregida_t3.csv) (31 pruebas) |

El programa [`codigo_a_probar/transportista.py`](ejemplos/codigo_a_probar/transportista.py) corresponde a la Sección 9.3. Es la API del transportista.

El programa [`codigo_a_probar/pedidos.py`](ejemplos/codigo_a_probar/pedidos.py) corresponde a la Sección 9.5. Guarda y busca los pedidos en la base de datos. La versión corregida está en `codigo_a_probar/pedidos_corregida.py`.

El programa [`codigo_a_probar/pedidos_con_indice.py`](ejemplos/codigo_a_probar/pedidos_con_indice.py) corresponde a la Sección 9.7. Añade a la tabla un índice por cliente.

El programa [`codigo_a_probar/pedidos_vulnerable.py`](ejemplos/codigo_a_probar/pedidos_vulnerable.py) corresponde a la Sección 9.7. Forma la consulta uniendo textos, y permite la inyección.

El programa [`tests/medir_busqueda.py`](ejemplos/tests/medir_busqueda.py) corresponde a la Sección 9.7. Obtiene los datos de la figura que muestra lo que tarda una búsqueda. Se ejecuta con `python -m tests.medir_busqueda`.

El programa [`codigo_a_probar/tienda.py`](ejemplos/codigo_a_probar/tienda.py) corresponde a la Sección 9.6. Es la página de la tienda. Los formularios están en `codigo_a_probar/templates`.

El programa [`tests/conftest.py`](ejemplos/tests/conftest.py) corresponde a la Sección 9.6. Contiene la *fixture* que arranca y detiene la tienda.

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 9.2. ¿Qué comprueba esta prueba? | [`codigo_a_probar/envio.py`](ejercicios/codigo_a_probar/envio.py) | [`test_que_comprueba.py`](ejercicios/tests/test_que_comprueba.py): 3 superadas (las del enunciado)<br>[`test_que_comprueba_corregida.py`](ejercicios/tests/test_que_comprueba_corregida.py): 1 superada (comprueba la llamada y el resultado) |
| 9.3. Un servidor de mentira | [`codigo_a_probar/chistes.py`](ejercicios/codigo_a_probar/chistes.py)<br>[`codigo_a_probar/chistes_corregida.py`](ejercicios/codigo_a_probar/chistes_corregida.py) | [`test_chistes.py`](ejercicios/tests/test_chistes.py): 2 superadas, 1 fallida (la función no captura la excepción `Timeout`)<br>[`test_chistes_corregida.py`](ejercicios/tests/test_chistes_corregida.py): 3 superadas (versión corregida)<br>[`test_chistes_api.py`](ejercicios/tests/test_chistes_api.py): 2 superadas (con la API verdadera; necesita conexión a Internet) |
| 9.4. Las rebajas y el reloj | [`codigo_a_probar/rebajas.py`](ejercicios/codigo_a_probar/rebajas.py)<br>[`codigo_a_probar/rebajas_corregida.py`](ejercicios/codigo_a_probar/rebajas_corregida.py) | [`test_rebajas.py`](ejercicios/tests/test_rebajas.py): 1 fallida (la del enunciado: su resultado depende del día en que se ejecuta)<br>[`test_rebajas_reloj.py`](ejercicios/tests/test_rebajas_reloj.py): 1 fallida (el 7 de enero no se aplica la rebaja)<br>[`test_rebajas_corregida.py`](ejercicios/tests/test_rebajas_corregida.py): 8 superadas (versión corregida, que recibe la fecha como parámetro) |
| 9.5. El correo que no debe salir | [`codigo_a_probar/compra.py`](ejercicios/codigo_a_probar/compra.py)<br>[`codigo_a_probar/compra_corregida.py`](ejercicios/codigo_a_probar/compra_corregida.py) | [`test_compra.py`](ejercicios/tests/test_compra.py): 1 superada, 1 fallida (el correo se envía aunque se rechace el pago)<br>[`test_compra_corregida.py`](ejercicios/tests/test_compra_corregida.py): 2 superadas (versión corregida) |
| 9.6. ¿Se rompe el contrato? | [`codigo_a_probar/transportista.py`](ejercicios/codigo_a_probar/transportista.py) | [`test_contrato_formato.py`](ejercicios/tests/test_contrato_formato.py): 1 superada (comprueba el formato del precio y no su valor) |
| 9.7. Libras y newtons | [`codigo_a_probar/propulsion.py`](ejercicios/codigo_a_probar/propulsion.py)<br>[`codigo_a_probar/navegacion.py`](ejercicios/codigo_a_probar/navegacion.py)<br>[`codigo_a_probar/propulsion_corregida.py`](ejercicios/codigo_a_probar/propulsion_corregida.py) | [`test_propulsion.py`](ejercicios/tests/test_propulsion.py): 1 superada (prueba de unidades)<br>[`test_navegacion.py`](ejercicios/tests/test_navegacion.py): 1 superada (prueba de unidades)<br>[`test_sonda.py`](ejercicios/tests/test_sonda.py): 1 fallida (prueba de integración)<br>[`test_sonda_corregida.py`](ejercicios/tests/test_sonda_corregida.py): 1 superada (versión corregida) |
| 9.8. Peticiones que la página no envía | [`codigo_a_probar/tienda.py`](ejercicios/codigo_a_probar/tienda.py)<br>[`codigo_a_probar/etiquetas.py`](ejercicios/codigo_a_probar/etiquetas.py)<br>[`codigo_a_probar/tienda_corregida.py`](ejercicios/codigo_a_probar/tienda_corregida.py) | [`test_peticiones.py`](ejercicios/tests/test_peticiones.py): 8 superadas, 2 fallidas (una tipografía desconocida interrumpe el servidor y un color desconocido se acepta)<br>[`test_peticiones_corregida.py`](ejercicios/tests/test_peticiones_corregida.py): 10 superadas (versión corregida) |
| 9.9. La matrícula, desde el navegador | [`acts/matricula.txt`](ejercicios/acts/matricula.txt)<br>[`acts/matricula_t2.csv`](ejercicios/acts/matricula_t2.csv)<br>[`codigo_a_probar/matricula.py`](ejercicios/codigo_a_probar/matricula.py)<br>[`codigo_a_probar/matricula_corregida.py`](ejercicios/codigo_a_probar/matricula_corregida.py)<br>[`tests/conftest.py`](ejercicios/tests/conftest.py) | [`test_matricula.py`](ejercicios/tests/test_matricula.py): 6 superadas, 7 fallidas (el rótulo «Envío urgente» marca otra casilla)<br>[`test_matricula_corregida.py`](ejercicios/tests/test_matricula_corregida.py): 13 superadas (versión corregida) |
| 9.10. Una sesión exploratoria | [`codigo_a_probar/matricula.py`](ejercicios/codigo_a_probar/matricula.py) | [`test_matricula_reglas.py`](ejercicios/tests/test_matricula_reglas.py): 7 superadas (los hallazgos de la sesión, sobre la versión corregida) |

## Notas

- Las pruebas que utilizan el navegador (`test_formulario*.py` y `test_matricula*.py`) necesitan Chromium. Se descarga con `playwright install chromium`.
- Con `--headed` se ve la ventana del navegador, y con `--slowmo 500` cada acción se retrasa medio segundo. Por ejemplo, `pytest tests/test_formulario.py --headed --slowmo 500`.
- Estas pruebas terminan con el aviso `PytestRemovedIn10Warning`. Se debe a la librería `pytest-playwright`, y no al código del libro.
- Para utilizar la tienda a mano, ejecute `flask --app codigo_a_probar.tienda run` desde la carpeta `ejemplos` y abra <http://127.0.0.1:5000>. La matrícula se arranca igual, desde `ejercicios`, con `codigo_a_probar.matricula`.

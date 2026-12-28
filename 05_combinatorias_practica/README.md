# Tema 5. Pruebas combinatorias en la práctica

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 5.1 | Función que lee el texto de un pedido. Contiene un defecto. Para poder ejecutarla en cualquier ordenador, la línea 2 imita lo que hace cada sistema operativo. | [`codigo_a_probar/pedidos.py`](ejemplos/codigo_a_probar/pedidos.py) |
| 5.2 | Fichero `taller.txt`, con las plataformas en las que debe funcionar el programa. | [`acts/taller.txt`](ejemplos/acts/taller.txt) |
| 5.3 | Una prueba para cada plataforma que ha elegido `ACTS`. | [`tests/test_pedidos.py`](ejemplos/tests/test_pedidos.py) |
| 5.4 | Funciones que miden la cobertura *t-way* (fichero `combinaciones.py`). | [`combinaciones.py`](ejemplos/combinaciones.py) |
| 5.5 | Cobertura de las seis plataformas que había probado el taller. | [`medir.py`](ejemplos/medir.py) |
| 5.6 | Parejas que aparecen en las pruebas fallidas y en ninguna de las superadas. | [`localizar.py`](ejemplos/localizar.py) |
| 5.7 | Formulario de la tienda. Contiene dos defectos. | [`codigo_a_probar/formulario.py`](ejemplos/codigo_a_probar/formulario.py) |
| 5.8 | Prueba con una secuencia de eventos y su inversa. | [`tests/test_formulario.py`](ejemplos/tests/test_formulario.py) |
| 5.9 | Función que genera un juego de secuencias con cobertura *t-way*. | [`secuencias.py`](ejemplos/secuencias.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_pedidos.py`](ejemplos/tests/test_pedidos.py) | 8 superadas, 1 fallida | Falla la plataforma que combina Windows con el fichero |
| [`test_formulario.py`](ejemplos/tests/test_formulario.py) | 2 fallidas | El máximo y el precio dependen del orden en que se elige |
| [`test_correcciones.py`](ejemplos/tests/test_correcciones.py) | 15 superadas | Versiones corregidas de los dos programas |

Estos son los juegos de pruebas que ha generado ACTS, en `ejemplos/acts`:

| Sección | Contenido | Entrada | Salida |
|---|---|---|---|
| 5.2.1 | Plataformas del taller | [`taller.txt`](ejemplos/acts/taller.txt) | [`taller_t2.csv`](ejemplos/acts/taller_t2.csv) (9 pruebas), [`taller_t3.csv`](ejemplos/acts/taller_t3.csv) (18 pruebas) |
| 5.2.2 | Configuraciones de la tienda | [`tienda.txt`](ejemplos/acts/tienda.txt) | [`tienda_t2.csv`](ejemplos/acts/tienda_t2.csv) (8 pruebas) |
| 5.3 | Las seis plataformas ya probadas, ampliadas con `-Dmode=extend` | [`taller_ampliar.txt`](ejemplos/acts/taller_ampliar.txt) | [`taller_ampliado_t2.csv`](ejemplos/acts/taller_ampliado_t2.csv) (11 pruebas) |
| 5.5 | Diez parámetros de cuatro valores | [`diez.txt`](ejemplos/acts/diez.txt) | [`diez_t2.csv`](ejemplos/acts/diez_t2.csv) (33 pruebas) |
| 5.5 | Los mismos parámetros, con fuerza mixta (`-Ddoi=-1`) | [`diez_mixta.txt`](ejemplos/acts/diez_mixta.txt) | [`diez_mixta.csv`](ejemplos/acts/diez_mixta.csv) (64 pruebas) |

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 5.1. ¿Azar o combinaciones? | [`azar.py`](ejercicios/azar.py) | – |
| 5.2. ¿Qué pareja tiene la culpa? | [`acts/navegadores.csv`](ejercicios/acts/navegadores.csv)<br>[`sospechosas.py`](ejercicios/sospechosas.py) | – |
| 5.3. El orden de un pedido | [`secuencias.py`](ejercicios/secuencias.py) | – |
| 5.4. Lo que cubren cuatro y doce pruebas | [`acts/etiquetas_t1.csv`](ejercicios/acts/etiquetas_t1.csv)<br>[`acts/etiquetas_t2.csv`](ejercicios/acts/etiquetas_t2.csv)<br>[`medir_etiquetas.py`](ejercicios/medir_etiquetas.py) | – |
| 5.5. BusyBox | [`acts/busybox.txt`](ejercicios/acts/busybox.txt)<br>[`acts/busybox_t2.csv`](ejercicios/acts/busybox_t2.csv)<br>[`configuraciones.py`](ejercicios/configuraciones.py) | – |
| 5.6. Los ajustes de la aplicación del banco | [`acts/banco.txt`](ejercicios/acts/banco.txt)<br>[`acts/banco_t1.csv`](ejercicios/acts/banco_t1.csv)<br>[`acts/banco_t2.csv`](ejercicios/acts/banco_t2.csv)<br>[`acts/banco_cara_primero.txt`](ejercicios/acts/banco_cara_primero.txt)<br>[`acts/banco_cara_primero_t1.csv`](ejercicios/acts/banco_cara_primero_t1.csv)<br>[`configuraciones.py`](ejercicios/configuraciones.py) | – |
| 5.7. Las impresoras del taller | [`acts/taller_mixta.txt`](ejercicios/acts/taller_mixta.txt)<br>[`acts/taller_mixta.csv`](ejercicios/acts/taller_mixta.csv) | – |
| 5.8. ¿Puede elegir el cliente lo que quiera? | [`acts/grafos.txt`](ejercicios/acts/grafos.txt)<br>[`acts/grafos_t1.csv`](ejercicios/acts/grafos_t1.csv)<br>[`acts/grafos_t2.csv`](ejercicios/acts/grafos_t2.csv)<br>[`acts/grafos_t3.csv`](ejercicios/acts/grafos_t3.csv)<br>[`acts/grafos_sin_restricciones.txt`](ejercicios/acts/grafos_sin_restricciones.txt)<br>[`acts/grafos_sin_restricciones_t2.csv`](ejercicios/acts/grafos_sin_restricciones_t2.csv)<br>[`configuraciones.py`](ejercicios/configuraciones.py) | – |
| 5.9. Los seis defectos de JHipster | [`jhipster.py`](ejercicios/jhipster.py) | – |
| 5.10. Comprobar un artículo | [`acts/financiera.txt`](ejercicios/acts/financiera.txt)<br>[`acts/financiera_t1.csv`](ejercicios/acts/financiera_t1.csv)<br>[`acts/financiera_t2.csv`](ejercicios/acts/financiera_t2.csv)<br>[`acts/financiera_t3.csv`](ejercicios/acts/financiera_t3.csv)<br>[`acts/financiera_t4.csv`](ejercicios/acts/financiera_t4.csv)<br>[`financiera.py`](ejercicios/financiera.py) | – |

## Notas

- Los programas que no son pruebas se ejecutan con `python`, desde la carpeta `ejemplos` o `ejercicios`. Por ejemplo, `python medir.py`.
- En los dos proyectos, `combinaciones.py` contiene las funciones que miden la cobertura y `tests/casos_acts.py`, las que leen los ficheros `.csv`.
- `acts/taller_probadas.csv` no procede de ACTS: contiene las seis plataformas que el taller había probado.

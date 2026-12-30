# Tema 10. Las pruebas en DevOps

## Ejemplos

Los ficheros están en la carpeta [`ejemplos`](ejemplos).

| Listado | Contenido | Fichero |
|---|---|---|
| 10.1 | Comprueba si unos datos cumplen una regla. | [`codigo_a_probar/reglas.py`](ejemplos/codigo_a_probar/reglas.py) |
| 10.2 | Dos pruebas cuyas reglas terminan en un comodín. | [`tests/test_reglas.py`](ejemplos/tests/test_reglas.py) |
| 10.3 | El importe de un pedido y sus gastos de envío. | [`tienda/codigo_a_probar/precios.py`](tienda/codigo_a_probar/precios.py) |
| 10.4 | Pruebas de humo de la tienda. | [`tienda/tests/test_humo.py`](tienda/tests/test_humo.py) |
| 10.5 | Lo que ocurre con cada cambio en la tienda. | [`tienda/.github/workflows/pruebas.yml`](tienda/.github/workflows/pruebas.yml) |
| 10.6 | Lo que ocurre cada noche. | [`tienda/.github/workflows/noche.yml`](tienda/.github/workflows/noche.yml) |
| 10.7 | Envía un correo, en el momento o en segundo plano. | [`codigo_a_probar/avisos.py`](ejemplos/codigo_a_probar/avisos.py) |
| 10.8 | Dos pruebas inestables. | [`tests/test_inestables.py`](ejemplos/tests/test_inestables.py) |

Al ejecutar las pruebas, este es el resultado previsto:

| Pruebas | Resultado | Qué muestran |
|---|---|---|
| [`test_reglas.py`](ejemplos/tests/test_reglas.py) | 2 superadas | Dos pruebas que recorren todo el código y no descubren que falta un dato |
| [`test_reglas_sin_comodin.py`](ejemplos/tests/test_reglas_sin_comodin.py) | 1 fallida | `IndexError`: la regla consulta el dato que falta |
| [`test_reglas_corregida.py`](ejemplos/tests/test_reglas_corregida.py) | 4 superadas | La función comprueba antes cuántos datos recibe |
| [`test_inestables.py`](ejemplos/tests/test_inestables.py) | cambia de una ejecución a otra | Una depende del tiempo que tarda el correo y la otra, del orden |
| [`test_estables.py`](ejemplos/tests/test_estables.py) | 2 superadas | Las mismas pruebas, corregidas |

## La tienda, con integración continua

La carpeta [`tienda`](tienda) es un proyecto completo. Su [README](tienda/README.md) explica cómo ponerlo en marcha en GitHub.

| Fichero | Contenido |
|---|---|
| [`.github/workflows/pruebas.yml`](tienda/.github/workflows/pruebas.yml) | El proceso que se ejecuta con cada cambio |
| [`.github/workflows/noche.yml`](tienda/.github/workflows/noche.yml) | El proceso que se ejecuta cada noche |
| [`pytest.ini`](tienda/pytest.ini) | Las marcas `humo` y `navegador` |
| [`codigo_a_probar/precios.py`](tienda/codigo_a_probar/precios.py) | El importe y los gastos de envío, con la regresión de la Sección 10.3 |
| [`solucion/precios.py`](tienda/solucion/precios.py) | La versión corregida: el límite de 50 € se aplica al importe sin descuento |
| [`codigo_a_probar/etiquetas.py`](tienda/codigo_a_probar/etiquetas.py) | La función del Tema 4, corregida |
| [`codigo_a_probar/tienda.py`](tienda/codigo_a_probar/tienda.py) | La página de la tienda y el presupuesto para los colegios |
| [`tests/conftest.py`](tienda/tests/conftest.py) | El perfil `noche` de Hypothesis y la *fixture* que arranca la tienda |
| [`tests/test_humo.py`](tienda/tests/test_humo.py) | Pruebas de humo (2 superadas) |
| [`tests/test_precios.py`](tienda/tests/test_precios.py) | Pruebas del importe y del envío; descubren la regresión (7 superadas, 1 fallida) |
| [`tests/test_etiquetas.py`](tienda/tests/test_etiquetas.py) | Las 31 pruebas de ACTS y dos propiedades (33 superadas) |
| [`tests/test_tienda.py`](tienda/tests/test_tienda.py) | Pruebas del servidor, sin navegador (2 superadas) |
| [`tests/test_navegador.py`](tienda/tests/test_navegador.py) | Las 31 pruebas de ACTS, en el navegador (31 superadas) |
| [`acts/etiquetas.txt`](tienda/acts/etiquetas.txt) | Entrada de ACTS: la tienda de etiquetas, con las restricciones del Tema 4 |
| [`acts/etiquetas_t3.csv`](tienda/acts/etiquetas_t3.csv) | Las 31 pruebas, con *t* = 3 |
| [`acts/plataformas.txt`](tienda/acts/plataformas.txt) | Entrada de ACTS: tres sistemas, cuatro versiones de Python y tres navegadores |
| [`acts/plataformas_t2.csv`](tienda/acts/plataformas_t2.csv) | Las 12 plataformas que cubren todas las parejas |

## Ejercicios

Los ficheros están en la carpeta [`ejercicios`](ejercicios). Contienen los programas de los enunciados y las soluciones, por lo que conviene intentar el ejercicio antes de consultarlos.

| Ejercicio | Ficheros | Pruebas y resultado previsto |
|---|---|---|
| 10.2. El dato número 21 | [`acts/reglas.txt`](ejercicios/acts/reglas.txt)<br>[`acts/reglas_t1.csv`](ejercicios/acts/reglas_t1.csv)<br>[`codigo_a_probar/reglas.py`](ejercicios/codigo_a_probar/reglas.py) | [`test_reglas.py`](ejercicios/tests/test_reglas.py): 21 superadas, 4 fallidas (con cada técnica falla al menos una prueba) |
| 10.3. Un defecto, una prueba | [`codigo_a_probar/entrega.py`](ejercicios/codigo_a_probar/entrega.py)<br>[`codigo_a_probar/entrega_corregida.py`](ejercicios/codigo_a_probar/entrega_corregida.py) | [`test_entrega.py`](ejercicios/tests/test_entrega.py): 3 superadas (las tres que ya existían)<br>[`test_entrega_regresion.py`](ejercicios/tests/test_entrega_regresion.py): 1 fallida (el pedido del viernes)<br>[`test_entrega_corregida.py`](ejercicios/tests/test_entrega_corregida.py): 4 superadas (versión corregida) |
| 10.8. Un proceso con cuatro defectos | [`procesos/matricula.yml`](ejercicios/procesos/matricula.yml)<br>[`procesos/matricula_corregida.yml`](ejercicios/procesos/matricula_corregida.yml) | – |
| 10.9. Ocho interruptores | [`acts/interruptores.txt`](ejercicios/acts/interruptores.txt)<br>[`acts/interruptores_t2.csv`](ejercicios/acts/interruptores_t2.csv)<br>[`acts/interruptores_t3.csv`](ejercicios/acts/interruptores_t3.csv) | – |

## Notas

- `test_inestables.py` es inestable a propósito. Ejecútelo varias veces.
- Para comprobar cómo elige las pruebas pytest-testmon, copie `solucion/precios.py` en `codigo_a_probar/precios.py`, desde la carpeta `tienda`, y ejecute `pytest --testmon --ignore=tests/test_navegador.py`. Recupere después la versión original con `git checkout codigo_a_probar/precios.py` y repita el comando: solo se ejecutan nueve pruebas. Con la opción `-m`, pytest-testmon no elige.
- pytest-randomly no figura en `requirements.txt`, porque cambia el orden de todas las pruebas en cuanto se instala. Para probarlo, ejecute `pip install pytest-randomly`, y para desactivarlo, `pytest -p no:randomly`.

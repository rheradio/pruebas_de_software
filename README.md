# Pruebas de software: un enfoque práctico con Python

Código de los ejemplos y de los ejercicios del libro *Pruebas de software: un enfoque práctico con Python*, de Rubén Heradio, texto base de la asignatura Pruebas de Software de la Universidad Nacional de Educación a Distancia (UNED).

## Organización

Cada tema con código tiene su propia carpeta, y en ella hay dos proyectos independientes:

- `ejemplos`: los programas y las pruebas que se explican en el tema.
- `ejercicios`: los programas de los enunciados y las soluciones. El Tema 11 no tiene ejercicios.

Los dos se organizan igual:

- `codigo_a_probar`: los programas. Algunos contienen defectos a propósito; la versión sin ellos termina en `_corregida.py`.
- `tests`: las pruebas, escritas con pytest.
- `acts`: los ficheros de entrada de ACTS (`.txt`) y los juegos de pruebas que genera (`.csv`).

| Carpeta | Tema |
|---|---|
| [`01_fundamentos`](01_fundamentos) | 1. Fundamentos de las pruebas de software |
| [`02_pruebas_unitarias`](02_pruebas_unitarias) | 2. Codificación de pruebas unitarias con pytest |
| [`03_valores_prueba`](03_valores_prueba) | 3. Valores de prueba |
| [`04_pruebas_combinatorias`](04_pruebas_combinatorias) | 4. Pruebas combinatorias |
| [`05_combinatorias_practica`](05_combinatorias_practica) | 5. Pruebas combinatorias en la práctica |
| [`06_cobertura_codigo`](06_cobertura_codigo) | 6. Cobertura del código |
| [`07_mutacion`](07_mutacion) | 7. Pruebas de mutación |
| [`08_pruebas_basadas_en_propiedades`](08_pruebas_basadas_en_propiedades) | 8. Pruebas basadas en propiedades |
| [`09_integracion_sistema`](09_integracion_sistema) | 9. Pruebas de integración y de sistema |
| [`10_pruebas_devops`](10_pruebas_devops) | 10. Las pruebas en DevOps |
| [`11_de_las_pruebas_a_la_ia`](11_de_las_pruebas_a_la_ia) | 11. Relación entre las pruebas de software y la IA generativa |
| [`12_python_minimo`](12_python_minimo) | Apéndice B. El Python que necesita para entender este libro |

El fichero `README.md` de cada carpeta indica a qué listado del libro corresponde cada programa.

## Instalar Python

Las instrucciones están pensadas para Windows. Lo que cambia en Ubuntu y en macOS se indica al final de cada apartado.

Se necesita Python 3.12 o una versión posterior. Es gratuito. Para saber si ya está instalado, abra un terminal (menú Inicio > **Terminal**) y escriba:

   ```
   python --version
   ```

Si no aparece el número de versión, o es una versión anterior, instálelo:

- **Windows.** Descargue el instalador (*Python install manager*) de [python.org/downloads](https://www.python.org/downloads/) y ábralo, o instálelo desde la [Microsoft Store](https://apps.microsoft.com/detail/9NQ7512CXL7T). Después, abra un terminal nuevo y escriba `python`. Para salir de Python, escriba `exit()`.
- **Ubuntu.** Python suele venir instalado, pero el comando se llama `python3`. Si falta algo, escriba `sudo apt install python3 python3-venv python3-pip`.
- **macOS.** Descargue el instalador de [python.org/downloads](https://www.python.org/downloads/), ábralo y siga los pasos. El comando también se llama `python3`.

Para terminar, compruebe la versión con el mismo comando del principio.

## Puesta en marcha

1. Guarde el código en la carpeta `C:\pruebas_de_software`, que es la que se utiliza en las explicaciones. Hay dos formas de hacerlo:

   - Descargue el [repositorio](https://github.com/rheradio/pruebas_de_software) (**Code** > **Download ZIP**), descomprímalo y copie su contenido en esa carpeta, de modo que `requirements.txt` quede directamente dentro de ella.
   - Clónelo con git:

     ```
     git clone https://github.com/rheradio/pruebas_de_software.git C:\pruebas_de_software
     ```

   En Ubuntu y macOS, puede guardarlo en `~/pruebas_de_software`.

2. Abra PowerShell como administrador: en el menú Inicio de Windows 11, escriba `powershell` y seleccione **Ejecutar como administrador**. Después, entre en la carpeta:

   ```
   cd C:\pruebas_de_software
   ```

   Los permisos de administrador son una precaución: en algunos equipos, solo un administrador puede escribir fuera de la carpeta del usuario. Para ejecutar después las pruebas basta un terminal normal: abra la carpeta en el Explorador de archivos, pulse con el botón derecho en una zona vacía y elija **Abrir en Terminal**. En Ubuntu y macOS no hacen falta esos permisos.

3. Cree un entorno virtual y actívelo:

   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```

   Cuando está activado, `(.venv)` aparece al principio de la línea. Si Windows responde que la ejecución de scripts está deshabilitada en el sistema, escriba este comando, que solo hace falta una vez, y repita la activación:

   ```
   Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

   En Ubuntu y macOS, los dos comandos son:

   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Con el entorno activado, `python` funciona en todos los sistemas.

4. Instale las librerías:

   ```
   pip install -r requirements.txt
   ```

   Este comando instala todas las librerías del libro (véase la tabla siguiente).

5. Desde `C:\pruebas_de_software`, entre en un proyecto y ejecute sus pruebas:

   ```
   cd 04_pruebas_combinatorias\ejemplos
   pytest tests/test_etiquetas.py
   ```

   Windows separa las carpetas con `\`. En Ubuntu y macOS, el primer comando es `cd 04_pruebas_combinatorias/ejemplos`. El segundo no cambia, porque pytest admite la barra `/` en todos los sistemas.

Ejecute `pytest` siempre dentro de `ejemplos` o de `ejercicios` (o de `tienda`, en el Tema 10), no desde la carpeta principal: cada una es un proyecto distinto y usa los mismos nombres de carpeta.

El entorno virtual se activa cada vez que se abre un terminal (segunda línea del paso 3).

## Librerías

El fichero `requirements.txt` contiene las versiones con las que se han obtenido los resultados del libro, con Python 3.12. Para utilizar una sola librería en otro proyecto, active su entorno virtual y escriba el comando de la tabla.

| Librería | Para qué se utiliza | Temas | Instalación |
|---|---|---|---|
| pytest | Escribir y ejecutar las pruebas | Todos | `pip install pytest` |
| pytest-timeout | Detener las pruebas que no terminan | 2, 3 y 7 | `pip install pytest-timeout` |
| allpairspy | Generar parejas de valores | 4 | `pip install allpairspy` |
| pytest-cov | Medir la cobertura del código | 6 | `pip install pytest-cov` |
| pymcdc | Medir la cobertura MC/DC | 6 | `pip install pymcdc` |
| diff-cover | Medir la cobertura de un cambio | 6 y 10 | `pip install diff-cover` |
| pytest-gremlins | Pruebas de mutación | 7 | `pip install pytest-gremlins` |
| hypothesis | Pruebas basadas en propiedades | 8 y 10 | `pip install hypothesis` |
| flask | Crear las aplicaciones web que se prueban | 8, 9 y 10 | `pip install flask` |
| requests | Enviar peticiones a una API | 9 | `pip install requests` |
| pytest-playwright | Probar desde el navegador | 9 y 10 | `pip install pytest-playwright` |
| pytest-testmon | Elegir las pruebas que afecta un cambio | 10 | `pip install pytest-testmon` |
| ruff | Analizar el código sin ejecutarlo | 10 | `pip install ruff` |
| pip-audit | Buscar vulnerabilidades en las librerías | 10 | `pip install pip-audit` |
| scikit-learn | Entrenar el modelo que se prueba | 11 | `pip install scikit-learn` |

El Tema 8 menciona dos extensiones opcionales de hypothesis, que no están en `requirements.txt`: `pip install "hypothesis[fuzz]"` (*fuzzing* guiado por cobertura) y `pip install "hypothesis[crosshair]"` (ejecución simbólica).

## Hay pruebas que fallan, y es lo previsto

Muchas pruebas descubren los defectos que contienen los programas. El `README.md` de cada tema indica cuántas deben superarse y cuántas deben fallar.

## ACTS

Los juegos de pruebas ya están generados en las carpetas `acts`, de modo que ACTS no es necesario para ejecutar las pruebas. Para volver a generarlos o crear otros:

1. Compruebe que el ordenador tiene instalado un intérprete de Java, porque ACTS lo requiere:

   ```
   java -version
   ```

   Si no aparece el número de versión, descárguelo gratuitamente de la página de [Adoptium](https://adoptium.net/es/) e instálelo. Sirve cualquier versión reciente.

2. Solicite ACTS en la [página del NIST](https://csrc.nist.gov/projects/automated-combinatorial-testing-for-software/downloadable-tools) y copie el fichero `.jar` en la carpeta `acts`.
3. Desde esa carpeta, escriba, por ejemplo:

   ```
   java -Ddoi=2 -Doutput=csv -jar acts_cmd_2.92.jar ActsConsoleManager etiquetas.txt etiquetas_t2.csv
   ```

## Licencia

El código de este repositorio se distribuye con la [licencia MIT](LICENSE): se puede utilizar, modificar y redistribuir libremente, siempre que se conserve el aviso de derechos de autor. La licencia no se extiende al texto del libro ni a ACTS, que se solicita al NIST.

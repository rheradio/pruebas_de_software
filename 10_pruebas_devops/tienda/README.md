# La tienda de etiquetas, con integración continua

Es el proyecto completo de la Sección 10.5. Contiene la tienda, sus pruebas y dos procesos de GitHub Actions, en la carpeta `.github/workflows`:

| Proceso | Cuándo se ejecuta | Qué hace |
|---|---|---|
| `pruebas.yml` | Con cada cambio | Análisis estático, pruebas de humo, pruebas rápidas con cobertura, revisión de las librerías y pruebas del navegador |
| `noche.yml` | A las 3:00 (UTC) | Pruebas rápidas en 12 plataformas, con 10 000 ejemplos de Hypothesis por propiedad |

## En GitHub

GitHub solo lee la carpeta `.github` si está en la raíz del repositorio, por lo que este proyecto necesita uno propio.

1. Cree un repositorio vacío en GitHub. Si es público, los procesos no tienen coste.
2. Copie en él el contenido de esta carpeta, incluida `.github`, que algunos sistemas ocultan.
3. Envíe los ficheros: `git add .`, `git commit -m "Tienda"` y `git push`.
4. Abra la pestaña *Actions*. El proceso `pruebas` se detiene en las pruebas rápidas, porque `codigo_a_probar/precios.py` contiene la regresión de la Sección 10.3.
5. Copie `solucion/precios.py` en `codigo_a_probar/precios.py` y envíe el cambio. El proceso termina sin errores.

Para ejecutar `noche.yml` sin esperar a la madrugada, añada una línea con `workflow_dispatch:` debajo de `on:`, a la misma altura que `schedule:`. Aparecerá el botón *Run workflow*.

## En el ordenador

```
pip install -r requirements.txt
playwright install chromium
ruff check --select F,B
pytest -m humo
pytest -k importe
pytest -m "not navegador" --cov=codigo_a_probar --cov-fail-under=80
pip-audit -r requirements.txt
pytest -m navegador
pytest -m "not navegador" --hypothesis-profile=noche
```

La tienda se puede utilizar a mano con `flask --app codigo_a_probar.tienda run`, en <http://127.0.0.1:5000>. El presupuesto para los colegios está en `/colegios/5`, donde el 5 es el número de paquetes.

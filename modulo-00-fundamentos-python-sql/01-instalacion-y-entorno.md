# 0.1: Instalación y entorno

**Concepto:** dejar tu computadora lista para programar en Python y trabajar con datos. Esta sección es puramente práctica: instalás herramientas, verificás que todo funcione y pasás a la siguiente.

> ▶ [Siguiente: 0.2 Fundamentos de Python](02-fundamentos-python.md)

---

## ¿Por qué Python?

Python es el lenguaje más usado en análisis de datos. No es casualidad: combina tres cosas que un analista necesita todos los días:

1. **Sintaxis que se lee como texto.** Escribís menos código que en otros lenguajes, y lo que escribís se entiende de un vistazo. Esto importa cuando estás explorando datos y necesitás probar ideas rápido.

2. **Librerías maduras.** pandas para manipular tablas, matplotlib y seaborn para visualizar, scipy para estadística. Todas gratuitas, todas mantenidas por comunidades enormes, todas con décadas de documentación.

3. **La misma herramienta para todo el flujo.** Con Python leés un CSV, lo limpiás, lo analizás, hacés un gráfico y exportás un informe. No cambiás de programa en cada paso.

Empresas como Google, Netflix, Spotify, Amazon y la NASA usan Python en sus equipos de datos. No es un lenguaje de juguete: es producción.

---

## Instalar Python 3

Vas a instalar Python 3.12 o superior. Si ya tenés Python instalado, abrí una terminal y escribí `python3 --version`. Si ves `Python 3.12.x` o `Python 3.13.x`, podés saltear esta sección.

### Windows

1. Entrá a [python.org/downloads](https://python.org/downloads). El sitio detecta tu sistema operativo y te ofrece el instalador correcto.
2. Descargá el instalador y ejecutalo.
3. **Antes de hacer clic en "Install Now", marcá la casilla *Add Python to PATH*.** Esto es crítico: si no la marcás, Windows no va a encontrar Python cuando lo invoques desde la terminal. La casilla suele estar abajo, a veces en gris claro — revisá que tenga el tilde.
4. Hacé clic en "Install Now" y esperá a que termine.
5. Abrí una terminal: presioná `Win + R`, escribí `cmd` y presioná Enter.
6. Escribí `python --version`. Deberías ver algo como `Python 3.12.4`.

> **¿Qué es PATH?** Es una lista de carpetas donde Windows busca programas cuando escribís un comando. Si la carpeta de Python no está en PATH, escribir `python` en la terminal da "command not found". El instalador se encarga de agregarlo si marcás la casilla.

Si ves un error, cerrá y volvé a abrir la terminal. A veces la terminal vieja no reconoce los cambios de PATH hasta que la reiniciás.

### macOS

En macOS hay dos caminos. El más limpio es con Homebrew:

1. Si no tenés Homebrew, abrí la terminal y pegá el comando que aparece en [brew.sh](https://brew.sh). Homebrew es un gestor de paquetes: instala, actualiza y desinstala programas desde la terminal sin tener que bajar instaladores uno por uno.
2. Con Homebrew listo: `brew install python@3.12`
3. Verificá: `python3 --version`. Deberías ver `Python 3.12.x`.

El otro camino es bajar el instalador de [python.org](https://python.org/downloads) y ejecutarlo como cualquier aplicación. Funciona, pero actualizar Python después es más engorroso que con Homebrew.

> **¿Por qué `python3` y no `python`?** En macOS, `python` solo (sin el 3) apunta a Python 2.7, una versión vieja que viene preinstalada y que **no** debés usar. Siempre escribí `python3`.

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

En la mayoría de las distribuciones Python 3 ya viene instalado. `apt update` refresca la lista de paquetes disponibles, y `apt install` agrega pip (el instalador de paquetes de Python) y venv (para entornos virtuales, que vemos en un rato).

---

## Instalar Visual Studio Code (VS Code)

Un editor de código es el programa donde vas a escribir y ejecutar tus scripts. La recomendación para este curso es **Visual Studio Code**: es gratuito, liviano, y tiene extensiones que lo convierten en un entorno profesional de análisis de datos.

1. Descargalo de [code.visualstudio.com](https://code.visualstudio.com).
2. Instalalo normalmente (en macOS, arrastrá el ícono a la carpeta Aplicaciones).
3. Abrilo. Vas a ver una barra lateral izquierda con íconos. El quinto ícono (cuatro cubos) es la pestaña de **Extensiones**. También podés abrirla con `Ctrl+Shift+X` (Windows/Linux) o `Cmd+Shift+X` (macOS).
4. Buscá e instalá estas dos extensiones:

| Extensión | Autor | ¿Para qué sirve? |
|---|---|---|
| **Python** | Microsoft | Autocompletado inteligente, depuración, ejecución de scripts, selección de intérprete. |
| **Jupyter** | Microsoft | Ejecutar notebooks `.ipynb` dentro de VS Code, con celdas interactivas. |

Después de instalar ambas, VS Code te va a pedir que recargues la ventana. Hacelo.

**¿Qué es un notebook de Jupyter?** Es un archivo `.ipynb` que mezcla código, gráficos y texto en un solo documento. Imaginate una hoja donde escribís una pregunta, abajo ejecutás código que la responde, y el gráfico aparece incrustado al lado. Para análisis exploratorio —cuando estás conociendo los datos y todavía no sabés qué preguntas hacer— es mucho más ágil que un script tradicional.

En este curso trabajamos con scripts `.py` y con notebooks `.ipynb`. Las secciones prácticas te dicen cuál usar.

**Alternativa:** Si preferís no usar VS Code, podés instalar Jupyter Notebook standalone:

```bash
pip install notebook
jupyter notebook
```

Esto abre una interfaz en el navegador. Es perfectamente válido. El curso asume VS Code como estándar porque integra editor, terminal y notebooks en la misma ventana.

---

## Crear y activar un entorno virtual

Este es uno de esos pasos que muchos tutoriales omiten y que después te genera dolores de cabeza. Prestale atención.

### El problema que resuelve

Imaginate que empezás un proyecto y necesitás pandas versión 2.0. Lo instalás. Seis meses después, empezás otro proyecto que necesita pandas 1.5 porque usa una función que cambiaron en la versión 2.0. Si instalaste todo en el mismo Python global, estás en problemas: no podés tener dos versiones de la misma librería.

Un **entorno virtual** es una carpeta aislada que tiene su propia copia de Python y sus propias librerías. Cada proyecto tiene su entorno. Lo que instalás en uno no afecta a los demás. Es como darle a cada proyecto su propia caja de herramientas.

**Regla de oro: un entorno virtual por proyecto. Siempre.**

### Crear el entorno

Abrí una terminal en la carpeta de tu proyecto (en VS Code: `Terminal > New Terminal`). Ejecutá:

```bash
python3 -m venv .venv
```

Esto crea una carpeta llamada `.venv` (el punto al principio la hace oculta en macOS/Linux). Adentro está Python, pip, y espacio vacío para tus librerías.

- `python3` invoca Python.
- `-m venv` ejecuta el módulo `venv` (viene incluido en Python, no hay que instalar nada).
- `.venv` es el nombre de la carpeta. Podés llamarla como quieras, pero `.venv` es la convención.

### Activarlo

El entorno existe pero no está *activo*. Activarlo significa decirle a tu terminal "de ahora en adelante, usá el Python y las librerías de esta carpeta". El comando depende de tu sistema operativo:

```bash
# macOS / Linux:
source .venv/bin/activate

# Windows (Command Prompt):
.venv\Scripts\activate

# Windows (PowerShell):
.venv\Scripts\Activate.ps1
```

Cuando el entorno está activo, ves `(.venv)` al principio de la línea en la terminal:

```
(.venv) usuario@computadora proyecto %
```

Ese prefijo es tu confirmación visual: todo lo que instales ahora va a parar a `.venv`.

### Desactivarlo

```bash
deactivate
```

El prefijo desaparece. Volviste al Python global.

### Buenas prácticas con el entorno virtual

1. **Nunca hagas commit de la carpeta `.venv`.** Es grande, depende de tu sistema operativo, y cualquiera puede recrearla con `pip install`. Agregá `.venv/` a tu `.gitignore`.
2. **Activá el entorno apenas abrís el proyecto.** En VS Code, si seleccionás el intérprete de `.venv` (`Ctrl+Shift+P` → "Python: Select Interpreter"), el editor lo activa automáticamente al abrir una terminal nueva.
3. **Si algo falla, borrá `.venv` y crealo de nuevo.** No perdés código. Solo lleva 30 segundos.

---

## Instalar las librerías del curso

Con el entorno virtual **activado** (ves `(.venv)` en la terminal), ejecutá:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

**pip** es el instalador de paquetes de Python. Lee el nombre de la librería, la busca en [PyPI](https://pypi.org) (el repositorio público de paquetes de Python), la descarga y la instala en tu entorno activo. Sin entorno activo, la instala en el Python global — y ahí empiezan los problemas que mencioné antes.

### ¿Qué hace cada librería?

| Librería | Rol en tu caja de herramientas | ¿Cuándo la usás? |
|---|---|---|
| **pandas** | La navaja suiza del analista. Lee archivos (CSV, Excel, JSON, SQL), limpia datos, los transforma, los agrupa, los resume. | Cada vez que tocás datos tabulares. |
| **numpy** | Cálculo numérico rápido con arreglos multidimensionales. Es el motor que mueve a pandas por debajo. | Operaciones matemáticas, generación de datos sintéticos, álgebra lineal. |
| **matplotlib** | La biblioteca base para gráficos en Python. Controlás cada píxel si querés. | Gráficos de línea, barra, dispersión, histogramas. |
| **seaborn** | Gráficos estadísticos con menos código y mejor estética por defecto. Construida sobre matplotlib. | Gráficos más complejos (boxplots, violin plots, heatmaps) con una sola línea. |
| **scipy** | Funciones estadísticas avanzadas: pruebas de hipótesis, distribuciones de probabilidad, regresiones. | Cuando `describe()` no alcanza y necesitás estadística inferencial. |

### Verificar que todo funciona

Creá un archivo `prueba_entorno.py` con esto:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats

print("pandas:", pd.__version__)
print("numpy:", np.__version__)
print("scipy:", stats.__version__)
print("¡Entorno listo!")
```

Ejecutalo. En VS Code, abrí el archivo y presioná el botón ▶ (arriba a la derecha) o `Ctrl+F5`. En la terminal, `python prueba_entorno.py`.

Si ves los números de versión sin errores, tu entorno está listo. Si no, revisá la tabla de abajo.

### Si algo falla

| Problema | Causa probable | Solución |
|---|---|---|
| `pip: command not found` | pip no está instalado | `python3 -m ensurepip --upgrade` |
| `ModuleNotFoundError: No module named 'pandas'` | Entorno virtual no activado | Activá `.venv` primero, después `pip install` |
| `pip install` da error de permisos | Estás instalando fuera del venv | Creá y activá el entorno virtual antes de instalar |
| VS Code no reconoce Python | Intérprete incorrecto seleccionado | `Ctrl+Shift+P` → "Python: Select Interpreter" → elegí el que está en `.venv/bin/python` |
| `python` no se reconoce en Windows | PATH no configurado | Reinstalá Python marcando "Add Python to PATH" |
| `python3` no se reconoce en macOS | Python no instalado o mal enlazado | `brew install python@3.12` |

---

## Organización de archivos sugerida

Para este módulo, creá una carpeta de trabajo. La estructura recomendada:

```
modulo-00/
├── .venv/                  (entorno virtual — no se versiona)
├── prueba_entorno.py
├── prueba_python.py
├── prueba_pandas.py
├── ventas.csv              (lo creás en la sección 0.3)
├── prueba_graficos.py
├── negocio.db              (lo creás en la sección 0.5)
├── prueba_sql.py
├── checkpoint_pandas.py
└── checkpoint_sql.py
```

---

## Verificación

Abrí VS Code, creá un archivo `prueba_entorno.py` con el código de verificación de arriba, y ejecutalo. Si ves los números de versión, **pasá a la sección 0.2**.

---

▶ [Siguiente: 0.2 Fundamentos de Python](02-fundamentos-python.md)

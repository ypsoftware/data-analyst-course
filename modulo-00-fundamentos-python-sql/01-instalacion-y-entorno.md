# 0.1: Instalación y entorno

**Concepto:** dejar tu computadora lista para programar en Python y trabajar con datos.

> ▶ [Siguiente: 0.2 Fundamentos de Python](02-fundamentos-python.md)

---

## Instalar Python 3

### Windows

1. Entrá a [python.org/downloads](https://python.org/downloads) y descargá el instalador para Windows.
2. Ejecutalo. **Importante:** marcá la casilla *Add Python to PATH* antes de hacer clic en Install Now.
3. Abrí una terminal: presioná `Win + R`, escribí `cmd` y presioná Enter.
4. Escribí `python --version`. Deberías ver algo como `Python 3.12.x`.

### macOS

1. La forma más limpia es con [Homebrew](https://brew.sh). Si no lo tenés, abrilo en la terminal y pega el comando de instalación de la página.
2. Con Homebrew listo: `brew install python@3.12`
3. Verificá: `python3 --version`. Deberías ver `Python 3.12.x`.

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

---

## Instalar un editor

La recomendación para este curso es **Visual Studio Code** (gratuito, liviano, con excelente soporte para Python y Jupyter).

1. Descargalo de [code.visualstudio.com](https://code.visualstudio.com).
2. Instalalo normalmente.
3. Abrilo. Andá a la pestaña de extensiones (`Ctrl+Shift+X` o icono de cubos en la barra izquierda).
4. Buscá e instalá:
   - **Python** (de Microsoft) — autocompletado, depuración, ejecución.
   - **Jupyter** (de Microsoft) — ejecutar notebooks `.ipynb` dentro de VS Code.

**Alternativa:** Si preferís no usar VS Code, podés instalar Jupyter Notebook standalone:

```bash
pip install notebook
jupyter notebook
```

En este curso asumimos VS Code como entorno estándar.

---

## Crear y activar un entorno virtual

Un entorno virtual es una carpeta aislada donde instalás las librerías de tu proyecto sin afectar al resto del sistema. **Siempre** usá uno por proyecto.

```bash
# Crear el entorno (la carpeta .venv)
python3 -m venv .venv

# Activarlo
# macOS / Linux:
source .venv/bin/activate

# Windows (cmd):
.venv\Scripts\activate

# Windows (PowerShell):
.venv\Scripts\Activate.ps1
```

Cuando el entorno está activo, ves `(.venv)` al principio de la línea en la terminal. Para desactivarlo:

```bash
deactivate
```

---

## Instalar las librerías del curso

Con el entorno virtual **activado**, ejecutá:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

**¿Qué es cada una?**

| Librería | ¿Para qué sirve? |
|---|---|
| **pandas** | La navaja suiza del analista. Lee, limpia, transforma y analiza datos tabulares. |
| **numpy** | Operaciones numéricas rápidas con arreglos multidimensionales. pandas se apoya en numpy. |
| **matplotlib** | La biblioteca base para hacer gráficos en Python. |
| **seaborn** | Gráficos estadísticos más bonitos y con menos código, construida sobre matplotlib. |
| **scipy** | Funciones estadísticas avanzadas (pruebas de hipótesis, distribuciones, etc.). |

---

## Verificación: ¿está todo bien instalado?

Abrí VS Code, creá un archivo `prueba_entorno.py` con esto:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats

print("pandas:", pd.__version__)
print("numpy:", np.__version__)
print("scipy:", stats.__version__)
```

Ejecutalo (botón ▶ o `Ctrl+F5`). Si ves los números de versión sin errores, **tu entorno está listo**.

---

## Si algo falla

| Problema | Causa probable | Solución |
|---|---|---|
| `pip: command not found` | pip no instalado | `python3 -m ensurepip --upgrade` |
| `ModuleNotFoundError: No module named 'pandas'` | Entorno virtual no activado | Activá `.venv` primero, luego `pip install` |
| Error de permisos en macOS/Linux | Instalando fuera del venv | Creá y activá el entorno virtual antes de instalar |
| VS Code no reconoce Python | Path incorrecto | `Ctrl+Shift+P` → "Python: Select Interpreter" → elegí el de `.venv` |

---

## Verificación

Abrí VS Code, creá un archivo `prueba_entorno.py` con el código de verificación de arriba, y ejecutalo. Si ves los números de versión, **pasá a la sección 0.2**.

---

▶ [Siguiente: 0.2 Fundamentos de Python](02-fundamentos-python.md)

# 0.4: Primer contacto con matplotlib

**Concepto:** crear gráficos de línea, barra, histograma y dispersión, personalizarlos y guardarlos como imagen. Esta sección te da lo mínimo para visualizar datos; en los Módulos 11 y 12 vas a profundizar en diseño y comunicación visual.

> ⬅ [Anterior: 0.3 Pandas](03-pandas.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.5 SQL y SQLite](05-sql-y-sqlite.md)

---

## ¿Qué es matplotlib?

matplotlib es la biblioteca de visualización más antigua y extendida de Python. Fue creada por John Hunter en 2003 para replicar las capacidades gráficas de MATLAB dentro de Python. Hoy es el motor que usan seaborn, pandas (`.plot()`), y muchas otras herramientas de visualización.

Su filosofía es darte **control total**. Podés ajustar cada píxel de un gráfico: el grosor de una línea, la posición de una etiqueta, la transparencia de un punto. El costo de ese control es que a veces necesitás más líneas de código que con alternativas de alto nivel. En este curso usamos la API de *axes* (eje), que es la más flexible y la que vas a ver en código profesional.

---

## El lienzo: `Figure` y `Axes`

Antes de dibujar nada, necesitás entender estos dos objetos:

| Objeto | ¿Qué es? | Analogía |
|---|---|---|
| **Figure** (`fig`) | El lienzo completo. Puede contener uno o varios gráficos. | La hoja de papel donde dibujás. |
| **Axes** (`ax`) | Un gráfico individual dentro del lienzo. Tiene ejes X e Y, título, leyenda. | Cada uno de los gráficos en la hoja. |

Hay dos formas de crear gráficos en matplotlib:

```python
import matplotlib.pyplot as plt

# Forma 1: interfaz pyplot (rápida, implícita, limitada)
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("Título")
plt.show()

# Forma 2: interfaz orientada a objetos (recomendada, explícita, control total)
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 6])
ax.set_title("Título")
plt.show()
```

La primera forma (`plt.plot()`) es más corta pero asume que tenés una sola figura activa. Si querés crear varios gráficos en paralelo, o guardar uno mientras mostrás otro, se vuelve confusa.

La segunda forma (`fig, ax = plt.subplots()`) es **explícita**: creás una figura y un axes, y trabajás directamente sobre ellos. Es la que vas a usar en todo el curso.

> `plt.subplots()` devuelve una tupla `(fig, ax)`. El desempaquetado automático `fig, ax = plt.subplots()` es la forma idiomática.

---

## Gráfico de línea

El gráfico de línea conecta puntos con segmentos rectos. Es ideal para mostrar tendencias a lo largo del tiempo o secuencias ordenadas.

```python
import matplotlib.pyplot as plt

meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas = [1200, 1350, 1100, 1600, 1500, 1800]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, ventas, marker="o", color="steelblue", linewidth=2)
ax.set_title("Ventas mensuales — Primer semestre")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas ($)")
ax.grid(True, linestyle="--", alpha=0.5)
plt.show()
```

**¿Qué hace cada parte?**

- `figsize=(8, 4)`: tamaño de la figura en pulgadas (ancho, alto). Ajustalo hasta que se vea bien.
- `marker="o"`: dibuja un círculo en cada punto de datos. Otros markers: `"s"` (cuadrado), `"^"` (triángulo), `"d"` (diamante), `"."` (punto chico).
- `color="steelblue"`: matplotlib acepta nombres de color en inglés (`"red"`, `"green"`, `"navy"`, `"coral"`, `"steelblue"`) y códigos hexadecimales (`"#2196F3"`).
- `linewidth=2`: grosor de la línea en puntos.
- `ax.grid(True)`: activa la cuadrícula. `linestyle="--"` la hace punteada, `alpha=0.5` la vuelve semitransparente.

### Ejemplo: comparar dos líneas

```python
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas_2024 = [1200, 1350, 1100, 1600, 1500, 1800]
ventas_2025 = [1300, 1450, 1250, 1750, 1680, 1950]

fig, ax = plt.subplots(figsize=(8, 4))

# Dos líneas en el mismo gráfico
ax.plot(meses, ventas_2024, marker="o", label="2024",
        color="steelblue", linewidth=2)
ax.plot(meses, ventas_2025, marker="s", label="2025",
        color="coral", linewidth=2)

ax.set_title("Comparación de ventas: 2024 vs 2025")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas ($)")
ax.legend()              # muestra los labels definidos en cada plot
ax.grid(True, linestyle="--", alpha=0.5)
plt.show()
```

Para que `ax.legend()` funcione, cada `plot()` debe incluir `label="..."`. La leyenda aparece automáticamente en la mejor ubicación, pero podés forzarla con `loc="upper left"`, `loc="lower right"`, etc.

---

## Gráfico de barras

Para comparar cantidades entre categorías discretas (no secuenciales). Las barras representan la magnitud de cada categoría.

```python
categorias = ["Tecnología", "Hogar", "Ropa", "Alimentos"]
ganancias = [45000, 28000, 32000, 38000]

fig, ax = plt.subplots()
ax.bar(categorias, ganancias, color=["#2196F3", "#4CAF50", "#FF9800", "#F44336"])
ax.set_title("Ganancias por categoría")
ax.set_ylabel("Ganancias ($)")
plt.show()
```

**Barras horizontales** (`barh`): útiles cuando las etiquetas de categoría son largas y no entran bien en el eje X.

```python
fig, ax = plt.subplots()
ax.barh(categorias, ganancias, color="#2196F3")
ax.set_xlabel("Ganancias ($)")
ax.set_title("Ganancias por categoría")
plt.show()
```

### Ejemplo: barras agrupadas

Para comparar dos variables por categoría, ponemos barras lado a lado:

```python
import numpy as np

categorias = ["Ene", "Feb", "Mar", "Abr"]
ingresos = [5000, 5200, 4800, 6100]
gastos = [3200, 3400, 3100, 3900]

x = np.arange(len(categorias))   # [0, 1, 2, 3] — posiciones base
ancho = 0.35

fig, ax = plt.subplots(figsize=(8, 5))

# Desplazamos cada conjunto de barras media anchura a izquierda y derecha
ax.bar(x - ancho/2, ingresos, ancho, label="Ingresos", color="steelblue")
ax.bar(x + ancho/2, gastos, ancho, label="Gastos", color="coral")

ax.set_title("Ingresos vs Gastos mensuales")
ax.set_ylabel("Monto ($)")
ax.set_xticks(x)
ax.set_xticklabels(categorias)   # reemplaza 0,1,2,3 por nombres de meses
ax.legend()
plt.show()
```

La técnica es: definimos posiciones base (`x = [0, 1, 2, 3]`), un ancho para cada barra, y desplazamos la barra de ingresos `ancho/2` a la izquierda y la de gastos `ancho/2` a la derecha.

---

## Histograma

Un histograma muestra cómo se distribuye una variable numérica: divide el rango de valores en intervalos (bins) y cuenta cuántos datos caen en cada uno. Responde preguntas como "¿los valores se concentran cerca de la media o están dispersos?", "¿hay dos picos (distribución bimodal)?", "¿la cola es larga hacia la derecha?".

```python
import numpy as np

# Generar 1000 edades con distribución normal
np.random.seed(42)
edades = np.random.normal(loc=35, scale=10, size=1000).astype(int)

fig, ax = plt.subplots()
ax.hist(edades, bins=20, color="steelblue", edgecolor="white")
ax.set_title("Distribución de edades de clientes")
ax.set_xlabel("Edad")
ax.set_ylabel("Frecuencia (cantidad de clientes)")
plt.show()
```

**El parámetro `bins` controla el nivel de detalle:**

- **Pocos bins** (5-10): ves la forma general pero perdés detalle.
- **Muchos bins** (50-100): ves cada fluctuación pero el ruido puede ocultar la tendencia.
- **Regla práctica:** empezá con 20-30 bins y ajustá según lo que veas. Si el histograma parece un peine (muchas barras finas y erráticas), bajá los bins. Si parece un solo bloque, subilos.

### Ejemplo: comparar dos distribuciones

```python
np.random.seed(42)
grupo_a = np.random.normal(50, 10, 500)   # media 50, desvío 10
grupo_b = np.random.normal(55, 12, 500)   # media 55, desvío 12

fig, ax = plt.subplots()
ax.hist(grupo_a, bins=25, alpha=0.6, label="Grupo A", color="steelblue")
ax.hist(grupo_b, bins=25, alpha=0.6, label="Grupo B", color="coral")
ax.set_title("Comparación de dos distribuciones")
ax.set_xlabel("Valor")
ax.set_ylabel("Frecuencia")
ax.legend()
plt.show()
```

`alpha=0.6` hace los histogramas semitransparentes. Sin transparencia, el segundo histograma tapa al primero donde se superponen. Con transparencia, ves las zonas de solapamiento como un color mezclado.

---

## Gráfico de dispersión (scatter plot)

El scatter plot es la herramienta fundamental para explorar la relación entre **dos variables numéricas**. Cada punto del gráfico representa una observación; su posición en X es el valor de una variable y su posición en Y es el valor de la otra.

```python
np.random.seed(42)
n = 100

# Simular relación: a más publicidad, más ventas (con ruido aleatorio)
gasto_publicidad = np.random.uniform(100, 5000, n)
ventas_generadas = gasto_publicidad * 0.4 + np.random.normal(0, 200, n)

fig, ax = plt.subplots()
ax.scatter(gasto_publicidad, ventas_generadas, alpha=0.6, color="steelblue")
ax.set_title("Relación entre publicidad y ventas")
ax.set_xlabel("Gasto en publicidad ($)")
ax.set_ylabel("Ventas generadas ($)")
plt.show()
```

**¿Qué podés detectar con un scatter plot?**
- **Tendencia positiva:** los puntos suben hacia la derecha (a más X, más Y).
- **Tendencia negativa:** los puntos bajan hacia la derecha (a más X, menos Y).
- **Sin relación:** los puntos forman una nube sin dirección clara.
- **Valores atípicos (outliers):** puntos aislados lejos de la nube principal.
- **Relación no lineal:** los puntos forman una curva en vez de una recta.

### Ejemplo: scatter plot con color por categoría

```python
np.random.seed(42)
n = 60

# Simular datos de dos regiones con distinta relación capacitación→productividad
region_norte_x = np.random.uniform(20, 60, n)
region_norte_y = region_norte_x * 0.8 + np.random.normal(0, 5, n)
region_sur_x = np.random.uniform(30, 70, n)
region_sur_y = region_sur_x * 0.5 + np.random.normal(0, 5, n)

fig, ax = plt.subplots()
ax.scatter(region_norte_x, region_norte_y, alpha=0.6, label="Norte", color="steelblue")
ax.scatter(region_sur_x, region_sur_y, alpha=0.6, label="Sur", color="coral")
ax.set_title("Horas de capacitación vs Productividad por región")
ax.set_xlabel("Horas de capacitación")
ax.set_ylabel("Índice de productividad")
ax.legend()
plt.show()
```

En este ejemplo, la región Norte muestra una relación más fuerte (los puntos suben más empinados) que la región Sur. Un scatter plot con color por categoría te permite ver este tipo de diferencias de un vistazo.

### Variar tamaño y color según una tercera variable

```python
np.random.seed(42)
n = 50
x = np.random.uniform(10, 100, n)
y = x * 0.6 + np.random.normal(0, 10, n)
tamaños = np.random.uniform(20, 200, n)    # representan volumen de ventas
colores = np.random.uniform(0, 100, n)     # representan margen de ganancia

fig, ax = plt.subplots()
scatter = ax.scatter(x, y, s=tamaños, c=colores, alpha=0.6, cmap="viridis")
ax.set_title("Ventas, margen y volumen por producto")
ax.set_xlabel("Precio ($)")
ax.set_ylabel("Unidades vendidas")
cbar = plt.colorbar(scatter)
cbar.set_label("Margen de ganancia (%)")
plt.show()
```

- `s=tamaños`: cada punto tiene un tamaño proporcional a su volumen.
- `c=colores`: cada punto tiene un color según su margen.
- `cmap="viridis"`: escala de color (va de azul oscuro a amarillo).
- `plt.colorbar()`: agrega la barra de referencia de color.

---

## Guardar un gráfico como imagen

```python
fig.savefig("mi_grafico.png", dpi=150, bbox_inches="tight")
```

| Parámetro | Recomendación |
|---|---|
| `dpi=100` | Para pantalla (bien, archivo liviano) |
| `dpi=150` | Para informes digitales (buen balance calidad/peso) |
| `dpi=300` | Para impresión (alta calidad, archivo pesado) |
| `bbox_inches="tight"` | Casi siempre. Recorta el margen blanco sobrante. |

**Formatos recomendados:**

- **PNG** (`.png`): para informes, dashboards, presentaciones. Tamaño manejable, buena calidad.
- **PDF** (`.pdf`): vectorial, no se pixela al hacer zoom. Ideal para documentos académicos o impresión profesional.
- **SVG** (`.svg`): vectorial, editable con programas de diseño (Illustrator, Inkscape).

```python
fig.savefig("grafico.pdf", bbox_inches="tight")   # vectorial, sin pérdida
fig.savefig("grafico.png", dpi=150, bbox_inches="tight")  # raster, práctico
```

**Importante:** llamá a `savefig()` **antes** de `plt.show()`. `show()` puede limpiar la figura y `savefig()` guardaría un lienzo vacío.

---

## Personalización básica

Estos son los ajustes que vas a usar en prácticamente todo gráfico:

```python
fig, ax = plt.subplots(figsize=(10, 5))    # tamaño en pulgadas (ancho, alto)

ax.set_title("Título del gráfico", fontsize=14, fontweight="bold")
ax.set_xlabel("Etiqueta eje X", fontsize=11)
ax.set_ylabel("Etiqueta eje Y", fontsize=11)
ax.legend(loc="upper left", frameon=True, fancybox=True)
ax.grid(True, linestyle="--", alpha=0.4)
```

### Cambiar límites de los ejes

```python
ax.set_xlim(0, 100)       # el eje X va de 0 a 100
ax.set_ylim(0, None)      # el eje Y empieza en 0, el máximo se ajusta solo
```

### Rotar etiquetas del eje X (cuando son largas o muchas)

```python
ax.tick_params(axis="x", rotation=45)
```

### Anotar puntos específicos

```python
ax.annotate("Máximo histórico",
            xy=(5, 1800),          # punto a anotar
            xytext=(3, 1600),      # posición del texto
            arrowprops=dict(arrowstyle="->", color="gray"))
```

### Ejemplo: gráfico completamente personalizado

```python
import matplotlib.pyplot as plt
import numpy as np

meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas = [1200, 1350, 1100, 1600, 1500, 1800]
objetivo = [1300, 1300, 1300, 1300, 1300, 1300]

fig, ax = plt.subplots(figsize=(10, 5))

# Datos
ax.plot(meses, ventas, marker="o", color="steelblue", linewidth=2, label="Ventas reales")
ax.plot(meses, objetivo, linestyle="--", color="gray", linewidth=1.5, label="Objetivo")

# Destacar el valor máximo
max_idx = np.argmax(ventas)
ax.annotate(f"${ventas[max_idx]}",
            xy=(max_idx, ventas[max_idx]),
            xytext=(max_idx, ventas[max_idx] + 100),
            ha="center", fontweight="bold", color="steelblue")

# Formato
ax.set_title("Ventas mensuales vs Objetivo", fontsize=14, fontweight="bold")
ax.set_xlabel("Mes", fontsize=11)
ax.set_ylabel("Ventas ($)", fontsize=11)
ax.legend(loc="upper left")
ax.grid(True, linestyle="--", alpha=0.3)
ax.set_ylim(0, 2200)   # dejar espacio para la anotación

plt.tight_layout()
plt.show()
```

---

## Resumen: qué gráfico usar según tu pregunta

| Tu pregunta | Gráfico | Función | Lo que ves |
|---|---|---|---|
| ¿Cómo evolucionó X en el tiempo? | Línea | `ax.plot()` | Tendencia, subidas, bajadas |
| ¿Cómo se comparan A, B y C? | Barras | `ax.bar()` / `ax.barh()` | Magnitudes relativas |
| ¿Cómo se distribuye X? | Histograma | `ax.hist()` | Forma, centro, dispersión, outliers |
| ¿Qué relación hay entre X e Y? | Dispersión | `ax.scatter()` | Correlación, patrones, clusters |

---

## Verificación

Creá un archivo `prueba_graficos.py` que:

1. Lea el CSV `ventas.csv` con pandas.
2. Agrupe `venta_total` (creala como `cantidad * precio_unitario`) por región y haga un **gráfico de barras** con esa suma.
3. Haga un **histograma** de `cantidad`.
4. Haga un **scatter plot** de `precio_unitario` vs `cantidad`.
5. Guarde los tres gráficos como PNG (`barras.png`, `histograma.png`, `scatter.png`) con `dpi=150`.

Todos los gráficos deben tener título, etiquetas en los ejes, y grid suave.

Si los tres PNG se generan correctamente, **pasá a la sección 0.5**.

---

⬅ [Anterior: 0.3 Pandas](03-pandas.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.5 SQL y SQLite](05-sql-y-sqlite.md)

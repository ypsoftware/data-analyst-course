# 0.4: Primer contacto con matplotlib

**Concepto:** crear gráficos de línea, barra, histograma y dispersión, y guardarlos como imagen.

> ⬅ [Anterior: 0.3 Pandas](03-pandas.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.5 SQL y SQLite](05-sql-y-sqlite.md)

---

## El lienzo: `fig` y `ax`

Hay dos formas de crear gráficos. La diferencia importa:

```python
import matplotlib.pyplot as plt

# Forma simple (rápida pero limitada)
plt.plot([1, 2, 3], [4, 5, 6])
plt.show()

# Forma recomendada (control total)
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [4, 5, 6])
plt.show()
```

> `fig` (figura) es el lienzo completo. `ax` (axes) es el gráfico dentro del lienzo. La segunda forma (`fig, ax`) es la que vas a usar en todo el curso porque te da control fino sobre cada elemento.

---

## Gráfico de línea

Ideal para mostrar tendencias a lo largo del tiempo o secuencias ordenadas.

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

- `marker="o"`: pone un punto en cada dato.
- `linewidth=2`: grosor de la línea.
- `grid()`: agrega cuadrícula de fondo. `alpha=0.5` la hace tenue.

### Ejemplo: comparar dos líneas

```python
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun"]
ventas_2024 = [1200, 1350, 1100, 1600, 1500, 1800]
ventas_2025 = [1300, 1450, 1250, 1750, 1680, 1950]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(meses, ventas_2024, marker="o", label="2024", color="steelblue", linewidth=2)
ax.plot(meses, ventas_2025, marker="s", label="2025", color="coral", linewidth=2)
ax.set_title("Comparación de ventas: 2024 vs 2025")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas ($)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.5)
plt.show()
```

---

## Gráfico de barra

Para comparar cantidades entre categorías.

```python
categorias = ["Tecnología", "Hogar", "Ropa", "Alimentos"]
ganancias = [45000, 28000, 32000, 38000]

fig, ax = plt.subplots()
ax.bar(categorias, ganancias, color=["#2196F3", "#4CAF50", "#FF9800", "#F44336"])
ax.set_title("Ganancias por categoría")
ax.set_ylabel("Ganancias ($)")
plt.show()
```

**Gráfico de barra horizontal** (útil cuando las etiquetas son largas):

```python
fig, ax = plt.subplots()
ax.barh(categorias, ganancias, color="#2196F3")
ax.set_xlabel("Ganancias ($)")
ax.set_title("Ganancias por categoría")
plt.show()
```

### Ejemplo: barras agrupadas

```python
import numpy as np

categorias = ["Ene", "Feb", "Mar", "Abr"]
ingresos = [5000, 5200, 4800, 6100]
gastos = [3200, 3400, 3100, 3900]

x = np.arange(len(categorias))
ancho = 0.35

fig, ax = plt.subplots(figsize=(8, 5))
barras1 = ax.bar(x - ancho/2, ingresos, ancho, label="Ingresos", color="steelblue")
barras2 = ax.bar(x + ancho/2, gastos, ancho, label="Gastos", color="coral")

ax.set_title("Ingresos vs Gastos mensuales")
ax.set_ylabel("Monto ($)")
ax.set_xticks(x)
ax.set_xticklabels(categorias)
ax.legend()
plt.show()
```

---

## Histograma

Muestra cómo se distribuye una variable numérica: cuántos datos caen en cada intervalo.

```python
import numpy as np

# Generar 1000 edades con distribución normal
# loc=35 (media), scale=10 (desviación)
edades = np.random.normal(loc=35, scale=10, size=1000).astype(int)

fig, ax = plt.subplots()
ax.hist(edades, bins=20, color="steelblue", edgecolor="white")
ax.set_title("Distribución de edades de clientes")
ax.set_xlabel("Edad")
ax.set_ylabel("Frecuencia")
plt.show()
```

- `bins=20`: divide el rango en 20 intervalos. Más bins = más detalle pero más ruido.
- `edgecolor="white"`: separa visualmente las barras.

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

> `alpha=0.6` hace los histogramas semitransparentes para que se vean las zonas superpuestas.

---

## Gráfico de dispersión (scatter plot)

Muestra la relación entre dos variables numéricas. Es **la** herramienta para detectar patrones, tendencias y valores atípicos entre dos variables.

```python
np.random.seed(42)
n = 100
gasto_publicidad = np.random.uniform(100, 5000, n)
ventas_generadas = gasto_publicidad * 0.4 + np.random.normal(0, 200, n)

fig, ax = plt.subplots()
ax.scatter(gasto_publicidad, ventas_generadas, alpha=0.6, color="steelblue")
ax.set_title("Relación entre publicidad y ventas")
ax.set_xlabel("Gasto en publicidad ($)")
ax.set_ylabel("Ventas generadas ($)")
plt.show()
```

### Ejemplo: scatter con color por categoría

```python
np.random.seed(42)
n = 60

# Simular datos de dos regiones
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

---

## Guardar un gráfico como imagen

```python
fig.savefig("mi_grafico.png", dpi=150, bbox_inches="tight")
```

| Parámetro | ¿Qué hace? | Recomendación |
|---|---|---|
| `dpi=150` | Resolución en puntos por pulgada | 150 para informes; 300 para impresión |
| `bbox_inches="tight"` | Recorta el espacio en blanco sobrante | Casi siempre conviene |

También podés guardar en PDF (vectorial, ideal para documentos):

```python
fig.savefig("mi_grafico.pdf", bbox_inches="tight")
```

---

## Personalización básica

Elementos que vas a usar todo el tiempo:

```python
fig, ax = plt.subplots(figsize=(10, 5))  # tamaño en pulgadas (ancho, alto)

ax.set_title("Título del gráfico", fontsize=14, fontweight="bold")
ax.set_xlabel("Etiqueta eje X", fontsize=11)
ax.set_ylabel("Etiqueta eje Y", fontsize=11)
ax.legend(loc="upper left")              # posición de la leyenda
ax.grid(True, linestyle="--", alpha=0.4) # cuadrícula tenue
```

---

## Resumen: qué gráfico usar según tu pregunta

| Tu pregunta | Gráfico | Función |
|---|---|---|
| ¿Cómo evolucionó X en el tiempo? | Línea | `ax.plot()` |
| ¿Cómo se comparan A, B y C? | Barras | `ax.bar()` o `ax.barh()` |
| ¿Cómo se distribuye X? | Histograma | `ax.hist()` |
| ¿Qué relación hay entre X e Y? | Dispersión | `ax.scatter()` |

---

## Verificación

Creá un archivo `prueba_graficos.py` que:

1. Lea el CSV `ventas.csv` con pandas (sección 0.3).
2. Agrupe `venta_total` por región y haga un gráfico de barras.
3. Haga un histograma de `cantidad`.
4. Haga un scatter plot de `cantidad` vs `precio_unitario`.
5. Guarde los tres gráficos como imágenes PNG.

Si los tres archivos PNG se generan correctamente, **pasá a la sección 0.5**.

---

⬅ [Anterior: 0.3 Pandas](03-pandas.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.5 SQL y SQLite](05-sql-y-sqlite.md)

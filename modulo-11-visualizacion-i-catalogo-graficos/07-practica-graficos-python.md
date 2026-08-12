# 11.7: 🔧 Práctica — gráficos en Python

En esta práctica vas a crear uno de cada tipo principal de gráfico usando Matplotlib y Seaborn. El objetivo es que al terminar sepas qué librería usar para cada tipo de gráfico y cómo personalizar los elementos básicos.

> ⬅ [Anterior: 11.6 Datos geoespaciales e incertidumbre](06-datos-geoespaciales-e-incertidumbre.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.8 Práctica — gráficos en Excel](08-practica-graficos-excel.md)

---

## Dataset de ejemplo

Vamos a trabajar con un dataset clásico: **mpg** (millas por galón), que contiene información de autos de los años 70 y 80. Incluye variables como consumo, cilindrada, peso, caballos de fuerza, origen y año. Para los mapas usaremos datos de población de países.

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datasets
mpg = sns.load_dataset('mpg')
# Dataset de propinas
tips = sns.load_dataset('tips')
# Dataset de vuelos
flights = sns.load_dataset('flights')
```

## 1. Gráfico de barras (cantidades)

**Consigna:** mostrar el consumo promedio (mpg) por origen de auto.

```python
# Barras horizontales: consumo promedio por origen
avg_mpg = mpg.groupby('origin')['mpg'].mean().sort_values()

fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(avg_mpg.index, avg_mpg.values, color='steelblue')
ax.set_xlabel('Millas por galón (promedio)')
ax.set_title('Consumo promedio por origen')
for i, v in enumerate(avg_mpg.values):
    ax.text(v + 0.3, i, f'{v:.1f}', va='center')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.show()
```

**Verificación:** ¿se ve claramente qué origen tiene el mayor y menor consumo? ¿Las barras están ordenadas de mayor a menor? ¿El gráfico tiene título y etiquetas legibles?

## 2. Histograma y densidad (distribuciones)

**Consigna:** visualizar la distribución del peso de los autos, probando distintos anchos de bin.

```python
fig, axes = plt.subplots(1, 3, figsize=(14, 4))

for ax, bins in zip(axes, [5, 15, 40]):
    ax.hist(mpg['weight'], bins=bins, color='steelblue', edgecolor='white')
    ax.set_title(f'Histograma: {bins} bins')
    ax.set_xlabel('Peso (lbs)')
    ax.set_ylabel('Frecuencia')

plt.tight_layout()
plt.show()

# Densidad superpuesta al histograma
fig, ax = plt.subplots(figsize=(8, 4))
sns.histplot(mpg['weight'], bins=20, stat='density', color='lightblue', ax=ax)
sns.kdeplot(mpg['weight'], color='darkblue', linewidth=2, ax=ax)
ax.set_title('Distribución del peso — histograma + densidad')
ax.set_xlabel('Peso (lbs)')
plt.show()
```

**Verificación:** ¿probaste al menos 3 anchos de bin distintos? ¿Identificaste cuál te parece que representa mejor los datos? ¿La densidad sigue razonablemente la forma del histograma?

## 3. Boxplot y violin plot (muchas distribuciones)

**Consigna:** comparar la distribución del consumo por número de cilindros.

```python
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

sns.boxplot(x='cylinders', y='mpg', data=mpg, palette='Blues', ax=axes[0])
axes[0].set_title('Boxplot: consumo por cilindros')

sns.violinplot(x='cylinders', y='mpg', data=mpg, palette='Blues', ax=axes[1])
axes[1].set_title('Violin plot: consumo por cilindros')

for ax in axes:
    ax.set_xlabel('Número de cilindros')
    ax.set_ylabel('Millas por galón')

plt.tight_layout()
plt.show()
```

**Verificación:** ¿el violin plot revela algo que el boxplot no? (Pista: mirá la forma para 4 y 6 cilindros.) ¿Hay bimodalidad en alguna categoría?

## 4. Gráfico de torta y barras (proporciones)

**Consigna:** mostrar la proporción de autos por origen. Comparar torta vs. barras.

```python
origin_counts = mpg['origin'].value_counts()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Torta
axes[0].pie(origin_counts.values, labels=origin_counts.index,
            autopct='%1.1f%%', colors=['#4C72B0', '#55A868', '#C44E52'])
axes[0].set_title('Proporción de autos por origen (torta)')

# Barras horizontales
axes[1].barh(origin_counts.index, origin_counts.values, color='steelblue')
axes[1].set_title('Proporción de autos por origen (barras)')
axes[1].set_xlabel('Cantidad de autos')
for i, v in enumerate(origin_counts.values):
    axes[1].text(v + 0.5, i, str(v), va='center')

plt.tight_layout()
plt.show()
```

**Verificación:** ¿en cuál de los dos gráficos es más fácil comparar las categorías entre sí? ¿Cuál muestra mejor la noción de "parte de un todo"?

## 5. Scatterplot (relaciones)

**Consigna:** visualizar la relación entre peso y consumo, con color por origen y tamaño por cilindrada.

```python
fig, ax = plt.subplots(figsize=(9, 6))
scatter = sns.scatterplot(
    data=mpg, x='weight', y='mpg',
    hue='origin', size='displacement',
    sizes=(20, 200), alpha=0.7, ax=ax
)
ax.set_xlabel('Peso (lbs)')
ax.set_ylabel('Millas por galón')
ax.set_title('Consumo vs. Peso (color = origen, tamaño = cilindrada)')
# Mover leyenda fuera del gráfico
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
```

**Verificación:** ¿se ve la relación negativa entre peso y consumo? ¿El color revela patrones por origen? ¿Es fácil interpretar el tamaño de los puntos?

## 6. Matriz de correlación — Heatmap

**Consigna:** crear un heatmap de la matriz de correlación entre variables numéricas del dataset.

```python
# Seleccionar solo columnas numéricas
num_cols = ['mpg', 'cylinders', 'displacement', 'horsepower', 'weight', 'acceleration', 'model_year']
corr = mpg[num_cols].corr()

fig, ax = plt.subplots(figsize=(10, 8))
mask = np.triu(np.ones_like(corr, dtype=bool))  # Ocultar mitad superior (es simétrica)
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
            vmin=-1, vmax=1, center=0, square=True,
            linewidths=0.5, ax=ax)
ax.set_title('Matriz de correlación — variables de autos')
plt.tight_layout()
plt.show()
```

**Verificación:** ¿cuál es la variable más correlacionada (positiva o negativamente) con el consumo (mpg)? ¿Hay multicolinealidad entre predictores (cylinders, displacement, weight)?

## 7. Gráfico de líneas (series temporales)

**Consigna:** visualizar la evolución mensual de pasajeros de vuelos.

```python
# Pivotear los datos de vuelos para formato de serie temporal
flights_pivot = flights.pivot(index='month', columns='year', values='passengers')
months_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
flights_pivot = flights_pivot.reindex(months_order)

fig, ax = plt.subplots(figsize=(12, 5))
for year in flights_pivot.columns:
    ax.plot(flights_pivot.index, flights_pivot[year],
            marker='o' if year == 1960 else '', label=year, linewidth=1)
ax.set_xlabel('Mes')
ax.set_ylabel('Pasajeros (miles)')
ax.set_title('Pasajeros de vuelos mensuales, 1949–1960')
ax.legend(bbox_to_anchor=(1.02, 1), loc='upper left', title='Año')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

# Versión limpia: una sola línea con intervalo de confianza
fig, ax = plt.subplots(figsize=(10, 4))
monthly_avg = flights_pivot.mean(axis=1)
monthly_std = flights_pivot.std(axis=1)
ax.plot(months_order, monthly_avg, color='steelblue', linewidth=2)
ax.fill_between(range(12), monthly_avg - monthly_std,
                monthly_avg + monthly_std, alpha=0.3, color='steelblue')
ax.set_xlabel('Mes')
ax.set_ylabel('Pasajeros promedio (miles)')
ax.set_title('Estacionalidad mensual de pasajeros (±1 desv. estándar)')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()
```

**Verificación:** ¿se ve claramente la tendencia creciente año a año? ¿Y la estacionalidad (pico en verano)? En el segundo gráfico, ¿la banda de ±1 desviación estándar es razonablemente simétrica?

## 8. Mapa de coropletas (geoespacial)

**Consigna:** crear un mapa mundial simple coloreado por alguna variable.

```python
# Usamos datos de gapminder (vienen con plotly, pero los simulamos con un dict)
# En un entorno real usarías geopandas. Acá usamos un enfoque simplificado.

import plotly.express as px

# Si tenés plotly instalado:
# pip install plotly
gapminder = px.data.gapminder().query("year == 2007")

fig = px.choropleth(
    gapminder,
    locations='iso_alpha',
    color='gdpPercap',
    hover_name='country',
    color_continuous_scale=px.colors.sequential.Blues,
    title='PBI per cápita por país (2007)'
)
fig.show()
```

Si no tenés plotly, podés instalar geopandas y hacer un mapa sencillo:

```python
# Con geopandas y matplotlib
# pip install geopandas
import geopandas as gpd

# Cargar mapa mundial
world = gpd.read_file(gpd.datasets.get_path('naturalearth_lowres'))
# Unir con datos... (depende de tu dataset)
```

**Verificación:** ¿el mapa es legible? ¿La escala de color es secuencial? ¿Se distingue claramente qué países tienen valores altos?

---

## Ejercicio integrador

Creá una figura con **4 paneles** (2×2) que cuente una historia sobre el dataset de autos:

1. **Panel 1 (arriba izquierda):** scatterplot de peso vs. consumo, coloreado por origen.
2. **Panel 2 (arriba derecha):** boxplot del consumo por número de cilindros.
3. **Panel 3 (abajo izquierda):** histograma del peso, con densidad superpuesta.
4. **Panel 4 (abajo derecha):** heatmap de correlación entre variables numéricas.

```python
fig, axes = plt.subplots(2, 2, figsize=(14, 12))

# Panel 1: scatterplot
sns.scatterplot(data=mpg, x='weight', y='mpg', hue='origin', alpha=0.7, ax=axes[0, 0])
axes[0, 0].set_title('Consumo vs. Peso')
axes[0, 0].set_xlabel('Peso (lbs)')
axes[0, 0].set_ylabel('MPG')

# Panel 2: boxplot
sns.boxplot(x='cylinders', y='mpg', data=mpg, palette='Blues', ax=axes[0, 1])
axes[0, 1].set_title('Consumo por cilindros')
axes[0, 1].set_xlabel('Cilindros')
axes[0, 1].set_ylabel('MPG')

# Panel 3: histograma + densidad
sns.histplot(mpg['weight'], bins=20, stat='density', color='lightblue', ax=axes[1, 0])
sns.kdeplot(mpg['weight'], color='darkblue', linewidth=2, ax=axes[1, 0])
axes[1, 0].set_title('Distribución del peso')
axes[1, 0].set_xlabel('Peso (lbs)')

# Panel 4: heatmap de correlación
corr = mpg[['mpg', 'cylinders', 'displacement', 'horsepower', 'weight', 'acceleration']].corr()
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
            vmin=-1, vmax=1, center=0, square=True, ax=axes[1, 1])
axes[1, 1].set_title('Correlaciones')

plt.suptitle('Análisis del dataset de autos (mpg)', fontsize=16, y=1.01)
plt.tight_layout()
plt.show()
```

**Reflexión:** ¿Qué historia cuentan estos cuatro gráficos juntos? ¿Podrías resumirla en una frase? Por ejemplo: *"Los autos más pesados y con más cilindros consumen más combustible; los autos japoneses tienden a ser más livianos y eficientes."*

![Figura multipanel de ejemplo — scatterplot, densidades, boxplot y barras en una sola figura 2×2](files/11-07-multipanel.png)

---

## Personalización adicional

Experimentá con los siguientes ajustes sobre cualquiera de los gráficos anteriores:

- Cambiá la paleta de colores (`palette='viridis'`, `palette='Set2'`, etc.).
- Agregale anotaciones con `ax.annotate()` para señalar puntos de interés.
- Cambiá el tamaño de fuente general con `plt.rcParams['font.size'] = 12`.
- Guardá la figura en alta resolución con `fig.savefig('mi_grafico.png', dpi=150, bbox_inches='tight')`.
- Probá un estilo distinto: `plt.style.use('seaborn-v0_8-whitegrid')` o `plt.style.use('ggplot')`.

---

⬅ [Anterior: 11.6 Datos geoespaciales e incertidumbre](06-datos-geoespaciales-e-incertidumbre.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.8 Práctica — gráficos en Excel](08-practica-graficos-excel.md)

# 8.6: Práctica — correlación y regresión en Python

Llegó el momento de aplicar todo con código. Vas a calcular correlaciones, entrenar regresiones, interpretar coeficientes y diagnosticar modelos.

**Objetivo:** al terminar, debés poder tomar un dataset, explorar correlaciones, ajustar una regresión múltiple con `statsmodels`, interpretar el resumen y diagnosticar si el modelo es válido.

**Preparación.** Abrí tu Jupyter Notebook o editor Python y ejecutá este bloque inicial:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error

plt.rcParams['figure.figsize'] = (10, 6)
sns.set_theme(style='whitegrid')
```

> ⬅ [Anterior: 8.5 Errores comunes en regresión](05-errores-comunes-en-regresion.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.7 Práctica — correlación y regresión en Excel](07-practica-correlacion-regresion-excel.md)

---

## Ejercicio 1: Exploración de correlaciones

**Contexto.** Trabajás en una inmobiliaria. Tenés datos de 200 casas vendidas. Querés entender qué variables se relacionan con el precio y cómo se relacionan entre sí.

```python
np.random.seed(42)
n = 200

superficie = np.random.normal(150, 50, n)          # m²
antiguedad = np.random.uniform(0, 60, n)            # años
dormitorios = np.random.randint(1, 6, n)
banos = np.random.randint(1, 4, n)
distancia_centro = np.random.uniform(0.5, 20, n)    # km al centro
piscina = np.random.binomial(1, 0.25, n)            # 1 = tiene

precio = (
    50000
    + 2800 * superficie
    - 800 * antiguedad
    + 12000 * dormitorios
    + 18000 * banos
    - 2500 * distancia_centro
    + 35000 * piscina
    + np.random.normal(0, 20000, n)
)

df = pd.DataFrame({
    'precio': precio,
    'superficie': superficie,
    'antiguedad': antiguedad,
    'dormitorios': dormitorios,
    'banos': banos,
    'distancia_centro': distancia_centro,
    'piscina': piscina
})

df.head()
```

**Consignas:**

### 1.1 Matriz de correlación y heatmap

```python
# Calculá la matriz de correlación
matriz_corr = df.corr()

# Mostrala redondeada a 2 decimales
print(matriz_corr.round(2))
```

```python
# Heatmap con seaborn
plt.figure(figsize=(10, 8))
sns.heatmap(matriz_corr, annot=True, fmt='.2f', cmap='coolwarm',
            center=0, vmin=-1, vmax=1, square=True,
            linewidths=1, linecolor='white')
plt.title('Matriz de correlación — Datos inmobiliarios', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
```

### 1.2 Scatterplots clave

```python
# Relación de cada variable numérica con el precio
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
variables = ['superficie', 'antiguedad', 'dormitorios', 'banos', 'distancia_centro']

for ax, var in zip(axes.flat, variables):
    ax.scatter(df[var], df['precio'], alpha=0.5, edgecolors='none')
    ax.set_xlabel(var)
    ax.set_ylabel('Precio ($)')
    ax.set_title(f'Precio vs {var}')

# La sexta posición: boxplot de precio según piscina
sns.boxplot(x='piscina', y='precio', data=df, ax=axes[1, 2])
axes[1, 2].set_xlabel('Piscina (0=No, 1=Sí)')
axes[1, 2].set_ylabel('Precio ($)')
axes[1, 2].set_title('Precio según piscina')

plt.tight_layout()
plt.show()
```

### 1.3 Correlación de Pearson y Spearman

```python
# Pearson entre superficie y precio
r_pearson, p_pearson = stats.pearsonr(df['superficie'], df['precio'])
print(f'Pearson: r = {r_pearson:.3f}, p-valor = {p_pearson:.6f}')

# Spearman entre superficie y precio (debería ser similar porque la relación es lineal)
r_spearman, p_spearman = stats.spearmanr(df['superficie'], df['precio'])
print(f'Spearman: ρ = {r_spearman:.3f}, p-valor = {p_spearman:.6f}')
```

**Verificación.** La matriz de correlación debería mostrar que `superficie` es la variable más correlacionada con `precio` (~0.75), y `distancia_centro` tiene correlación negativa (~−0.30). El heatmap permite ver de un vistazo los grupos de variables relacionadas.

---

## Ejercicio 2: Regresión lineal simple

**Contexto.** Empezá con un modelo sencillo: predecir precio solo con superficie.

### 2.1 Con scikit-learn

```python
X = df[['superficie']]
y = df['precio']

modelo_sk = LinearRegression()
modelo_sk.fit(X, y)

print(f'Intercepto (β₀): ${modelo_sk.intercept_:,.0f}')
print(f'Pendiente (β₁): ${modelo_sk.coef_[0]:,.0f} por m²')
print(f'R²: {modelo_sk.score(X, y):.3f}')

# Predicción para una casa de 180 m²
pred_sk = modelo_sk.predict([[180]])
print(f'\nPrecio predicho para 180 m²: ${pred_sk[0]:,.0f}')
```

### 2.2 Con statsmodels (más detalle estadístico)

`statsmodels` te da el resumen completo con p-valores, intervalos de confianza y diagnóstico.

```python
X_sm = sm.add_constant(df[['superficie']])  # Agregar columna de 1s para el intercepto
modelo_sm = sm.OLS(y, X_sm).fit()

print(modelo_sm.summary())
```

**Interpretá el resumen:**
- `coef` de `superficie`: ¿cuánto vale β₁?
- `P>|t|`: ¿es significativo?
- `R-squared`: ¿qué proporción de la variabilidad del precio explica la superficie?
- `Prob (F-statistic)`: el p-valor global del modelo

### 2.3 Visualizá la recta de regresión

```python
plt.figure(figsize=(10, 6))
plt.scatter(df['superficie'], df['precio'], alpha=0.5, label='Datos reales')

X_recta = np.linspace(df['superficie'].min(), df['superficie'].max(), 100).reshape(-1, 1)
y_pred = modelo_sk.predict(X_recta)

plt.plot(X_recta, y_pred, color='red', linewidth=2, label=f'Recta: precio = {modelo_sk.intercept_:,.0f} + {modelo_sk.coef_[0]:,.0f} × superf.')
plt.xlabel('Superficie (m²)')
plt.ylabel('Precio ($)')
plt.title('Regresión lineal simple: Precio vs. Superficie')
plt.legend()
plt.show()
```

**Verificación.** El R² debería rondar 0.55−0.60. La superficie por sí sola explica más de la mitad de la variación en precio, pero deja mucho sin explicar (necesitamos el modelo múltiple).

---

## Ejercicio 3: Regresión lineal múltiple

**Contexto.** Ahora incorporamos todas las variables para mejorar la predicción.

### 3.1 Con scikit-learn

```python
X_multi = df[['superficie', 'antiguedad', 'dormitorios', 'banos',
              'distancia_centro', 'piscina']]
y = df['precio']

modelo_multi_sk = LinearRegression()
modelo_multi_sk.fit(X_multi, y)

coeficientes = pd.DataFrame({
    'Variable': X_multi.columns,
    'Coeficiente': modelo_multi_sk.coef_
})
coeficientes.loc[-1] = ['Intercepto', modelo_multi_sk.intercept_]
coeficientes.index = coeficientes.index + 1
coeficientes = coeficientes.sort_index()

print(coeficientes.to_string(index=False))
print(f'\nR²: {modelo_multi_sk.score(X_multi, y):.3f}')
```

### 3.2 Con statsmodels (imprescindible para inferencia)

```python
X_sm_multi = sm.add_constant(X_multi)
modelo_multi_sm = sm.OLS(y, X_sm_multi).fit()

print(modelo_multi_sm.summary())
```

**Interpretá cada coeficiente en lenguaje de negocio:**
- `superficie`: por cada m² adicional, **manteniendo constantes antigüedad, dormitorios, etc.**, ¿cuánto sube el precio?
- `antiguedad`: por cada año más de antigüedad, ceteris paribus, ¿cuánto baja el precio?
- `piscina`: tener piscina agrega ~$35,000 al precio, manteniendo todo lo demás constante. ¿Es significativo?
- ¿Qué variables **no** son significativas (p > 0.05)?

### 3.3 Compará R² entre modelo simple y múltiple

```python
r2_simple = modelo_sk.score(df[['superficie']], y)
r2_multiple = modelo_multi_sk.score(X_multi, y)

print(f'R² modelo simple (solo superficie): {r2_simple:.3f}')
print(f'R² modelo múltiple (todas):          {r2_multiple:.3f}')
print(f'Mejora:                               {r2_multiple - r2_simple:.3f}')
```

**Verificación.** El R² del modelo múltiple debería ser sustancialmente mayor (~0.85+) porque los datos se generaron con todas estas variables más ruido aleatorio. Los coeficientes recuperados por la regresión deberían aproximarse a los valores reales usados para generar los datos (superficie ~2800, antigüedad ~−800, piscina ~35000, etc.).

---

## Ejercicio 4: Diagnóstico del modelo

### 4.1 Residuos vs. valores ajustados

```python
y_pred = modelo_multi_sm.fittedvalues
residuos = modelo_multi_sm.resid

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Gráfico de residuos vs. ajustados
axes[0].scatter(y_pred, residuos, alpha=0.5, edgecolors='none')
axes[0].axhline(y=0, color='red', linestyle='--', linewidth=1)
axes[0].set_xlabel('Valores ajustados (Ŷ)')
axes[0].set_ylabel('Residuos')
axes[0].set_title('Residuos vs. Valores Ajustados')

# Histograma de residuos
axes[1].hist(residuos, bins=25, edgecolor='white', alpha=0.7, density=True)

# Superponer curva normal
from scipy.stats import norm
x_norm = np.linspace(residuos.min(), residuos.max(), 100)
axes[1].plot(x_norm, norm.pdf(x_norm, residuos.mean(), residuos.std()),
             'r-', linewidth=2, label='Normal teórica')
axes[1].set_xlabel('Residuos')
axes[1].set_ylabel('Densidad')
axes[1].set_title('Distribución de residuos')
axes[1].legend()

plt.tight_layout()
plt.show()
```

**Qué buscar:**
- Residuos vs. ajustados: ¿hay forma de embudo? ¿Curvatura? Deberían ser una nube sin patrón alrededor de cero.
- Histograma: ¿se aproxima a la campana? No debería tener asimetría extrema.

### 4.2 QQ-plot

```python
fig, ax = plt.subplots(figsize=(8, 6))
sm.qqplot(residuos, stats.norm, fit=True, line='45', ax=ax)
ax.set_title('QQ-Plot de residuos')
plt.show()
```

### 4.3 Distancia de Cook y leverage

```python
influencia = modelo_multi_sm.get_influence()

cooks_d = influencia.cooks_distance[0]
leverage = influencia.hat_matrix_diag

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Distancia de Cook
axes[0].stem(range(len(cooks_d)), cooks_d, basefmt=' ')
n_obs = len(df)
umbral_cook = 4 / n_obs
axes[0].axhline(y=umbral_cook, color='red', linestyle='--',
                label=f'Umbral 4/n = {umbral_cook:.3f}')
axes[0].set_xlabel('Índice de observación')
axes[0].set_ylabel("Distancia de Cook")
axes[0].set_title("Distancia de Cook por observación")
axes[0].legend()

# Leverage (hat values)
k = X_multi.shape[1]
umbral_lev = 2 * (k + 1) / n_obs
axes[1].stem(range(len(leverage)), leverage, basefmt=' ')
axes[1].axhline(y=umbral_lev, color='red', linestyle='--',
                label=f'Umbral 2(k+1)/n = {umbral_lev:.3f}')
axes[1].set_xlabel('Índice de observación')
axes[1].set_ylabel('Leverage (hat-value)')
axes[1].set_title('Leverage por observación')
axes[1].legend()

plt.tight_layout()
plt.show()

# Identificar observaciones problemáticas
cooks_altos = np.where(cooks_d > umbral_cook)[0]
lev_altos = np.where(leverage > umbral_lev)[0]
print(f'Observaciones con Cook D alto: {len(cooks_altos)} → índices: {cooks_altos}')
print(f'Observaciones con leverage alto: {len(lev_altos)} → índices: {lev_altos}')
```

### 4.4 Multicolinealidad: VIF

```python
# Calcular VIF para cada predictor
vif_data = pd.DataFrame({
    'Variable': X_multi.columns,
    'VIF': [variance_inflation_factor(X_multi.values, i)
             for i in range(X_multi.shape[1])]
})

print('Factor de Inflación de Varianza (VIF):')
print(vif_data.to_string(index=False))
print('\nRegla: VIF > 10 → preocupante | VIF > 5 → atención | VIF < 5 → OK')
```

**Verificación.** Con datos simulados sin correlación extrema entre predictores, todos los VIF deberían ser bajos (<3). Los residuos deberían distribuirse sin patrón obvio. El QQ-plot debería ser razonablemente recto. Con n=200, la normalidad no es crítica.

---

## Ejercicio 5: Predicción con train/test split

**Contexto.** El R² en los datos de entrenamiento es optimista. Para evaluar el verdadero poder predictivo, separamos datos en entrenamiento y prueba.

```python
X_train, X_test, y_train, y_test = train_test_split(X_multi, y, test_size=0.25, random_state=42)

modelo_final = LinearRegression()
modelo_final.fit(X_train, y_train)

y_pred_train = modelo_final.predict(X_train)
y_pred_test = modelo_final.predict(X_test)

print(f'R² entrenamiento: {modelo_final.score(X_train, y_train):.3f}')
print(f'R² prueba:        {modelo_final.score(X_test, y_test):.3f}')

mae = mean_absolute_error(y_test, y_pred_test)
rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))

print(f'\nMAE (error absoluto medio):  ${mae:,.0f}')
print(f'RMSE (raíz error cuadrático): ${rmse:,.0f}')
print(f'(Interpretación: en promedio, el modelo se equivoca por ~${mae:,.0f} al predecir el precio)')
```

**Verificación.** El R² de entrenamiento y prueba deberían ser similares (diferencia < 0.05). Si el R² de entrenamiento es mucho mayor, hay sobreajuste.

---

## Ejercicio 6: Regresión a la media en acción

**Contexto.** Simulá el fenómeno de regresión a la media con datos sintéticos.

```python
np.random.seed(123)
n_estudiantes = 1000

# Habilidad real (inobservable) y suerte en cada examen
habilidad = np.random.normal(70, 10, n_estudiantes)

examen_1 = habilidad + np.random.normal(0, 8, n_estudiantes)
examen_2 = habilidad + np.random.normal(0, 8, n_estudiantes)

# Seleccionar el 5% superior del examen 1
umbral = np.percentile(examen_1, 95)
top_5 = examen_1 >= umbral

print(f'Nota promedio del top 5% en examen 1: {examen_1[top_5].mean():.1f}')
print(f'Nota promedio de ESOS MISMOS en examen 2: {examen_2[top_5].mean():.1f}')
print(f'Diferencia (regresión a la media):         {examen_2[top_5].mean() - examen_1[top_5].mean():.1f} puntos')

# Visualizar
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].scatter(examen_1, examen_2, alpha=0.3, edgecolors='none')
axes[0].scatter(examen_1[top_5], examen_2[top_5], color='red', alpha=0.6, label='Top 5% examen 1')
axes[0].axhline(y=np.mean(examen_2), color='green', linestyle='--', label=f'Media examen 2 = {np.mean(examen_2):.1f}')
axes[0].set_xlabel('Examen 1')
axes[0].set_ylabel('Examen 2')
axes[0].set_title('Regresión a la media')
axes[0].legend()

axes[1].scatter(examen_1, examen_2, alpha=0.3, edgecolors='none')
axes[1].axhline(y=np.mean(examen_2), color='green', linestyle='--')
axes[1].set_xlim(examen_1[top_5].min() - 1, examen_1.max() + 1)
axes[1].set_ylim(examen_2[top_5].min() - 5, examen_2[top_5].max() + 5)
axes[1].scatter(examen_1[top_5], examen_2[top_5], color='red', alpha=0.6)
for i in np.where(top_5)[0][:10]:
    axes[1].plot([examen_1[i], examen_1[i]], [examen_1[i], examen_2[i]],
                 'gray', alpha=0.3, linewidth=0.5)
axes[1].set_xlabel('Examen 1 (zoom top 5%)')
axes[1].set_ylabel('Examen 2')
axes[1].set_title('Zoom: los mejores del Examen 1 caen hacia la media')

plt.tight_layout()
plt.show()
```

**Verificación.** Los alumnos que estuvieron en el top 5% del primer examen sacan en promedio **menos** en el segundo examen, aunque su habilidad real no cambió. Es pura estadística: el rendimiento excepcional combina habilidad + suerte, y la suerte no se repite.

---

## Ejercicio 7: Interacción entre variables

**Contexto.** El efecto de la superficie sobre el precio podría depender de si la casa tiene piscina o no.

```python
# Crear término de interacción
df['sup_x_piscina'] = df['superficie'] * df['piscina']

# Regresión con interacción
formula = 'precio ~ superficie + antiguedad + dormitorios + banos + distancia_centro + piscina + sup_x_piscina'
modelo_inter = smf.ols(formula, data=df).fit()

print(modelo_inter.summary())

# Interpretación: si sup_x_piscina es significativa,
# el efecto de la superficie es distinto según haya piscina o no.
# Sin piscina: efecto de superficie = coef_superficie
# Con piscina:  efecto de superficie = coef_superficie + coef_sup_x_piscina
```

---

**Checkpoint.** Al finalizar esta práctica, debés poder:
- Calcular e interpretar una matriz de correlación con heatmap.
- Ajustar regresión simple y múltiple con `statsmodels` e interpretar el `summary()` completo.
- Diagnosticar el modelo: residuos vs. ajustados, QQ-plot, Cook's D, VIF.
- Separar train/test y calcular error de predicción (MAE, RMSE).
- Reconocer regresión a la media en acción.

---
⬅ [Anterior: 8.5 Errores comunes en regresión](05-errores-comunes-en-regresion.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.7 Práctica — correlación y regresión en Excel](07-practica-correlacion-regresion-excel.md)


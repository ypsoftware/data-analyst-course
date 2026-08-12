# 2.5: Práctica — resúmenes estadísticos en Python

Hasta ahora viste los conceptos: media, mediana, dispersión, distribuciones. En esta sección vas a **aplicarlos con Python** sobre datos reales (ficticios, pero realistas). Si no tenés el entorno listo, volvé al Módulo 0 y completá la instalación antes de seguir.

Cada bloque de código viene acompañado de una explicación de **qué deberías observar** en los resultados. No te limites a correr el código: leé los números y los gráficos. Preguntate qué te están diciendo.

> ⬅ [Anterior: 2.4 Explorar la distribución de los datos](04-explorar-la-distribucion-de-los-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.6 Práctica — resúmenes estadísticos en Excel](06-practica-resumenes-estadisticos-excel.md)

---

## Dataset de trabajo

Vamos a usar un dataset de salarios de empleados de una empresa ficticia. Refleja una situación común en el mundo real: una distribución de ingresos con una cola larga hacia la derecha (un ejecutivo gana mucho más que el resto).

Creá un archivo `salarios.csv` en tu carpeta de trabajo con el siguiente contenido:

```csv
empleado_id,departamento,antiguedad,horas_semanales,salario_mensual,evaluacion
E001,Ventas,2,40,3200,3.5
E002,Ventas,5,40,3800,4.2
E003,Ventas,1,20,1600,2.8
E004,Ventas,8,40,5500,4.8
E005,Ventas,3,40,3400,3.1
E006,IT,4,40,5200,4.0
E007,IT,6,40,6800,4.5
E008,IT,2,40,4800,3.8
E009,IT,10,40,9500,4.9
E010,IT,1,40,4500,3.2
E011,Marketing,3,40,3000,3.0
E012,Marketing,7,40,4800,4.3
E013,Marketing,2,30,2100,2.9
E014,Marketing,5,40,3900,3.7
E015,Marketing,1,40,2800,2.5
E016,RH,4,40,3500,3.3
E017,RH,9,40,5200,4.1
E018,RH,2,40,3000,3.0
E019,RH,6,40,4100,3.6
E020,Ejecutivo,15,50,25000,4.7
```

**Columnas del dataset:**

| Columna | Tipo | Descripción |
|---|---|---|
| `empleado_id` | Categórica nominal | Identificador único del empleado |
| `departamento` | Categórica nominal | Área de la empresa |
| `antiguedad` | Numérica discreta | Años en la empresa |
| `horas_semanales` | Numérica discreta | Horas trabajadas por semana |
| `salario_mensual` | Numérica continua | Salario bruto mensual en USD |
| `evaluacion` | Numérica continua | Puntaje de desempeño (escala 1 a 5) |

---

## 1. Cargar y explorar el dataset

Empezá importando las librerías que vas a usar y cargando los datos:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import trim_mean, skew, kurtosis

# Configurar seaborn para gráficos más limpios
sns.set_theme(style='whitegrid')

# Cargar el CSV
df = pd.read_csv('salarios.csv')

# Primer vistazo
print('=== Primeras 5 filas ===')
print(df.head())
print()

print('=== Información del DataFrame ===')
print(df.info())
print()

print('=== Estadísticas descriptivas ===')
print(df.describe())
```

**Qué observar en cada salida:**

| Método | Qué te muestra | Qué buscás vos |
|---|---|---|
| `.head()` | Las primeras 5 filas del DataFrame | ¿Los datos se ven como esperabas? ¿Hay fechas mal interpretadas? ¿Las columnas están bien nombradas? |
| `.info()` | Nombre de cada columna, cantidad de valores no nulos y tipo de dato (`int64`, `float64`, `object`) | ¿Hay columnas con nulos? ¿Algún número fue interpretado como texto (`object`)? ¿La cantidad de filas coincide con lo que esperabas (20)? |
| `.describe()` | Media, desviación estándar, mínimo, cuartiles (25 %, 50 %, 75 %) y máximo de cada columna numérica | ¿Hay columnas con valores absurdos (por ejemplo, `salario_mensual` mínimo negativo)? ¿La media y la mediana (50 %) son muy distintas? Si lo son, hay valores extremos |

> **Regla de oro:** `.describe()` es tu primera parada siempre. En tres líneas de código ya sabés cuántas filas tenés, qué columnas son numéricas, si hay datos faltantes y si los rangos son razonables. No lo saltees nunca.

**Lo que deberías ver en tu `.describe()`:**

- `salario_mensual`: media ≈ 5,285 pero mediana (50 %) = 4,000. Esa brecha ya te avisa que hay un valor extremo inflando la media.
- `evaluacion`: va de 2.5 a 4.9. Parece razonable para una escala del 1 al 5.
- `antiguedad`: máximo 15 años (el ejecutivo). La mayoría tiene entre 1 y 10 años.
- `horas_semanales`: la mayoría trabaja 40 h, con algunos casos de 20 h y 50 h.

---

## 2. Medidas de posición central

### Media, mediana, moda y media recortada

```python
salarios = df['salario_mensual']

# Media
media = salarios.mean()
print(f'Media:                ${media:>10,.2f}')

# Mediana
mediana = salarios.median()
print(f'Mediana:              ${mediana:>10,.2f}')

# Moda
moda = salarios.mode()
print(f'Moda:                 ${moda.values}')

# Media recortada al 10 % (descarta el 10 % inferior y el 10 % superior)
trim = trim_mean(salarios, proportiontocut=0.1)
print(f'Media recort. al 10%: ${trim:>10,.2f}')
```

**Qué observar en los resultados:**

| Medida | Valor esperado | Qué te dice |
|---|---|---|
| Media | ~5,285 | El promedio aritmético. Está inflada por el ejecutivo |
| Mediana | ~4,000 | El salario del empleado "del medio". Más representativa que la media |
| Moda | 3,000 / 4,800 / 5,200 (empate) | El salario que más se repite. No siempre es útil — en este dataset hay tres valores empatados con dos apariciones cada uno |
| Media recortada al 10 % | ~4,000-4,500 | Un compromiso entre media y mediana. Descarta los extremos y promedia el 80 % central |

> **Interpretación clave:** la media es casi un 32 % más alta que la mediana. Eso confirma que la distribución tiene **cola a la derecha**. Pocos empleados (el ejecutivo, y en menor medida IT senior) ganan mucho más que la mayoría.

> **Experimento mental:** ¿qué pasa si excluís al ejecutivo?
>
> ```python
> df_sin_ceo = df[df['departamento'] != 'Ejecutivo']
> salarios_sin_ceo = df_sin_ceo['salario_mensual']
> print(f'Media sin ejecutivo:    ${salarios_sin_ceo.mean():,.2f}')
> print(f'Mediana sin ejecutivo:  ${salarios_sin_ceo.median():,.2f}')
> ```
>
> La media baja de ~5,285 a ~4,247. La mediana baja apenas de 4,000 a 3,900. **La mediana es robusta; la media es frágil.** Esta es la lección práctica más importante de esta sección.

---

## 3. Agrupar por departamento

La media y mediana globales esconden diferencias enormes entre departamentos. Agrupá para verlas:

```python
resumen_depto = df.groupby('departamento')['salario_mensual'].agg(
    media='mean',
    mediana='median',
    cantidad='count',
    salario_minimo='min',
    salario_maximo='max'
).round(2)

resumen_depto['diferencia_media_mediana'] = (
    resumen_depto['media'] - resumen_depto['mediana']
).round(2)

print(resumen_depto)
```

**Qué observar:**

- **Ventas:** media ≈ 3,500 y mediana ≈ 3,400. Muy cercanas → distribución simétrica dentro del departamento.
- **IT:** media ≈ 6,160 y mediana ≈ 5,200. Hay una brecha de ~960 → incluso dentro de IT hay cola a la derecha (el empleado con 10 años de antigüedad gana 9,500).
- **Marketing:** media y mediana cercanas.
- **RH:** media y mediana cercanas.
- **Ejecutivo:** un solo empleado, así que media = mediana = 25,000.

> **Lección:** nunca des por sentado que lo que vale para el total vale para cada grupo. La asimetría de los salarios globales viene de la combinación de Ejecutivo con el resto de departamentos, no de que todos los departamentos sean desiguales internamente.

También podés agrupar por más de una estadística a la vez para columnas distintas:

```python
resumen_amplio = df.groupby('departamento').agg(
    salario_promedio=('salario_mensual', 'mean'),
    salario_mediana=('salario_mensual', 'median'),
    antiguedad_promedio=('antiguedad', 'mean'),
    evaluacion_promedio=('evaluacion', 'mean'),
    empleados=('empleado_id', 'count')
).round(2)

print(resumen_amplio)
```

**Interpretación rápida:** ¿los departamentos con mayor antigüedad promedio tienen mayor salario promedio? Sí — IT (4.6 años, \$6,160) vs. Ventas (3.8 años, \$3,500). Pero no caigas en la trampa de asumir causalidad. La antigüedad y el salario están relacionados, pero el departamento también importa: un empleado de IT con 2 años gana más que uno de Ventas con 5 años.

---

## 4. Medidas de dispersión

Un promedio sin dispersión es un número huérfano. Calculá todas las medidas de dispersión que viste en la sección 2.3:

```python
salarios = df['salario_mensual']

# Desviación estándar
sd = salarios.std()
print(f'Desviación estándar:    ${sd:>10,.2f}')

# Varianza
var = salarios.var()
print(f'Varianza:               ${var:>10,.2f}')

# Rango
rango = salarios.max() - salarios.min()
print(f'Rango (máx − mín):      ${rango:>10,.2f}')

# Cuartiles e IQR
q1 = salarios.quantile(0.25)
q3 = salarios.quantile(0.75)
iqr = q3 - q1
print(f'\nQ1 (percentil 25):       ${q1:>10,.2f}')
print(f'Q3 (percentil 75):       ${q3:>10,.2f}')
print(f'IQR (Q3 − Q1):           ${iqr:>10,.2f}')

# Coeficiente de variación
cv = sd / salarios.mean()
print(f'\nCoeficiente de variación: {cv:>10.2%}')

# Error estándar de la media
se = salarios.std() / np.sqrt(len(salarios))
print(f'Error estándar:           ${se:>10,.2f}')

# Percentiles adicionales
print('\nPercentiles seleccionados:')
for p in [0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95]:
    print(f'  P{int(p*100):>2d}: ${salarios.quantile(p):>10,.2f}')
```

**Interpretación línea por línea:**

| Medida | Valor esperado | Qué significa |
|---|---|---|
| Desviación estándar (SD) | ~4,957 | En promedio, los salarios se alejan \$4,957 de la media. Es altísimo comparado con la mediana de 4,000 — la dispersión es enorme |
| Varianza | ~24,6 millones | La SD al cuadrado. Difícil de interpretar directamente porque está en USD² |
| Rango | ~23,400 | Diferencia entre el ejecutivo (25,000) y el empleado de menor salario (1,600). Como viste en 2.3, es frágil: un solo valor lo define |
| IQR | ~2,050 | El 50 % central de los empleados gana en un rango de apenas \$2,050. Esto es mucho más informativo que el rango total |
| Coeficiente de variación (CV) | ~94 % | La SD es el 94 % de la media. Un CV arriba del 50 % indica dispersión altísima. Compará dos variables con unidades distintas usando el CV |
| Error estándar (SE) | ~1,108 | Si repitieras el estudio con otra muestra aleatoria de 20 empleados de esta misma empresa, la media estimada variaría típicamente en ±\$1,108. Con solo 20 observaciones, es esperable un SE alto |

> **El CV en acción:** supongamos que también mediste el peso de los empleados. La SD del peso es 12 kg y la media es 75 kg → CV = 16 %. La SD del salario es \$4,957 y la media es \$5,285 → CV = 94 %. Aunque 4,957 y 12 no son comparables directamente (unidades distintas), el CV te dice que los salarios son **casi seis veces más dispersos** que los pesos, en términos relativos.

**Profundizá: dispersión por departamento**

```python
dispersion_depto = df.groupby('departamento')['salario_mensual'].agg(
    media='mean',
    sd='std',
    iqr=lambda x: x.quantile(0.75) - x.quantile(0.25),
    cv=lambda x: x.std() / x.mean()
).round(4)

print(dispersion_depto)
```

> **Observación esperada:** el CV de Ejecutivo va a dar `NaN` o `0` (un solo dato no tiene dispersión). IT probablemente tenga el CV más alto entre los departamentos con múltiples empleados, reflejando que hay desde empleados junior (4,500) hasta senior (9,500) en el mismo equipo.

---

## 5. Histogramas

Un histograma convierte tus datos en una imagen. Con 20 datos no vas a ver una curva perfecta, pero sí la forma general de la distribución:

```python
salarios = df['salario_mensual']

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

# Histograma con 8 bins
axes[0].hist(salarios, bins=8, edgecolor='white', color='steelblue')
axes[0].set_xlabel('Salario mensual (USD)')
axes[0].set_ylabel('Frecuencia')
axes[0].set_title('Histograma — 8 bins')
axes[0].axvline(salarios.mean(), color='red', linestyle='--', linewidth=2, label=f'Media: ${salarios.mean():,.0f}')
axes[0].axvline(salarios.median(), color='green', linestyle='-', linewidth=2, label=f'Mediana: ${salarios.median():,.0f}')
axes[0].legend(fontsize=8)

# Histograma con 15 bins
axes[1].hist(salarios, bins=15, edgecolor='white', color='darkorange')
axes[1].set_xlabel('Salario mensual (USD)')
axes[1].set_ylabel('Frecuencia')
axes[1].set_title('Histograma — 15 bins')
axes[1].axvline(salarios.mean(), color='red', linestyle='--', linewidth=2, label=f'Media: ${salarios.mean():,.0f}')
axes[1].axvline(salarios.median(), color='green', linestyle='-', linewidth=2, label=f'Mediana: ${salarios.median():,.0f}')
axes[1].legend(fontsize=8)

plt.tight_layout()
plt.show()
```

**Qué observar lado a lado:**

- **Con 8 bins:** ves claramente la concentración de empleados entre \$1,000 y \$7,000 y la barra solitaria del ejecutivo en \$25,000. Las líneas roja (media) y verde (mediana) están separadas: confirmás visualmente la asimetría.
- **Con 15 bins:** cada empleado casi tiene su propia barra. Se ve más granularidad pero también más ruido. Con pocos datos, demasiados bins producen un gráfico con "huecos" que no reflejan la distribución real.

> **Regla práctica:** no hay un número mágico de bins. La regla de Sturges (`bins ≈ log₂(n) + 1`) da ~6 bins para 20 datos. La regla de Freedman-Diaconis usa el IQR. En la práctica, probá varios valores y quedate con el que mejor comunique la forma de los datos. Para datasets de negocio típicos, entre 8 y 30 bins suele funcionar.

> **La línea de media y mediana juntas es un atajo diagnóstico.** Si la media está a la derecha de la mediana, los datos tienen cola derecha (caso típico de ingresos). Si estuviera a la izquierda, cola izquierda. Si coinciden, distribución simétrica.

---

## 6. Boxplots (diagramas de caja)

### Boxplot general de salarios

```python
fig, ax = plt.subplots(figsize=(8, 4))

bp = ax.boxplot(salarios, vert=False, widths=0.5,
                patch_artist=True,
                boxprops=dict(facecolor='lightblue', alpha=0.7),
                medianprops=dict(color='darkred', linewidth=2),
                whiskerprops=dict(linewidth=1.5),
                capprops=dict(linewidth=1.5),
                flierprops=dict(marker='o', markerfacecolor='red', markersize=8))

ax.set_xlabel('Salario mensual (USD)')
ax.set_title('Boxplot — salarios mensuales')

# Anotar los cuartiles directamente sobre el gráfico
ax.annotate(f'Q1 = ${q1:,.0f}', xy=(q1, 1.15), ha='center', fontsize=9, color='gray')
ax.annotate(f'Mediana = ${salarios.median():,.0f}', xy=(salarios.median(), 1.25), ha='center', fontsize=9, color='darkred', fontweight='bold')
ax.annotate(f'Q3 = ${q3:,.0f}', xy=(q3, 1.15), ha='center', fontsize=9, color='gray')

plt.show()
```

**Cómo leer el boxplot — repaso visual:**

| Elemento del boxplot | Qué representa | Cómo se calcula |
|---|---|---|
| Línea central de la caja | Mediana (Q2) | El valor que divide los datos en dos mitades |
| Borde izquierdo de la caja | Primer cuartil (Q1) | Percentil 25 |
| Borde derecho de la caja | Tercer cuartil (Q3) | Percentil 75 |
| Ancho de la caja | IQR = Q3 − Q1 | Rango del 50 % central de los datos |
| Bigote izquierdo | Valor mínimo dentro de 1.5 × IQR desde Q1 | Q1 − 1.5 × IQR (o el dato más cercano por arriba) |
| Bigote derecho | Valor máximo dentro de 1.5 × IQR desde Q3 | Q3 + 1.5 × IQR (o el dato más cercano por abajo) |
| Puntos fuera de los bigotes | **Outliers** potenciales | Datos que caen más allá de los bigotes |

> **En este boxplot vas a ver al ejecutivo como un punto solitario a la derecha.** Es el outlier más evidente. La caja está muy comprimida contra la izquierda del gráfico porque el ejecutivo estira la escala. Esto es normal: un boxplot que incluye un outlier extremo sacrifica legibilidad del resto de la distribución.

### Boxplots por departamento — la comparación que importa

```python
plt.figure(figsize=(10, 6))

# Excluimos Ejecutivo para que los demás departamentos sean legibles
df_para_box = df[df['departamento'] != 'Ejecutivo']

sns.boxplot(data=df_para_box, x='departamento', y='salario_mensual',
            palette='Set2', width=0.5,
            order=['Ventas', 'Marketing', 'RH', 'IT'])

# Superponemos los datos individuales para ver la distribución real
sns.stripplot(data=df_para_box, x='departamento', y='salario_mensual',
              color='black', size=5, alpha=0.4, jitter=True)

plt.xlabel('Departamento')
plt.ylabel('Salario mensual (USD)')
plt.title('Distribución de salarios por departamento\n(puntos = empleados individuales)')
plt.show()
```

**Guía de interpretación — qué observar por departamento:**

| Departamento | Caja (IQR) | Mediana | Observación |
|---|---|---|---|
| Ventas | \$3,200 – \$3,800 | \$3,400 | Compacta y simétrica. El empleado de \$1,600 (media jornada) estira el bigote inferior |
| Marketing | \$2,800 – \$3,900 | \$3,000 | Similar a Ventas. La empleada de 30 h semanales (\$2,100) baja la mediana |
| RH | \$3,000 – \$4,100 | \$3,500 | La caja más angosta: RH tiene los salarios más homogéneos |
| IT | \$4,650 – \$6,800 | \$5,200 | La caja más ancha de todas. Gran dispersión: hay juniors y seniors en el mismo equipo |

> **Comparación clave:** IT tiene la mediana más alta (5,200) pero también la mayor dispersión. Esto es típico en equipos técnicos: los salarios crecen mucho con la experiencia. RH en cambio tiene salarios más bajos pero muy predecibles. Como analista, tu trabajo no es solo decir "IT gana más", sino cuantificar **cuánto más** y **qué tan variable** es ese "más".

---

## 7. Gráficos de densidad (KDE)

Un KDE (Kernel Density Estimation) es como un histograma suavizado: en vez de barras discretas, dibuja una curva continua que estima la densidad de probabilidad de los datos. Es excelente para comparar la **forma** de varias distribuciones sin que los bins te distraigan.

```python
plt.figure(figsize=(10, 5))

# Excluimos Ejecutivo: con un solo dato no aporta curva de densidad,
# y además estira la escala y aplasta a los demás
df_sin_ceo = df[df['departamento'] != 'Ejecutivo']

departamentos = ['Ventas', 'Marketing', 'RH', 'IT']
colores = ['steelblue', 'darkorange', 'seagreen', 'crimson']

for depto, color in zip(departamentos, colores):
    subset = df_sin_ceo[df_sin_ceo['departamento'] == depto]
    sns.kdeplot(data=subset, x='salario_mensual',
                label=f'{depto} (n={len(subset)})',
                color=color, fill=True, alpha=0.2, linewidth=2)

plt.xlabel('Salario mensual (USD)')
plt.ylabel('Densidad')
plt.title('Distribución de salarios por departamento (KDE)\nEjecutivo excluido por escala')
plt.legend(loc='upper right')
plt.show()
```

**Qué observar en las curvas de densidad:**

- **IT (rojo):** la curva más ancha y más a la derecha. El pico está cerca de \$5,000–\$6,000 pero la cola se estira hasta \$9,500. Es una distribución con más dispersión y más asimétrica.
- **RH (verde):** curva angosta, alto pico. Salarios concentrados en un rango chico.
- **Ventas (azul):** tiene una pequeña joroba a la izquierda por el empleado de media jornada. El KDE captura esto mejor que un boxplot.
- **Marketing (naranja):** similar a Ventas, desplazada levemente a la izquierda.

> **KDE vs. histograma:** el histograma depende de dónde pongas los bins (cambiá los bins, cambiá la historia). El KDE no tiene ese problema. Pero el KDE suaviza los datos y puede crear densidad donde no hay datos reales — sobre todo en las colas con muestras chicas. Con 20 datos, tomá el KDE como orientación, no como verdad exacta.

---

## 8. Función de resumen estadístico completo

Juntá todo en una función que puedas reutilizar con cualquier variable de cualquier dataset. Esta va a ser una de las funciones que más uses en tu carrera:

```python
def resumen_estadistico(serie, nombre='Variable'):
    """
    Calcula un resumen estadístico completo de una serie numérica.

    Parámetros
    ----------
    serie : pd.Series
        La columna numérica a analizar.
    nombre : str
        Nombre descriptivo para el índice del resultado.

    Retorna
    -------
    pd.DataFrame
        DataFrame de una columna con todos los estadísticos.
    """
    stats = {
        'n (tamaño muestra)': len(serie),
        'Media': serie.mean(),
        'Media recortada (10%)': trim_mean(serie.dropna(), 0.1),
        'Mediana': serie.median(),
        'Moda': serie.mode().iloc[0] if not serie.mode().empty else np.nan,
        'Desviación estándar': serie.std(),
        'Varianza': serie.var(),
        'Mínimo': serie.min(),
        'Q1 (25%)': serie.quantile(0.25),
        'Q2 (mediana)': serie.quantile(0.50),
        'Q3 (75%)': serie.quantile(0.75),
        'P5 (5%)': serie.quantile(0.05),
        'P95 (95%)': serie.quantile(0.95),
        'Máximo': serie.max(),
        'IQR': serie.quantile(0.75) - serie.quantile(0.25),
        'Rango': serie.max() - serie.min(),
        'CV (coef. variación)': serie.std() / serie.mean() if serie.mean() != 0 else np.nan,
        'Asimetría (skewness)': skew(serie.dropna()),
        'Error estándar': serie.std() / np.sqrt(len(serie)),
    }
    return pd.DataFrame(stats, index=[nombre]).T.round(2)


# Aplicar a salarios
print('=== Resumen: Salario Mensual ===')
print(resumen_estadistico(df['salario_mensual'], 'Salario Mensual (USD)'))
print()

# Aplicar a antigüedad
print('=== Resumen: Antigüedad ===')
print(resumen_estadistico(df['antiguedad'], 'Antigüedad (años)'))
print()

# Aplicar a evaluación
print('=== Resumen: Evaluación ===')
print(resumen_estadistico(df['evaluacion'], 'Evaluación (1–5)'))
```

**Cómo leer la salida de la función — chequeo rápido en 3 pasos:**

1. **`n`**: ¿tenés la cantidad de datos que esperabas? Si hay 18 en vez de 20, tenés nulos.
2. **Media vs. Mediana y Skewness**: si la media > mediana y el skewness es positivo (> 0.5), los datos tienen cola derecha. Si la media < mediana y el skewness es negativo (< −0.5), cola izquierda. Si están cerca, distribución simétrica.
3. **IQR + P5/P95 vs. Mín/Máx**: si P5 y P95 están muy lejos del mínimo y máximo respectivamente, tenés valores extremos en las puntas.

> **Ejemplo de lectura para `salario_mensual`:** n=20, media=5,285, mediana=4,000, skewness ≈ 3.4. Confirmás cola derecha extrema. El IQR=2,050 pero el rango=23,400: un solo dato explica el 90 % del rango. El CV de 0.94 te dice que la dispersión es enorme. **En dos segundos de lectura ya sabés que este dataset tiene desigualdad salarial alta.**

---

## 🔧 Verificación: ¿lo lograste?

Al terminar esta práctica deberías poder hacer todo esto sin mirar la solución:

- [ ] Cargar un CSV con `pd.read_csv()` y explorarlo con `.head()`, `.info()` y `.describe()`.
- [ ] Identificar visualmente en `.describe()` si hay valores extremos (comparando media con percentil 50).
- [ ] Calcular media, mediana, moda y media recortada, y **explicar por qué difieren** (no solo calcularlas).
- [ ] Agrupar por una variable categórica con `.groupby().agg()` y comparar medias, medianas y conteos entre grupos.
- [ ] Calcular desviación estándar, varianza, IQR, rango y coeficiente de variación, y **decir en palabras qué significa cada una** para el dataset.
- [ ] Explicar la diferencia entre desviación estándar y error estándar: una describe la muestra, la otra la precisión de la estimación.
- [ ] Generar un histograma con dos anchos de bin distintos y explicar cómo cambia la interpretación.
- [ ] Leer un boxplot: identificar mediana, IQR, bigotes y outliers **sin necesidad de ver los números**.
- [ ] Comparar distribuciones de varios grupos con boxplots lado a lado y extraer conclusiones (cuál es más disperso, cuál tiene mediana más alta, cuál tiene outliers).
- [ ] Generar un KDE por grupo y distinguirlo conceptualmente de un histograma.
- [ ] Escribir una función reusable que entregue un resumen estadístico completo para cualquier variable numérica.

---

**Si algo no te salió o no entendiste algún resultado**, volvé a las secciones 2.1 a 2.4 y repasá el concepto antes de seguir. Esta práctica es la base de todo lo que viene: en el Módulo 4 vas a hacer esto mismo sobre métricas de negocio reales, y en el Módulo 15 vas a presentar estos resúmenes en un proyecto completo.

---
⬅ [Anterior: 2.4 Explorar la distribución de los datos](04-explorar-la-distribucion-de-los-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.6 Práctica — resúmenes estadísticos en Excel](06-practica-resumenes-estadisticos-excel.md)

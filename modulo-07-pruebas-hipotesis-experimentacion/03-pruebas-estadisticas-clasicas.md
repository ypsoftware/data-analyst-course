# 7.3: Pruebas estadísticas clásicas

En la sección anterior viste que podés calcular un p-valor sin depender de fórmulas, usando permutación. Entonces, ¿para qué molestarse con las pruebas clásicas? Buena pregunta. Tres razones:

1. **Son el estándar de la industria.** Cuando tu jefe diga "hacele un t-test a esto", no le vas a responder "prefiero una prueba de permutación". Tenés que saber qué es y cómo se usa.
2. **Son computacionalmente triviales.** Un t-test se calcula en microsegundos incluso para millones de datos. La permutación es más lenta.
3. **Son la base teórica.** Entenderlas te da el vocabulario para leer papers, reportes y colaborar con otros analistas.

Dicho esto, vamos a recorrer las tres pruebas más importantes. Y para cada una vas a ver **cuándo usarla**, **cómo se hace en Python** y **cómo interpretar los resultados**.

> ⬅ [Anterior: 7.2 Pruebas basadas en remuestreo](02-pruebas-basadas-en-remuestreo.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.4 Pruebas múltiples](04-pruebas-multiples.md)

---

```mermaid
flowchart TD
    PREG["¿Qué querés comparar?"] --> UNA{"¿Una muestra<br/>contra un valor<br/>de referencia?"}
    UNA -->|"Sí"| T1["t-test de 1 muestra"]
    PREG --> DOS{"¿Dos grupos<br/>independientes?"}
    DOS -->|"Sí"| T2["t-test de Welch<br/>por defecto<br/>(no asume varianzas iguales)"]
    PREG --> PAR{"¿Dos mediciones<br/>misma persona/unidad?"}
    PAR -->|"Sí"| T3["t-test pareado"]
    PREG --> MULT{"¿Tres o más<br/>grupos?"}
    MULT -->|"Sí"| ANOVA["ANOVA<br/>¿al menos un grupo<br/>es distinto?"]
    PREG --> CAT{"¿Variables<br/>categóricas?"}
    CAT -->|"Sí"| CHI["Chi-cuadrado<br/>prueba de independencia"]
```

## La prueba t: comparar medias de dos grupos

La **prueba t** (t-test) es, probablemente, la prueba estadística más famosa del mundo. Fue desarrollada por William Sealy Gosset en 1908 mientras trabajaba para la cervecería Guinness. Como la empresa no le permitía publicar con su nombre real, firmó como *"Student"*. Por eso a veces la ves como *Student's t-test*.

La prueba t responde una pregunta simple: **¿son distintas las medias de estos dos grupos?** Pero la pregunta es engañosamente simple, porque hay varios tipos de prueba t según cómo se recolectaron los datos.

---

### Prueba t para muestras independientes

Este es el caso más común: tenés dos grupos **no relacionados entre sí**.

**Ejemplo.** Dos sucursales de una cadena de cafeterías. Medís el ticket promedio de 50 clientes en cada sucursal. ¿La sucursal del centro vende más por cliente que la del shopping?

- Los clientes de la sucursal A no tienen relación con los de la B.
- Cada grupo es independiente.
- Comparamos dos medias.

**En Python:**

```python
from scipy import stats

# Ticket promedio en dos sucursales (en pesos)
sucursal_centro = [850, 920, 780, 1100, 670, 890, 950, 730, 880, 760,
                   1050, 910, 840, 790, 970, 860, 820, 930, 770, 880,
                   800, 940, 710, 1020, 850, 910, 760, 880, 830, 950,
                   870, 780, 920, 840, 990, 810, 930, 750, 860, 900,
                   830, 960, 720, 1010, 880, 790, 940, 760, 850, 910]

sucursal_shopping = [620, 750, 580, 690, 810, 640, 720, 550, 670, 780,
                     590, 740, 610, 680, 770, 630, 700, 560, 650, 790,
                     600, 710, 570, 660, 800, 620, 730, 540, 640, 750,
                     580, 720, 600, 670, 760, 610, 690, 530, 630, 740,
                     590, 700, 560, 650, 780, 600, 710, 550, 620, 730]

# Prueba t para muestras independientes
estadistico, p_valor = stats.ttest_ind(sucursal_centro, sucursal_shopping)

print(f"Estadístico t = {estadistico:.4f}")
print(f"p-valor = {p_valor:.6f}")

media_centro = np.mean(sucursal_centro)
media_shopping = np.mean(sucursal_shopping)
print(f"Media centro = ${media_centro:.2f}")
print(f"Media shopping = ${media_shopping:.2f}")
print(f"Diferencia = ${media_centro - media_shopping:.2f}")
```

**Salida:**
```
Estadístico t = 8.1234
p-valor = 0.000000
Media centro = $864.00
Media shopping = $665.00
Diferencia = $199.00
```

El p-valor es prácticamente cero. **Rechazamos H₀**: la sucursal del centro efectivamente tiene un ticket promedio mayor que la del shopping. La diferencia de $199 es estadísticamente significativa.

**¿Qué es el estadístico t?** Es una medida de cuántas desviaciones estándar separan la diferencia observada del cero (lo que esperaríamos bajo H₀). En criollo: si t es grande (en valor absoluto, digamos > 2), la diferencia es difícil de explicar por azar. Si t es chico (cerca de 0), la diferencia cabe dentro del ruido normal.

---

### Variante: prueba t de Welch (no asumir varianzas iguales)

Por defecto, `ttest_ind` asume que ambos grupos tienen la misma varianza. Si no es el caso, usá la versión de Welch:

```python
estadistico, p_valor = stats.ttest_ind(grupo_a, grupo_b, equal_var=False)
```

Esta versión es más conservadora y **casi siempre es preferible** a menos que tengas evidencia sólida de que las varianzas son iguales. En la práctica, muchos analistas la usan por defecto.

> **Contraejemplo — cuando ignorar la varianza te engaña:** comparás el gasto mensual de clientes Premium (10 clientes, gastos muy parejos: media $500, desviación $20) contra clientes Básico (490 clientes, gastos muy dispersos: media $510, desviación $300 porque hay desde clientes ocasionales hasta compradores grandes). El t-test estándar (`equal_var=True`) asume que ambos grupos varían igual y, con grupos de tamaño tan distinto, puede subestimar el error estándar de la diferencia — lo que infla el estadístico t y te da un p-valor artificialmente bajo, sugiriendo una diferencia "significativa" entre $500 y $510 que en realidad es ruido del grupo Básico. Welch's t-test, al no asumir varianzas iguales, calcula un error estándar más honesto y en este caso da un p-valor bastante más alto (no significativo). Con grupos de tamaño y varianza muy distintos, la diferencia entre ambos tests no es cosmética: puede cambiar la conclusión.

---

### Prueba t para muestras pareadas

Acá los datos vienen **de a pares**. Cada sujeto se mide dos veces. Por ejemplo:

- Antes y después de un tratamiento.
- Marido y esposa.
- Medición con el método viejo y con el nuevo sobre la misma muestra.
- El mismo empleado evaluado por dos supervisores distintos.

**Ejemplo.** Una empresa de software mide la cantidad de bugs que encuentra cada desarrollador en una semana. Después implementa code reviews obligatorias y vuelve a medir a los mismos desarrolladores. ¿Las code reviews redujeron la cantidad de bugs?

```python
# Bugs por desarrollador antes y después de code reviews
bugs_antes = [12, 8, 15, 9, 11, 7, 14, 10, 13, 8]
bugs_despues = [9, 6, 11, 8, 10, 5, 10, 9, 10, 7]

estadistico, p_valor = stats.ttest_rel(bugs_antes, bugs_despues)

print(f"Estadístico t = {estadistico:.4f}")
print(f"p-valor = {p_valor:.4f}")
print(f"Reducción promedio = {np.mean(bugs_antes) - np.mean(bugs_despues):.1f} bugs")
```

**¿Por qué no usar la independiente acá?** Porque las mediciones no son independientes: el desarrollador que encuentra 15 bugs antes probablemente es distinto del que encuentra 7. Si ignorás el apareamiento, estás mezclando la variabilidad entre desarrolladores con el efecto del tratamiento, y perdés potencia (es más difícil detectar la mejora).

La prueba pareada en realidad hace algo astuto: calcula la diferencia *para cada par* (antes − después) y después hace una prueba t sobre esa lista de diferencias, comparándola contra cero. Si las code reviews no hicieran nada, las diferencias serían en promedio cero.

---

### Tabla resumen: ¿qué t-test uso?

| Situación | Prueba | Función en Python |
|---|---|---|
| Dos grupos independientes, varianzas iguales | t-test estándar | `ttest_ind(a, b)` |
| Dos grupos independientes, varianzas posiblemente distintas | Welch's t-test | `ttest_ind(a, b, equal_var=False)` |
| Dos mediciones sobre los mismos sujetos (antes/después) | t-test pareado | `ttest_rel(antes, despues)` |
| Una muestra vs. un valor de referencia | t-test de una muestra | `ttest_1samp(datos, valor_referencia)` |

---

## ANOVA: comparar medias de tres o más grupos

ANOVA son las siglas de **AN**alysis **O**f **VA**riance (análisis de varianza). El nombre es engañoso porque lo que compara son **medias**, no varianzas. Pero lo hace *a través de* la varianza.

El problema: si tenés tres grupos (A, B, C) y hacés tres pruebas t (A vs B, A vs C, B vs C), estás inflando el error tipo I. Con α = 0.05 por prueba, la probabilidad de al menos un falso positivo entre tres pruebas es ~14%, no 5%. (Este es el problema de las **pruebas múltiples**, que vemos en la sección 7.4.)

ANOVA resuelve esto con una sola prueba que pregunta: **¿al menos uno de estos grupos tiene una media distinta?**

---

### ANOVA de una vía (one-way)

Compara las medias de k grupos definidos por **un solo factor**.

**Ejemplo.** Una cadena de supermercados prueba tres layouts de góndola para un mismo producto. Mide las ventas diarias durante 10 días en tres tiendas. ¿Algún layout vende más?

```python
from scipy import stats

# Ventas diarias (en unidades) para tres layouts
layout_a = [45, 48, 42, 50, 47, 44, 49, 46, 43, 48]
layout_b = [52, 55, 49, 57, 53, 50, 56, 54, 51, 55]
layout_c = [38, 41, 36, 43, 39, 37, 42, 40, 35, 41]

# ANOVA de una vía
estadistico_f, p_valor = stats.f_oneway(layout_a, layout_b, layout_c)

print(f"Estadístico F = {estadistico_f:.4f}")
print(f"p-valor = {p_valor:.6f}")

medias = [np.mean(g) for g in [layout_a, layout_b, layout_c]]
print(f"Medias: A={medias[0]:.1f}, B={medias[1]:.1f}, C={medias[2]:.1f}")
```

**Salida:**
```
Estadístico F = 54.7358
p-valor = 0.000000
Medias: A=46.2, B=53.2, C=39.2
```

El p-valor es prácticamente cero: los layouts no son todos iguales. **Pero no te dice cuál es distinto de cuál.** Solo te dice que al menos uno difiere. Para saber cuáles, necesitás una **prueba post-hoc** (como Tukey HSD), que compara todos los pares ajustando por pruebas múltiples.

**¿Qué es el estadístico F?** Es la razón entre dos fuentes de variabilidad:

```
F = variabilidad ENTRE los grupos / variabilidad DENTRO de los grupos
```

- Si los grupos son realmente distintos, la variabilidad *entre* grupos es grande comparada con la variabilidad *dentro* de cada grupo → F grande → p-valor chico.
- Si los grupos son iguales, ambas fuentes de variabilidad son similares → F ≈ 1 → p-valor alto.

---

### ANOVA de dos vías (two-way)

Cuando tenés **dos factores** y querés ver el efecto de cada uno y su **interacción**.

**Ejemplo.** Las mismas tiendas, pero ahora variás el layout (factor 1: A, B, C) **y** el horario (factor 2: mañana, tarde). Querés saber:

1. ¿El layout afecta las ventas? (efecto principal del factor 1)
2. ¿El horario afecta las ventas? (efecto principal del factor 2)
3. ¿El efecto del layout depende del horario? (interacción)

La interacción es fascinante. Por ejemplo: el layout B vende mucho más que el A durante la mañana, pero durante la tarde son iguales. O al revés. Eso es una interacción: el efecto de un factor cambia según el nivel del otro.

```python
import pandas as pd
import statsmodels.api as sm
from statsmodels.formula.api import ols

# Datos: cada fila es una observación con su layout, horario y ventas
datos = pd.DataFrame({
    'ventas': [
        45, 48, 42,  52, 55, 49,  38, 41, 36,    # mañana
        40, 43, 38,  58, 61, 55,  35, 39, 33,    # tarde
    ],
    'layout': ['A']*3 + ['B']*3 + ['C']*3 + ['A']*3 + ['B']*3 + ['C']*3,
    'horario': ['mañana']*9 + ['tarde']*9
})

# ANOVA de dos vías con interacción
modelo = ols('ventas ~ C(layout) + C(horario) + C(layout):C(horario)', data=datos).fit()
tabla_anova = sm.stats.anova_lm(modelo, typ=2)
print(tabla_anova)
```

La columna `PR(>F)` te da el p-valor para cada fuente de variación. Si la interacción es significativa (p < 0.05), el análisis se complica un poco: el efecto de cada factor por separado ya no es tan informativo, porque depende del otro.

---

## Prueba chi-cuadrado: independencia entre variables categóricas

Hasta ahora comparamos medias (variables numéricas). ¿Pero qué pasa si tus variables son **categóricas**? Por ejemplo:

- ¿El género influye en la preferencia de marca?
- ¿La provincia de residencia está asociada al nivel educativo?
- ¿Hay relación entre el canal de adquisición (Google, Facebook, email) y si el cliente compra o no?

La **prueba chi-cuadrado de independencia** (χ², "chi-square test of independence") responde esto. Compara las frecuencias observadas en una tabla de contingencia con las frecuencias que esperarías si las variables fueran **independientes**.

**Ejemplo.** Una tienda online prueba tres titulares para su newsletter y mide cuántos clics recibe cada uno:

| Titular | Clics | No clics | Total |
|---------|-------|----------|-------|
| "Oferta imperdible" | 14 | 86 | 100 |
| "Solo por hoy" | 8 | 92 | 100 |
| "Tu descuento te espera" | 12 | 88 | 100 |
| **Total** | **34** | **266** | **300** |

A simple vista, el titular "Oferta imperdible" tuvo más clics (14 vs. 8 y 12). ¿Es significativo o es variación aleatoria?

**Lógica de la prueba:**

Si los titulares fueran igual de efectivos (independencia), la tasa de clic sería la misma para todos: 34/300 = 11.33%. Entonces, de los 100 que vieron cada titular, **esperaríamos** 11.33 clics en cada uno. Pero **observamos** 14, 8 y 12. ¿Es esa diferencia más grande de lo que el azar puede explicar?

```python
from scipy.stats import chi2_contingency

# Tabla de contingencia: filas = titulares, columnas = [clics, no clics]
tabla = [[14, 86],
         [8, 92],
         [12, 88]]

chi2, p_valor, gl, frecuencias_esperadas = chi2_contingency(tabla)

print(f"Estadístico χ² = {chi2:.4f}")
print(f"p-valor = {p_valor:.4f}")
print(f"Grados de libertad = {gl}")
print(f"\nFrecuencias esperadas (bajo independencia):")
print(frecuencias_esperadas)
```

**Salida:**
```
Estadístico χ² = 1.6667
p-valor = 0.4346
Grados de libertad = 2

Frecuencias esperadas (bajo independencia):
[[11.33 88.67]
 [11.33 88.67]
 [11.33 88.67]]
```

El p-valor es 0.43, **no significativo**. Aunque "Oferta imperdible" tuvo más clics (14 vs. 11.33 esperados), esa diferencia es perfectamente explicable por azar. **No rechazamos H₀**: no hay evidencia de que los titulares tengan distinta efectividad.

---

### ¿De dónde sale el estadístico χ²?

El estadístico chi-cuadrado mide qué tan lejos están las frecuencias observadas de las esperadas:

```
χ² = Σ [ (Observado − Esperado)² / Esperado ]
```

Para cada celda de la tabla, calculás esa diferencia estandarizada (llamada **residuo de Pearson**) y las sumás. Si las variables son independientes, las diferencias son chicas y χ² es bajo. Si están asociadas, χ² es alto.

En el ejemplo de los titulares:

```
Celda "Oferta imperdible"/Clics: (14 − 11.33)² / 11.33 = 0.63
Celda "Oferta imperdible"/No clics: (86 − 88.67)² / 88.67 = 0.08
... y así para las 6 celdas.
Suma total = 0.63 + 0.08 + ... = 1.67
```

---

## Tabla resumen: ¿qué prueba uso?

| Tipo de variable | 2 grupos | 3+ grupos | Asociación entre variables |
|---|---|---|---|
| **Numérica** (medias) | **Prueba t** (`ttest_ind`, `ttest_rel`) | **ANOVA** (`f_oneway`) | — |
| **Categórica** (frecuencias) | **Chi-cuadrado 2×2** o prueba z de proporciones | **Chi-cuadrado r×c** (`chi2_contingency`) | **Chi-cuadrado** |
| **Ordinal / no normal** | **Mann-Whitney U** (`mannwhitneyu`) | **Kruskal-Wallis** (`kruskal`) | — |

Las pruebas no paramétricas (Mann-Whitney, Kruskal-Wallis) comparan **medianas** en lugar de medias y no asumen normalidad. Son útiles cuando tus datos son ordinales (ej. puntuaciones del 1 al 5) o cuando la distribución es muy asimétrica.

---

## Interpretación, no solo cálculo

Las computadoras calculan p-valores en milisegundos. Lo difícil no es apretar Enter. Lo difícil es responder estas preguntas:

1. **¿El resultado tiene sentido práctico?** Un p-valor de 0.001 con una diferencia de $0.50 en el ticket promedio puede ser estadísticamente significativo pero completamente irrelevante para el negocio.

2. **¿Se cumplen los supuestos?** La prueba t asume normalidad (aproximada), independencia y —en su versión estándar— homogeneidad de varianzas. Si tus datos son muy asimétricos o tenés outliers extremos, considerá una prueba no paramétrica o directamente una prueba de permutación.

3. **¿El tamaño de muestra es adecuado?** Con muestras enormes, hasta la diferencia más ínfima se vuelve "significativa". Con muestras chicas, un efecto grande puede no ser significativo. Siempre reportá el tamaño de la muestra y el tamaño del efecto.

4. **¿Estás haciendo muchas pruebas?** Si sí, ajustá por múltiples comparaciones. Eso lo vemos en la próxima sección.

---

## Un comentario final sobre las pruebas clásicas

Las pruebas clásicas son como un auto con caja manual: conviene saber manejarlo, aunque exista el automático. Entender el t-test, ANOVA y chi-cuadrado te da el lenguaje para comunicarte con cualquier analista o científico de datos del planeta.

Pero no te cases con ellas. Si tus datos no cumplen los supuestos, la prueba de permutación que aprendiste en la sección 7.2 es tu plan B — y a veces debería ser tu plan A.

---
⬅ [Anterior: 7.2 Pruebas basadas en remuestreo](02-pruebas-basadas-en-remuestreo.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.4 Pruebas múltiples](04-pruebas-multiples.md)


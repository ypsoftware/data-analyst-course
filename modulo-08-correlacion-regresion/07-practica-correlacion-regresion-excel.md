# 8.7: Práctica — correlación y regresión en Excel

Excel tiene herramientas potentes para correlación y regresión que no requieren escribir código. En esta práctica vas a usar el mismo dataset de casas que en la práctica de Python, pero todo desde Excel.

**Objetivo:** calcular correlaciones, ajustar regresiones y diagnosticar el modelo usando funciones nativas, gráficos y el complemento Analysis ToolPak.

> ⬅ [Anterior: 8.6 Práctica — correlación y regresión en Python](06-practica-correlacion-regresion-python.md)

---

## Preparación: generar los datos

Abrí Excel y creá un archivo nuevo. Copiá los siguientes datos en la Hoja 1 (o importalos desde el CSV que generaste en Python). Para esta práctica, asumimos las siguientes columnas empezando en A1:

| A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|
| precio | superficie | antiguedad | dormitorios | banos | distancia_centro | piscina |

Con ~200 filas de datos.

**Alternativa rápida:** Ejecutá este código en Python para exportar un CSV que luego abras en Excel:

```python
import numpy as np
import pandas as pd

np.random.seed(42)
n = 200

superficie = np.random.normal(150, 50, n)
antiguedad = np.random.uniform(0, 60, n)
dormitorios = np.random.randint(1, 6, n)
banos = np.random.randint(1, 4, n)
distancia_centro = np.random.uniform(0.5, 20, n)
piscina = np.random.binomial(1, 0.25, n)

precio = (
    50000 + 2800 * superficie - 800 * antiguedad
    + 12000 * dormitorios + 18000 * banos
    - 2500 * distancia_centro + 35000 * piscina
    + np.random.normal(0, 20000, n)
)

df = pd.DataFrame({
    'precio': precio, 'superficie': superficie,
    'antiguedad': antiguedad, 'dormitorios': dormitorios,
    'banos': banos, 'distancia_centro': distancia_centro,
    'piscina': piscina
})
df.to_csv('datos_casas.csv', index=False)
print('CSV exportado. Abrí "datos_casas.csv" en Excel.')
```

---

## Ejercicio 1: Matriz de correlación

### 1.1 Coeficiente de correlación entre dos variables

Para calcular la correlación entre superficie (B) y precio (A):

```
=COEFICIENTE.CORRELACION(B2:B201, A2:A201)
```

O su equivalente en inglés: `=CORREL(B2:B201, A2:A201)`

**Consignas:**
1. Calculá la correlación entre precio y cada una de las variables numéricas (superficie, antiguedad, dormitorios, baños, distancia_centro).
2. ¿Cuál tiene la correlación más fuerte con el precio? ¿Cuál es negativa?

### 1.2 Matriz de correlación con formato condicional

Creá una tabla de correlación completa:

1. En una zona vacía (ej: J1), escribí los encabezados: `precio`, `superficie`, `antiguedad`, `dormitorios`, `banos`, `distancia_centro`, `piscina`.
2. En K1 también escribí los mismos encabezados (la primera columna de la matriz).
3. En cada celda de la matriz usá `COEFICIENTE.CORRELACION` con referencias mixtas:

   - Para la celda entre precio y superficie: `=COEFICIENTE.CORRELACION(A$2:A$201, $B2:$B201)` (ajustá las columnas según corresponda)
   - La diagonal debe dar 1.0.

4. Seleccioná toda la matriz de correlación.
5. **Inicio → Formato condicional → Escalas de color → Escala de colores rojo-blanco-azul** (o verde-blanco-rojo).
6. Esto te da un "heatmap" visual instantáneo: rojo para correlaciones positivas fuertes, azul para negativas.

---

## Ejercicio 2: Scatterplot con línea de tendencia

### 2.1 Gráfico de dispersión

1. Seleccioná las columnas de `superficie` y `precio`.
2. **Insertar → Gráficos → Dispersión (X, Y)**.
3. El gráfico muestra la nube de puntos.

### 2.2 Agregar línea de tendencia y ecuación

1. Hacé clic derecho sobre cualquier punto del gráfico.
2. **Agregar línea de tendencia.**
3. En el panel de formato (a la derecha):
   - Tipo: **Lineal**.
   - Marcá la casilla **"Presentar ecuación en el gráfico"**.
   - Marcá la casilla **"Presentar el valor R cuadrado en el gráfico"**.

La ecuación que aparece es tu modelo de regresión simple:

```
y = 2800x + 50000  (aproximadamente)
R² = 0.58
```

**Interpretación:** La pendiente (~2800) es el precio adicional por cada m² extra. El R² (~0.58) es la proporción de variabilidad explicada solo por la superficie.

### 2.3 Proyectar con la línea de tendencia

En el mismo panel de formato, en **Opciones de línea de tendencia**:
- **Extender hacia adelante:** poné 20 unidades para ver la proyección.
- **Extender hacia atrás:** poné 10 unidades.

Esto extiende visualmente la recta más allá de los datos. Observá cómo la extrapolación se vuelve cada vez más incierta.

---

## Ejercicio 3: Función TENDENCIA (LINEAR)

La función `TENDENCIA` (en inglés `TREND`) te permite predecir Y a partir de X usando la recta de regresión sin necesidad de calcular los coeficientes manualmente.

Para predecir el precio de una casa de 180 m² basándote en la regresión simple superficie→precio:

```
=TENDENCIA(A2:A201, B2:B201, 180)
```

Donde:
- `A2:A201` = Y conocido (precio)  
- `B2:B201` = X conocido (superficie)  
- `180` = nuevo valor de X para predecir

**Consignas:**
1. Predecí el precio para superficies de 100, 150, 200 y 250 m².
2. ¿Son todas predicciones razonables? ¿Cuál es la más incierta y por qué?

---

## Ejercicio 4: Función ESTIMACION.LINEAL (LINEST)

`ESTIMACION.LINEAL` (en inglés `LINEST`) es la función más potente de Excel para regresión. Calcula los coeficientes y estadísticos de una regresión lineal.

### 4.1 Regresión simple

Seleccioná un rango de 2 columnas × 5 filas (ej: J10:K14). Escribí la fórmula:

```
=ESTIMACION.LINEAL(A2:A201, B2:B201, VERDADERO, VERDADERO)
```

**¡Importante!** Es una **fórmula matricial**. En versiones modernas de Excel (365, 2021) simplemente presioná Enter. En versiones antiguas, presioná **Ctrl+Shift+Enter**.

El resultado se verá así (aproximadamente):

| | Columna J | Columna K |
|---|---|---|
| Fila 10 | **2800** (pendiente) | **50000** (intercepto) |
| Fila 11 | 180 (error estándar pendiente) | 12000 (error estándar intercepto) |
| Fila 12 | 0.58 (R²) | 25000 (error estándar de Y) |
| Fila 13 | 250 (estadístico F) | 198 (grados de libertad) |
| Fila 14 | 1.5E11 (suma de cuadrados regresión) | 1.2E11 (suma de cuadrados residuos) |

**Interpretación:**
- Fila 10: los coeficientes β₁ (pendiente) y β₀ (intercepto).
- Fila 11: los errores estándar de cada coeficiente.
- Fila 12: el R² y el error estándar del modelo (SYX).

### 4.2 Regresión múltiple

`ESTIMACION.LINEAL` también hace regresión múltiple. Para predecir precio con TODAS las variables:

Seleccioná un rango de 7 columnas × 5 filas (ej: J20:P24). Escribí:

```
=ESTIMACION.LINEAL(A2:A201, B2:G201, VERDADERO, VERDADERO)
```

Donde `B2:G201` contiene superficie, antigüedad, dormitorios, baños, distancia_centro y piscina.

El orden de los coeficientes es **inverso** al orden de las columnas: el primer coeficiente corresponde a la última columna (piscina), el último a la primera (superficie). El intercepto queda al final.

**Para interpretar** los resultados, escribí manualmente las etiquetas en orden inverso arriba de los coeficientes.

---

## Ejercicio 5: Regresión con Analysis ToolPak

El complemento **Analysis ToolPak** te da un resumen completo de regresión similar al `summary()` de `statsmodels`.

### Activar Analysis ToolPak (si no está activado)

1. **Archivo → Opciones → Complementos.**
2. Abajo, en "Administrar", seleccioná **Complementos de Excel** y hacé clic en **Ir...**
3. Marcá **Herramientas para análisis** (Analysis ToolPak) y aceptá.

### Ejecutar regresión

1. **Datos → Análisis de datos → Regresión → Aceptar.**
2. **Rango Y de entrada:** `A1:A201` (precio, incluyendo encabezado). Marcá "Rótulos".
3. **Rango X de entrada:** `B1:G201` (todas las variables predictoras, con encabezados).
4. **Opciones de salida:** En una hoja nueva.
5. Marcá **Residuos** y **Gráfico de residuos**.
6. Aceptar.

Excel genera una hoja nueva con:

- **Estadísticas de la regresión:** R², R² ajustado, error típico, número de observaciones.
- **ANOVA:** tabla con suma de cuadrados, estadístico F y su significancia.
- **Coeficientes:** para cada variable: coeficiente, error típico, estadístico t, p-valor, intervalo de confianza 95%.

**Consignas de interpretación:**

1. **R²:** ¿qué proporción de la variabilidad del precio explica el modelo?
2. **R² ajustado:** ¿es muy distinto del R²? Si son muy diferentes, puede haber variables irrelevantes.
3. **Coeficientes:** ¿todos tienen el signo esperado?
   - Superficie → positivo (razonable)
   - Antigüedad → negativo (razonable: casas viejas valen menos)
   - Distancia al centro → negativo (razonable)
   - Piscina → positivo (razonable)
4. **P-valores:** ¿alguna variable no es significativa (p > 0.05)?
5. **Intervalo de confianza 95%:** para cada coeficiente, ¿incluye el cero? Si el intervalo incluye cero, la variable podría no tener efecto real.

---

## Ejercicio 6: Diagnóstico visual en Excel

### 6.1 Gráfico de residuos

En la hoja de resultados de Analysis ToolPak, buscá la tabla de **Residuos** (contiene el valor predicho y el residuo para cada observación). Creá un gráfico de dispersión con:

- Eje X: **Predicho** (valor ajustado).
- Eje Y: **Residuos**.

Agregá una línea horizontal en Y=0 (insertá una forma de línea o creá una serie auxiliar con valor constante 0).

**Diagnóstico visual:**
- ¿Los residuos están esparcidos aleatoriamente alrededor del cero? (buena señal)
- ¿Mostrás forma de embudo? (heterocedasticidad)
- ¿Mostrás curvatura? (no linealidad)

### 6.2 Histograma de residuos

Seleccioná la columna de residuos. **Insertar → Gráficos → Histograma**. ¿Se parece a una campana? ¿Hay asimetría evidente?

---

## Ejercicio 7: Predecir un valor nuevo con el modelo

Con los coeficientes de la regresión múltiple, construí una fórmula para predecir nuevas casas.

Si el resumen de regresión te dio:

- Intercepto (β₀) = 50,000
- Coef. Superficie = 2,800
- Coef. Antigüedad = −800
- Coef. Dormitorios = 12,000
- Coef. Baños = 18,000
- Coef. Distancia = −2,500
- Coef. Piscina = 35,000

Creá celdas para ingresar valores de una nueva propiedad y calculá el precio predicho:

```
=B0 + B1*Superficie + B2*Antiguedad + B3*Dormitorios + B4*Baños + B5*Distancia + B6*Piscina
```

**Probá con estos escenarios:**
1. Casa de 160 m², 5 años, 3 dormitorios, 2 baños, 8 km del centro, sin piscina.
2. Casa de 200 m², 20 años, 4 dormitorios, 3 baños, 3 km del centro, con piscina.
3. Mansión de 500 m², 2 años, 6 dormitorios, 5 baños, 1 km del centro, con piscina. ¿Es confiable esta predicción? ¿Por qué?

---

## Ejercicio 8: Correlación vs. causalidad en Excel

Simulemos un caso donde dos variables correlacionan espuriamente.

Creá una hoja nueva con estas columnas:

| A | B | C |
|---|---|---|
| Año | Ventas de helado (miles) | Ahogamientos |

Llená 20 filas con datos desde 2005 a 2024. Usá estas fórmulas:

- B2: `=100 + FILA()*5 + ALEATORIO.ENTRE(-20,20)` (tendencia creciente + ruido)
- C2: `=20 + FILA()*1.5 + ALEATORIO.ENTRE(-5,5)` (tendencia creciente + ruido)

Calculá la correlación entre ventas de helado y ahogamientos:

```
=COEFICIENTE.CORRELACION(B2:B21, C2:C21)
```

**Pregunta:** La correlación es probablemente alta (~0.7 a 0.9). ¿Comer helado causa ahogamientos? ¿Qué tercera variable explica ambas? Respondé en una celda de texto.

---

**Checkpoint.** Al finalizar esta práctica, debés poder:
- Calcular matriz de correlación con formato condicional.
- Insertar línea de tendencia con ecuación y R² en gráfico de dispersión.
- Usar `TENDENCIA` para predecir.
- Usar `ESTIMACION.LINEAL` para regresión simple y múltiple.
- Ejecutar regresión con Analysis ToolPak e interpretar el resumen.
- Crear gráfico de residuos para diagnóstico visual.
- Distinguir correlación de causalidad con un ejemplo simulado.

---
⬅ [Anterior: 8.6 Práctica — correlación y regresión en Python](06-practica-correlacion-regresion-python.md)


# 7.8: Práctica — pruebas en Excel

No todo se hace con Python. Muchas empresas —especialmente pymes y áreas de negocio— viven en Excel. Como analista, tenés que poder ejecutar pruebas de hipótesis en ambas herramientas.

En esta práctica vas a usar el complemento **Analysis ToolPak** de Excel y funciones estadísticas nativas. Si ya hiciste la práctica en Python (sección 7.7), vas a reconocer los mismos problemas resueltos de otra forma.

> ⬅ [Anterior: 7.7 Práctica — pruebas de hipótesis en Python](07-practica-pruebas-hipotesis-python.md)

---

## Activación de Analysis ToolPak

Antes de empezar, activá el complemento si no lo tenés visible. En **Excel para Windows** o **Mac**:

1. Archivo → Opciones → Complementos.
2. Abajo, en "Administrar", elegí "Complementos de Excel" y hacé clic en "Ir".
3. Tildá **"Herramientas para análisis"** (Analysis ToolPak) y aceptá.
4. Ahora vas a ver un botón **"Análisis de datos"** en la pestaña **Datos**, a la derecha.

Si usás **Excel Online**, el ToolPak no está disponible; usá las funciones estadísticas individuales que se describen más abajo.

---

## Ejercicio 1: Prueba t para muestras independientes

**Datos.** Copiá estos tiempos de entrega (en minutos) en dos columnas de Excel, por ejemplo A1:A30 y B1:B30:

| Centro Este | Centro Oeste |
|---|---|
| 28 | 22 |
| 32 | 25 |
| 25 | 19 |
| 35 | 27 |
| 30 | 23 |
| 27 | 20 |
| 33 | 26 |
| 29 | 22 |
| 31 | 24 |
| 26 | 21 |
| 34 | 28 |
| 28 | 23 |
| 30 | 20 |
| 27 | 26 |
| 35 | 22 |
| 29 | 24 |
| 32 | 19 |
| 26 | 27 |
| 33 | 23 |
| 28 | 21 |
| 31 | 25 |
| 27 | 22 |
| 34 | 26 |
| 30 | 20 |
| 25 | 24 |
| 32 | 23 |
| 29 | 27 |
| 33 | 21 |
| 28 | 25 |
| 31 | 22 |

**Método con Analysis ToolPak:**

1. Datos → Análisis de datos → **Prueba t para dos muestras suponiendo varianzas iguales**.
2. Rango variable 1: `A1:A30`. Rango variable 2: `B1:B30`.
3. Diferencia hipotética entre medias: `0`.
4. Alfa: `0,05`.
5. Elegí un rango de salida (ej. `D1`).

**Interpretación de la tabla de salida:**

| Estadístico | Qué significa |
|---|---|
| **Media** | Promedio de cada grupo |
| **Varianza** | Dispersión de cada grupo |
| **Observaciones** | Tamaño de muestra (n) |
| **Estadístico t** | El valor t calculado |
| **P(T<=t) una cola** | p-valor para prueba de una cola |
| **P(T<=t) dos colas** | **p-valor para prueba de dos colas** ← ¡este es el que te interesa! |
| **Valor crítico de t (dos colas)** | El umbral de t para α = 0.05 |

**Consignas:**

1. ¿El p-valor de dos colas es menor a 0.05?
2. ¿Qué centro es más rápido? ¿La diferencia es significativa?
3. Probá también con "Prueba t para dos muestras suponiendo varianzas desiguales" (Welch). ¿Cambia el p-valor?

---

## Ejercicio 2: Prueba t pareada

**Datos.** Copiá estos valores en columnas A y B (10 filas):

| Antes | Después |
|---|---|
| 15 | 18 |
| 12 | 14 |
| 18 | 22 |
| 10 | 13 |
| 14 | 18 |
| 16 | 20 |
| 11 | 15 |
| 13 | 16 |
| 17 | 21 |
| 12 | 16 |

**Método con Analysis ToolPak:**

1. Datos → Análisis de datos → **Prueba t para medias de dos muestras emparejadas**.
2. Rango variable 1: columna Antes. Rango variable 2: columna Después.
3. Diferencia hipotética: `0`. Alfa: `0,05`.

**Consignas:**

1. ¿El curso mejoró la productividad? (p-valor < 0.05?)
2. ¿Cuál es la mejora promedio?
3. Creá una columna C con la fórmula `=B1-A1` y arrastrala hacia abajo. Calculá `=PROMEDIO(C1:C10)`. ¿Coincide con la diferencia de medias de la salida de ToolPak?

---

## Ejercicio 3: ANOVA de un factor

**Datos.** Organizá los datos en tres columnas (A, B, C) con 15 filas cada una. Usá los datos del ejercicio de checkout de la práctica de Python (sección 7.7, Ejercicio 3):

- Columna A (Versión A): 85, 92, 78, 95, 88, 82, 90, 87, 93, 84, 91, 86, 89, 83, 94
- Columna B (Versión B): 72, 68, 75, 70, 77, 73, 69, 76, 71, 74, 78, 72, 70, 75, 73
- Columna C (Versión C): 60, 58, 63, 55, 62, 59, 64, 57, 61, 60, 58, 63, 56, 62, 59

**Método con Analysis ToolPak:**

1. Datos → Análisis de datos → **Análisis de varianza de un factor**.
2. Rango de entrada: seleccioná las tres columnas juntas (por ejemplo `A1:C15`).
3. Agrupado por: **Columnas**. Alfa: `0,05`.

**Interpretación de la tabla de salida:**

| Elemento | Significado |
|---|---|
| **Entre grupos / Dentro de los grupos** | Fuentes de variación |
| **F** | Estadístico F |
| **Probabilidad** | **p-valor** ← ¡tu respuesta! |
| **Valor crítico para F** | Umbral para α = 0.05 |

**Consignas:**

1. ¿El p-valor es menor a 0.05? ¿Qué concluís?
2. Si es significativo, ¿cómo sabés *cuáles* grupos difieren? (Excel no tiene Tukey nativo. Podrías hacer pruebas t por pares con Bonferroni manual.)
3. Creá un gráfico de cajas (boxplot) para visualizar los tres grupos. ¿Es visible la diferencia?

---

## Ejercicio 4: Prueba chi-cuadrado

**Datos.** Copiá esta tabla de contingencia en una hoja de Excel:

| | Efectivo | Débito | Crédito |
|---|---|---|---|
| **Sucursal Norte** | 120 | 80 | 50 |
| **Sucursal Centro** | 30 | 100 | 120 |
| **Sucursal Sur** | 60 | 70 | 70 |

**Método con fórmula (sin ToolPak):**

Excel tiene la función `PRUEBA.CHI` (o `CHISQ.TEST` en inglés) que calcula el p-valor directamente:

```
=PRUEBA.CHI(rango_observado, rango_esperado)
```

Pero primero necesitás calcular el rango esperado. Para cada celda:

```
Esperado = (Total de fila × Total de columna) / Total general
```

**Paso a paso:**

1. Agregá bordes de totales: suma de cada fila (ej. `=SUMA(B3:D3)`) y de cada columna. Calculá el total general.
2. Creá una segunda tabla con los valores esperados. Para la celda Norte/Efectivo: `=(Total_fila_norte × Total_columna_efectivo) / Total_general`.
3. Usá `=PRUEBA.CHI(tabla_observada, tabla_esperada)`.

**Método con Analysis ToolPak (más limitado):**

El ToolPak no tiene chi-cuadrado de independencia directo. Podés usar `CHISQ.TEST` como se explicó arriba, o calcular el estadístico manualmente:

```
Para cada celda: (Observado − Esperado)² / Esperado
Sumá todas las celdas = estadístico χ²
```

Luego usá `=DISTR.CHICUAD.CD(χ², grados_de_libertad)` para obtener el p-valor, donde `grados_de_libertad = (filas − 1) × (columnas − 1)`.

**Consignas:**

1. ¿El p-valor es significativo?
2. ¿Qué significan los grados de libertad (gl) en este contexto?
3. Convertí la tabla a porcentajes por fila. ¿Qué patrón se ve a simple vista?

---

## Ejercicio 5: Simulación de un test A/B en Excel

**Contexto.** Vas a simular un test A/B completo en Excel, paso por paso.

**Paso 1: Tamaño de muestra.**

No hay función nativa en Excel para calcular tamaño de muestra para proporciones. Podés usar esta fórmula aproximada (para α = 0.05 y potencia = 0.80, prueba de dos colas):

```
n = (Z_alpha/2 + Z_beta)² × (p1×(1−p1) + p2×(1−p2)) / (p2−p1)²
```

Donde:
- Z_alpha/2 = `INV.NORM.ESTAND(0,975)` ≈ 1.96
- Z_beta = `INV.NORM.ESTAND(0,8)` ≈ 0.84
- p1 = 0.40 (tasa actual)
- p2 = 0.45 (tasa esperada)

Calculalo en Excel y anotá el resultado.

**Paso 2: Datos simulados.**

Excel no tiene una función directa de simulación binomial como `np.random.binomial`. Pero podés usar:

```
=SI(ALEATORIO() < tasa_de_conversion, 1, 0)
```

Generá una columna con 1500 filas (grupo control, tasa 40%) y otra con 1500 filas (grupo tratamiento, tasa 45%).

**Paso 3: Análisis.**

1. Calculá la tasa de conversión de cada grupo (`=SUMA(rango) / CONTAR(rango)`).
2. Construí la tabla de contingencia 2×2 (conversiones y no conversiones para cada grupo).
3. Usá `=PRUEBA.CHI(...)` para obtener el p-valor.

**Consignas:**

1. ¿Es significativo el resultado?
2. Recalculá la hoja con F9 (fuerza el recálculo de `ALEATORIO`). ¿Sigue siendo significativo? Probá varias veces. ¿En qué proporción de recálculos obtenés p < 0.05?

---

## Ejercicio 6: Corrección de Bonferroni manual

**Datos.** Obtuviste los siguientes p-valores de 10 pruebas distintas:

```
0.001, 0.045, 0.003, 0.120, 0.500, 0.020, 0.080, 0.350, 0.002, 0.900
```

**Consignas:**

1. Sin corregir, ¿cuáles son significativas al 5%?
2. Aplicá Bonferroni manualmente: dividí 0.05 entre 10. ¿Cuáles sobreviven?
3. ¿Cuál es el riesgo de NO aplicar ninguna corrección en este escenario?

---

## Resumen: funciones de Excel para el analista

| Prueba | Función Excel (español) | Función Excel (inglés) |
|---|---|---|
| Media | `=PROMEDIO(rango)` | `=AVERAGE(range)` |
| Desviación estándar | `=DESVEST.M(rango)` | `=STDEV.S(range)` |
| Prueba t independiente | Analysis ToolPak | Analysis ToolPak |
| Prueba t pareada | Analysis ToolPak | Analysis ToolPak |
| ANOVA un factor | Analysis ToolPak | Analysis ToolPak |
| Chi-cuadrado | `=PRUEBA.CHI(obs, esp)` | `=CHISQ.TEST(obs, exp)` |
| Valor crítico de t | `=INV.T.2C(0,05, gl)` | `=T.INV.2T(0.05, df)` |
| Distribución chi-cuad. | `=DISTR.CHICUAD.CD(x, gl)` | `=CHISQ.DIST.RT(x, df)` |
| Distribución normal inversa | `=INV.NORM.ESTAND(p)` | `=NORM.S.INV(p)` |

---

## Checkpoint — ¿Listo para el test?

Al terminar esta práctica, deberías poder:

- Ejecutar una prueba t, un ANOVA y un chi-cuadrado en Excel usando Analysis ToolPak.
- Interpretar correctamente la tabla de salida de cada prueba.
- Saber cuándo una prueba es estadísticamente significativa y traducirlo a lenguaje de negocio.
- Aplicar corrección de Bonferroni manualmente.

Si podés hacer todo esto sin consultar las secciones anteriores, estás listo para el test de autoevaluación.

---
⬅ [Anterior: 7.7 Práctica — pruebas de hipótesis en Python](07-practica-pruebas-hipotesis-python.md)


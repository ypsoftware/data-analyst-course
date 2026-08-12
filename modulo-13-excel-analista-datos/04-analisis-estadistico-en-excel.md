# 13.4: Análisis estadístico en Excel

En el Módulo 2 aprendiste estadística descriptiva; en el Módulo 7, pruebas de hipótesis; en el Módulo 8, correlación y regresión. Todo eso lo hiciste con Python. Ahora vas a hacer exactamente lo mismo, pero con Excel. La estadística no cambia; lo que cambia es la herramienta.

Excel tiene dos frentes para el análisis estadístico: las **funciones nativas** (que ya vienen con cualquier instalación) y el **Analysis ToolPak** (un complemento que agrega herramientas especializadas). En esta sección vas a aprender a usar ambos, y también las tablas de datos para análisis de sensibilidad, que es una herramienta que Python no tiene y que es exclusiva de las planillas de cálculo.

> ⬅ [Anterior: 13.3 Limpieza de datos en Excel](03-limpieza-de-datos-en-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.5 Dashboards en Excel](05-dashboards-en-excel.md)

---

## 1. Funciones estadísticas nativas

Antes de instalar nada, Excel ya trae un arsenal de funciones estadísticas. Acá están las que más vas a usar, agrupadas por propósito:

### Estadística descriptiva básica

| Función | Qué hace | Ejemplo | Equivalente Python |
|---|---|---|---|
| `PROMEDIO(rango)` | Media aritmética | `=PROMEDIO(F2:F1000)` | `df["Importe"].mean()` |
| `MEDIANA(rango)` | Valor central (robusto) | `=MEDIANA(F2:F1000)` | `df["Importe"].median()` |
| `MODA.UNO(rango)` | Valor más frecuente | `=MODA.UNO(C2:C1000)` | `df["Vendedor"].mode()[0]` |
| `DESVEST.M(rango)` | Desviación estándar muestral (divide por n−1) | `=DESVEST.M(F2:F1000)` | `df["Importe"].std()` |
| `DESVEST.P(rango)` | Desviación estándar poblacional (divide por n) | `=DESVEST.P(F2:F1000)` | `df["Importe"].std(ddof=0)` |
| `VAR.S(rango)` | Varianza muestral | `=VAR.S(F2:F1000)` | `df["Importe"].var()` |

**¿Cuándo usar .M y cuándo .P?** Si tus datos son una **muestra** de una población más grande (por ejemplo, encuestaste a 500 clientes de una cartera de 10,000), usá `.M` (muestral). Si tenés **todos los datos** de la población (por ejemplo, todas las ventas del año), usá `.P` (poblacional). En la práctica, como analista casi siempre trabajás con muestras: usá `.M`.

### Percentiles y cuartiles

| Función | Qué hace |
|---|---|
| `PERCENTIL.INC(rango; k)` | Percentil k (0 a 1) con interpolación inclusiva |
| `PERCENTIL.EXC(rango; k)` | Percentil k con interpolación exclusiva |
| `CUARTIL.INC(rango; cuartil)` | Cuartil 0 (mín), 1, 2 (mediana), 3, 4 (máx) |
| `PERCENTIL(rango; k)` | Versión legacy; usar `.INC` o `.EXC` |

**Ejemplo.** Para calcular el rango intercuartílico (IQR):

```
=CUARTIL.INC(F2:F1000; 3) - CUARTIL.INC(F2:F1000; 1)
```

O alternativamente:

```
=PERCENTIL.INC(F2:F1000; 0.75) - PERCENTIL.INC(F2:F1000; 0.25)
```

### Curtosis y asimetría

| Función | Qué mide |
|---|---|
| `CURTOSIS(rango)` | Qué tan "puntiaguda" es la distribución respecto a la normal. Curtosis normal = 0 (Excel usa exceso de curtosis) |
| `COEFICIENTE.ASIMETRIA(rango)` | Asimetría. Positivo = cola derecha más larga; negativo = cola izquierda más larga |

**Interpretación rápida:**
- Asimetría > 1 o < −1: distribución muy asimétrica, no uses la media como referencia.
- Curtosis > 2: colas muy pesadas, los outliers son más probables de lo que sugiere una distribución normal.

**Ejemplo aplicado.** Antes de hacer un test t (que asume normalidad aproximada), chequeá estas dos funciones. Si la asimetría es 2.3 y la curtosis es 5.1, tus datos están lejos de ser normales y el test t te puede dar resultados engañosos. Considerá una prueba no paramétrica (Mann-Whitney) o transformá los datos (logaritmo, raíz cuadrada).

### Correlación

```
=COEFICIENTE.CORRELACION(rango1; rango2)
```

Devuelve el coeficiente de correlación de Pearson entre dos variables. Rango: −1 a +1.

**Ejemplo.** ¿Existe relación entre el precio de un producto y la cantidad vendida?

```
=COEFICIENTE.CORRELACION(F2:F1000; E2:E1000)
```

Resultado: −0.32. Correlación negativa débil: cuando el precio sube, la cantidad baja un poco, pero la relación no es fuerte.

---

## 2. Analysis ToolPak: el laboratorio estadístico de Excel

El Analysis ToolPak es un complemento que viene con Excel pero no está activado por defecto. Agrega herramientas para hacer análisis que con funciones sueltas serían muy engorrosos: estadística descriptiva completa, regresión lineal, ANOVA, pruebas t, histogramas, correlación matricial y más.

### Activarlo

1. *Archivo → Opciones → Complementos*.
2. Abajo, en *Administrar: Complementos de Excel*, clic en *Ir...*
3. Marcá **Herramientas para análisis** (Analysis ToolPak) y **Herramientas para análisis - VBA** (opcional).
4. Aceptar. Ahora en la pestaña *Datos* aparece un nuevo grupo: **Análisis**.

Si no ves "Herramientas para análisis" en la lista, es que tu versión de Excel no lo incluye. La versión web y las versiones para Mac anteriores a 2016 no lo tienen. En esos casos, usá las funciones nativas una por una o hacé el análisis en Python y exportá los resultados a Excel.

### Estadística descriptiva

Genera un resumen completo en un solo paso: media, mediana, moda, desviación estándar, varianza, curtosis, asimetría, rango, mínimo, máximo, suma, conteo y percentiles.

1. *Datos → Análisis → Estadística descriptiva → Aceptar*.
2. **Rango de entrada:** seleccioná tus columnas numéricas (ej: `F1:F1000`).
3. **Agrupado por:** Columnas.
4. Marcá **Rótulos en la primera fila** si tu rango incluye el encabezado.
5. Elegí *En una hoja nueva* o *Rango de salida*.
6. **Fundamental:** Marcá **Resumen de estadísticas**. También podés marcar *Nivel de confianza para la media* (te da el intervalo de confianza del 95%).
7. Aceptar.

Resultado (datos de ejemplo):

| | Importe |
|---|---|
| Media | 1285.43 |
| Error típico | 48.72 |
| Mediana | 1050.00 |
| Moda | 1200.00 |
| Desviación estándar | 623.15 |
| Varianza de la muestra | 388,318.12 |
| Curtosis | 4.21 |
| Coeficiente de asimetría | 1.87 |
| Rango | 9500.00 |
| Mínimo | 50.00 |
| Máximo | 9550.00 |
| Suma | 209,525.00 |
| Cuenta | 163 |
| Nivel de confianza (95.0%) | 96.23 |

**Lectura crítica de este resumen:**
- Asimetría 1.87 indica cola derecha larga → la media (1285) es mayor que la mediana (1050) porque los valores altos tiran para arriba.
- Curtosis 4.21 confirma colas pesadas → hay más valores extremos de lo esperable en una normal.
- Conclusión: **no uses la media como valor típico** para este dataset. Reportá la mediana ($1,050) como referencia central y el IQR como dispersión.

### Regresión lineal

1. *Datos → Análisis → Regresión → Aceptar*.
2. **Rango Y de entrada:** variable dependiente (lo que querés predecir).
3. **Rango X de entrada:** variables independientes (predictores). Deben ser columnas contiguas.
4. Marcá *Rótulos* si incluiste encabezados.
5. Marcá *Nivel de confianza* y dejá 95%.
6. Elegí salida en hoja nueva.
7. Opcional: marcá *Residuos* y *Gráficos de residuos* para diagnóstico.

**Ejemplo.** ¿El precio de venta de una propiedad depende de sus metros cuadrados y de su antigüedad?

- Rango Y: Precio (columna D)
- Rango X: Metros² (columna E) y Antigüedad (columna F)

Resultado abreviado:

```
Estadísticas de la regresión
R²:                          0.621
R² ajustado:                 0.618
Error típico:                15,234.10
Observaciones:               250

ANOVA
                   gl    SC          MC          F        p-valor
Regresión          2     9.47E+10    4.74E+10    204.3    1.2E-55
Residuos           247   5.73E+10    2.32E+08
Total              249   1.52E+11

Coeficientes:
                   Coef    Error típ.  Estadístico t  p-valor   Inferior 95%  Superior 95%
Intercepción       45,230  8,124.50    5.567          6.5E-08   29,230        61,230
Metros²            2,340   112.30      20.840         2.1E-55   2,119         2,561
Antigüedad         -890    145.60      -6.112         3.4E-09   -1,177        -603
```

**Interpretación de la salida de regresión del ToolPak:**

| Elemento | Interpretación |
|---|---|
| **R² = 0.621** | El 62.1% de la variabilidad del precio se explica por metros² y antigüedad. El 37.9% restante se debe a otros factores (ubicación, estado, etc.). |
| **R² ajustado = 0.618** | Similar al R² pero penaliza agregar predictores irrelevantes. Si agregás una variable y R² ajustado baja, esa variable no aporta. |
| **F = 204.3, p < 0.001** | El modelo en su conjunto es significativo. Al menos uno de los predictores tiene relación real con el precio. |
| **Coef Metros² = 2340** | Por cada metro cuadrado adicional, el precio aumenta en promedio $2,340, **manteniendo la antigüedad constante**. |
| **Coef Antigüedad = −890** | Por cada año adicional de antigüedad, el precio disminuye en promedio $890, **manteniendo los metros² constantes**. |
| **p-valor de cada coef** | Ambos < 0.001: metros² y antigüedad son predictores estadísticamente significativos del precio. |
| **Intercepción = 45,230** | Precio teórico de una propiedad de 0 m² y 0 años (no tiene interpretación práctica; es un artefacto matemático). |

**Los residuos que exporta el ToolPak** son fundamentales para el diagnóstico. Si los activaste, revisá:
- **Gráfico de residuos vs. predichos:** los puntos deben estar dispersos sin patrón. Si ves un embudo (más dispersión a la derecha), hay heterocedasticidad.
- **Gráfico de probabilidad normal:** los puntos deben caer sobre la diagonal. Desviaciones grandes indican no normalidad de residuos, lo cual afecta la validez de los p-valores.

### Prueba t para dos muestras

Compara si las medias de dos grupos son estadísticamente diferentes.

1. *Datos → Análisis → Prueba t para muestras independientes* (o *para medias de dos muestras emparejadas* si son datos pareados, como antes/después).
2. **Rango Variable 1:** datos del grupo A (ej: ingresos de clientes que recibieron campaña).
3. **Rango Variable 2:** datos del grupo B (ej: ingresos de clientes del grupo control).
4. **Diferencia hipotética entre las medias:** 0 (lo usual: "no hay diferencia").
5. Marcá *Rótulos* si incluiste encabezados.
6. Alfa: 0.05.

**Ejemplo de salida (dos muestras, varianzas iguales):**

```
                               Variable 1    Variable 2
Media                          1,320.50      1,245.30
Varianza                       84,230.10     79,450.80
Observaciones                  150           150
Diferencia hipotética          0
Grados de libertad             298
Estadístico t                  2.31
P(T<=t) una cola               0.0107
Valor crítico de t (una cola)  1.650
P(T<=t) dos colas              0.0215
Valor crítico de t (dos colas) 1.968
```

**Interpretación:**
- Diferencia de medias: 1,320.50 − 1,245.30 = $75.20 a favor del grupo A.
- **p-valor dos colas = 0.0215 < 0.05**: la diferencia es estadísticamente significativa. Hay evidencia de que la campaña aumentó el ingreso promedio.
- **Pero ojo con el tamaño del efecto:** $75.20 de diferencia. ¿Es relevante para el negocio? Si la campaña costó $50 por cliente, la ganancia neta es $25.20. No es despreciable, pero tampoco revolucionario. Siempre acompañá el p-valor con el tamaño del efecto y el contexto de negocio.

### ANOVA de un factor

Compara las medias de tres o más grupos.

1. *Datos → Análisis → Análisis de varianza de un factor → Aceptar*.
2. **Rango de entrada:** todas las columnas de los grupos, juntas (ej: columnas B, C, D para regiones Norte, Sur, Este).
3. Alfa: 0.05.

**Ejemplo.** ¿El ticket promedio es distinto entre las regiones Norte, Sur y Este?

Salida del ToolPak:

```
Origen de las variaciones    SC         gl   MC         F       p-valor   F crítico
Entre grupos                 4,521,300  2    2,260,650  5.42    0.0049    3.02
Dentro de los grupos         62,450,800 150  416,339
Total                        66,972,100 152
```

**Interpretación:**
- **F = 5.42, p = 0.0049 < 0.05**: al menos una región tiene un ticket promedio diferente de las demás. Rechazamos la hipótesis nula de que todas las medias son iguales.
- **Pero ANOVA no te dice cuál región es diferente.** Para eso necesitás una prueba post-hoc (Tukey, Bonferroni), que Excel no incluye. Opciones: (a) hacer pruebas t por pares con corrección de Bonferroni manual, (b) exportar los datos a Python y usar `statsmodels`, (c) mirar los promedios de cada grupo en una tabla dinámica y usar el sentido común para identificar la región que se desvía.
- **SC:** Suma de Cuadrados; **gl:** grados de libertad; **MC:** Media de Cuadrados (SC/gl).

### Histograma

El ToolPak también genera histogramas con la frecuencia y el porcentaje acumulado.

1. *Datos → Análisis → Histograma*.
2. **Rango de entrada:** columna con los datos.
3. **Rango de clases (bins):** opcional. Si no lo ponés, Excel elige automáticamente.
4. Marcá *Crear gráfico* y *Porcentaje acumulado* si te interesa.

Para control fino sobre los bins, creá una columna auxiliar con los límites (ej: 0, 500, 1000, 1500, 2000, 3000, 5000) y usala como Rango de clases. Esto te da el mismo control que `bins=` en `plt.hist()` de matplotlib.

---

## 3. Tablas de datos para análisis de sensibilidad (what-if)

Una tabla de datos te permite ver cómo cambia el resultado de una fórmula cuando variás una o dos variables de entrada. Es una herramienta que no tiene equivalente directo en Python y que es extremadamente útil para análisis de negocio.

Hay dos tipos: tabla de datos de **una variable** y de **dos variables**.

### Tabla de datos de una variable

**Escenario.** Vendés un producto a $120 con un costo de $80. Tu ganancia por unidad es de $40. Pero el precio no es fijo: tu competencia mueve sus precios y vos querés saber cómo cambia tu margen si ajustás tu precio entre $90 y $150.

**Procedimiento:**
1. Prepará la hoja:
   - En B1: el precio actual ($120)
   - En B2: el costo unitario ($80)
   - En B3: la cantidad vendida (estimás 1,000 unidades fijas)
   - En B4: la fórmula de ganancia total: `=(B1 - B2) * B3`
2. Creá una columna con los precios hipotéticos (D1 a D13, de 90 a 150 en saltos de 5).
3. En E1 (celda una columna a la derecha y una fila arriba de los valores): escribí `=B4` (referencia a la celda de ganancia).
4. Seleccioná el rango **D1:E13** (incluye la columna de precios, la fórmula arriba a la derecha, y el espacio vacío debajo).
5. *Datos → Análisis Y si → Tabla de datos*.
6. **Celda de entrada (columna):** B1 (el precio que vamos a variar). Dejá vacía la celda de entrada (fila).
7. Aceptar.

Excel llena la columna E con la ganancia calculada para cada precio en D. Ahora ves que si bajás el precio a $90, la ganancia cae a $10,000. Pero si lo subís a $150, sube a $70,000 — siempre que la cantidad vendida se mantenga (supuesto fuerte, pero útil para el primer análisis).

### Tabla de datos de dos variables

**Mismo escenario, más realista.** El precio no solo afecta el margen por unidad; también afecta cuántas unidades vendés. Querés ver la ganancia total para combinaciones de precio y cantidad.

**Procedimiento:**
1. En A1, poné `=B4` (la ganancia total).
2. En A2 a A10: precios hipotéticos (90, 100, ..., 170).
3. En B1 a G1: cantidades hipotéticas (500, 750, 1000, 1250, 1500, 1750).
4. Seleccioná **A1:G10**.
5. *Datos → Análisis Y si → Tabla de datos*.
6. **Celda de entrada (fila):** B3 (cantidad).
7. **Celda de entrada (columna):** B1 (precio).
8. Aceptar.

Resultado: una matriz de 9×6 con la ganancia para cada combinación precio-cantidad. A simple vista identificás que la combinación precio $130, cantidad 1,500 da la mayor ganancia ($75,000). Esto es un análisis de sensibilidad básico que antes requería programación.

**Limitación importante:** las tablas de datos recalculan la hoja para cada combinación. Si tu hoja tiene muchas fórmulas pesadas (decenas de miles de BUSCARX), una tabla de datos de 100 celdas puede tardar varios segundos o incluso minutos. Para análisis de sensibilidad complejos, Python con bucles vectorizados de pandas es mucho más rápido.

---

## 4. Análisis de regresión con funciones nativas

Si no querés usar el ToolPak (o no lo tenés disponible), podés hacer una regresión lineal simple con funciones nativas. Es más trabajo, pero te da control total.

### Pendiente e intercepto

```
=PENDIENTE(conocidos_y; conocidos_x)
=INTERSECCION.EJE(conocidos_y; conocidos_x)
```

**Ejemplo.** Predecir ventas en función del gasto en publicidad:

```
=PENDIENTE(B2:B100; A2:A100)   → β1 (cuánto aumentan las ventas por cada $1 extra en publicidad)
=INTERSECCION.EJE(B2:B100; A2:A100)   → β0 (ventas cuando el gasto en publicidad es 0)
```

### R²

```
=COEFICIENTE.R2(conocidos_y; conocidos_x)
```

### Predicción

```
=TENDENCIA(conocidos_y; conocidos_x; nuevo_x)
```

**Ejemplo.** Si gastaste históricamente entre $500 y $5,000 en publicidad, ¿qué ventas esperarías con $7,500?

```
=TENDENCIA(B2:B100; A2:A100; 7500)
```

**Advertencia de extrapolación.** $7,500 está fuera del rango observado ($500–$5,000). La predicción asume que la relación lineal se mantiene, lo cual es peligroso. Quizás a partir de $6,000 la publicidad adicional tiene rendimientos decrecientes. La función `TENDENCIA` no lo sabe; vos sí.

---

## 🔧 Verificación

Usando el dataset de ventas limpio de la sección anterior:

1. Generá un resumen de estadística descriptiva con el ToolPak para la columna Importe. ¿La media es mayor que la mediana? ¿Qué implica eso?
2. Hacé una prueba t comparando los importes del Norte vs. Sur. ¿Hay diferencia significativa?
3. Corré una regresión con el ToolPak: Importe como variable dependiente y Cantidad como predictora. ¿Cuál es el R²? Interpretá la pendiente.
4. Construí una tabla de datos de dos variables que muestre la ganancia total (`Importe − Costo`) variando Cantidad y un precio unitario hipotético. Identificá la combinación óptima.

Si los p-valores y los intervalos de confianza empiezan a tener sentido sin tener que googlear cada vez, ya estás razonando estadísticamente dentro de Excel. Y eso es justamente lo que hace un analista de datos de negocio.

---

⬅ [Anterior: 13.3 Limpieza de datos en Excel](03-limpieza-de-datos-en-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.5 Dashboards en Excel](05-dashboards-en-excel.md)

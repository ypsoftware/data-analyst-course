# 2.6: Práctica — resúmenes estadísticos en Excel

Excel es la herramienta más ubicua en oficinas de todo el mundo. Un analista que sabe extraer estadísticas descriptivas en Excel puede trabajar en cualquier empresa, con o sin acceso a Python. En esta sección vas a aplicar los conceptos de las secciones 2.2, 2.3 y 2.4 usando las funciones, tablas dinámicas y gráficos de Excel. Usamos el mismo dataset de salarios que en la sección 2.5 para que puedas comparar los resultados entre ambas herramientas.

> ⬅ [Anterior: 2.5 Práctica — resúmenes estadísticos en Python](05-practica-resumenes-estadisticos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.7 Cómo las estadísticas descriptivas engañan](07-como-las-estadisticas-descriptivas-enganan.md)

---

## Dataset de trabajo

Abrí Excel y creá una planilla nueva con los mismos datos de la sección 2.5. Copiá y pegá el bloque de abajo, o guardalo como `salarios.csv` y abrilo con `Archivo > Abrir`.

| empleado_id | departamento | antiguedad | horas_semanales | salario_mensual | evaluacion |
|---|---|---|---|---|---|
| E001 | Ventas | 2 | 40 | 3200 | 3.5 |
| E002 | Ventas | 5 | 40 | 3800 | 4.2 |
| E003 | Ventas | 1 | 20 | 1600 | 2.8 |
| E004 | Ventas | 8 | 40 | 5500 | 4.8 |
| E005 | Ventas | 3 | 40 | 3400 | 3.1 |
| E006 | IT | 4 | 40 | 5200 | 4.0 |
| E007 | IT | 6 | 40 | 6800 | 4.5 |
| E008 | IT | 2 | 40 | 4800 | 3.8 |
| E009 | IT | 10 | 40 | 9500 | 4.9 |
| E010 | IT | 1 | 40 | 4500 | 3.2 |
| E011 | Marketing | 3 | 40 | 3000 | 3.0 |
| E012 | Marketing | 7 | 40 | 4800 | 4.3 |
| E013 | Marketing | 2 | 30 | 2100 | 2.9 |
| E014 | Marketing | 5 | 40 | 3900 | 3.7 |
| E015 | Marketing | 1 | 40 | 2800 | 2.5 |
| E016 | RH | 4 | 40 | 3500 | 3.3 |
| E017 | RH | 9 | 40 | 5200 | 4.1 |
| E018 | RH | 2 | 40 | 3000 | 3.0 |
| E019 | RH | 6 | 40 | 4100 | 3.6 |
| E020 | Ejecutivo | 15 | 50 | 25000 | 4.7 |

Verificá que los números se peguen correctamente. La columna `salario_mensual` debe quedar como número, no como texto. Si Excel interpretó mal el formato, seleccioná la columna, hacé clic derecho, `Formato de celdas > Número`.

---

## 1. Funciones básicas de estadística descriptiva

Creá una tabla de resumen en una hoja nueva (`Hoja2`) con el siguiente formato. En la columna `Fórmula`, escribí exactamente lo que ves. En la columna `Resultado esperado`, anotá el valor que Excel devuelve después de ingresar la fórmula.

> Los resultados esperados que mostramos abajo se calcularon con la versión en español de Excel usando punto y coma (`;`) como separador de argumentos. Si tu Excel usa coma (`,`), reemplazá `;` por `,` en todas las fórmulas de esta sección.

| Medida | Fórmula | Resultado esperado (aprox.) |
|---|---|---|
| **Media** | `=PROMEDIO(E2:E21)` | 5,285.00 |
| **Mediana** | `=MEDIANA(E2:E21)` | 4,000.00 |
| **Moda** | `=MODA.UNO(E2:E21)` | 3,000.00 |
| **Desviación estándar (muestra)** | `=DESVEST.M(E2:E21)` | 4,957.10 |
| **Varianza (muestra)** | `=VAR.S(E2:E21)` | 24,570,815.79 |
| **Mínimo** | `=MIN(E2:E21)` | 1,600.00 |
| **Máximo** | `=MAX(E2:E21)` | 25,000.00 |
| **Rango** | `=MAX(E2:E21)-MIN(E2:E21)` | 23,400.00 |
| **Q1 (percentil 25)** | `=PERCENTIL.INC(E2:E21;0,25)` | 3,150.00 |
| **Q3 (percentil 75)** | `=PERCENTIL.INC(E2:E21;0,75)` | 5,200.00 |
| **IQR** | `=PERCENTIL.INC(E2:E21;0,75)-PERCENTIL.INC(E2:E21;0,25)` | 2,050.00 |
| **Cantidad de datos** | `=CONTAR(E2:E21)` | 20 |
| **Coeficiente de variación** | `=DESVEST.M(E2:E21)/PROMEDIO(E2:E21)` | 0.94 |

### Qué significa cada función

- **`PROMEDIO(rango)`** — suma todos los valores y divide por la cantidad. Equivalente a la media aritmética.
- **`MEDIANA(rango)`** — valor que ocupa la posición central cuando los datos están ordenados. Si hay una cantidad par de datos, devuelve el promedio de los dos valores centrales.
- **`MODA.UNO(rango)`** — valor que más se repite. Si hay empate (varios valores con la misma frecuencia máxima), devuelve el primero que encuentra en el rango. En este dataset hay tres valores que aparecen dos veces (3000, 4800 y 5200), así que el resultado depende del orden en que Excel los evalúa.
- **`DESVEST.M(rango)`** — desviación estándar muestral, usando (n − 1) en el denominador. Mide qué tan dispersos están los datos respecto a la media, en las mismas unidades que los datos originales.
- **`VAR.S(rango)`** — varianza muestral, el cuadrado de `DESVEST.M`. Está en unidades al cuadrado (USD²), por eso casi siempre preferís la desviación estándar para interpretar.
- **`MIN(rango)` y `MAX(rango)`** — los extremos del conjunto de datos.
- **`PERCENTIL.INC(rango; k)`** — valor bajo el cual cae el k% de los datos. `k` se expresa como decimal: 0,25 = percentil 25, 0,75 = percentil 75.
- **`CONTAR(rango)`** — cuenta cuántas celdas del rango contienen números. Es el tamaño de muestra (n).

### DESVEST.M vs. DESVEST.P: ¿cuál usar?

Esta es una de las confusiones más comunes al empezar. La diferencia está en el denominador de la fórmula:

| Función | División | Definición | Cuándo usarla |
|---|---|---|---|
| `DESVEST.M` / `VAR.S` | n − 1 | Estimador insesgado de la desviación/varianza poblacional a partir de una muestra. | **Casi siempre.** Tenés una muestra y querés estimar la población. |
| `DESVEST.P` / `VAR.P` | n | Desviación/varianza de los datos que tenés, tratándolos como la población completa. | Solo cuando tenés **todos** los datos de la población (por ejemplo, todos los empleados de la empresa, no una muestra). |

> **Regla práctica:** en análisis de negocio, casi siempre trabajás con muestras. Usá `DESVEST.M` y `VAR.S` por defecto. La diferencia es pequeña cuando n es grande, pero notable cuando n es chico (como en este dataset de 20 filas).

Ejemplo con nuestro dataset: `DESVEST.M` da ~4,957 mientras que `DESVEST.P` daría ~4,829. Con n = 20 la diferencia ya es visible (~2.6 %). Con n = 5 la diferencia sería mucho mayor.

### Fórmulas heredadas

Excel tiene versiones antiguas de estas funciones (`DESVEST`, `VAR`, `PERCENTIL`) que todavía funcionan por compatibilidad pero son menos precisas. Siempre usá las versiones con sufijo: `DESVEST.M`, `VAR.S`, `PERCENTIL.INC`.

---

## 2. Funciones condicionales

Las funciones `SI` te permiten calcular estadísticas solo para las filas que cumplen una condición. Son el equivalente en Excel a filtrar un DataFrame en pandas.

| Función | Sintaxis | Qué hace |
|---|---|---|
| `CONTAR.SI` | `=CONTAR.SI(rango; criterio)` | Cuenta cuántas celdas cumplen el criterio |
| `SUMAR.SI` | `=SUMAR.SI(rango; criterio; [rango_suma])` | Suma los valores de `rango_suma` donde `rango` cumple el criterio |
| `PROMEDIO.SI` | `=PROMEDIO.SI(rango; criterio; [rango_promedio])` | Promedia los valores de `rango_promedio` donde `rango` cumple el criterio |
| `CONTAR.SI.CONJUNTO` | `=CONTAR.SI.CONJUNTO(rango1; criterio1; rango2; criterio2; ...)` | Cuenta con múltiples condiciones |
| `SUMAR.SI.CONJUNTO` | `=SUMAR.SI.CONJUNTO(rango_suma; rango1; criterio1; ...)` | Suma con múltiples condiciones |
| `PROMEDIO.SI.CONJUNTO` | `=PROMEDIO.SI.CONJUNTO(rango_promedio; rango1; criterio1; ...)` | Promedia con múltiples condiciones |

### Ejemplos con nuestro dataset

Probá cada una de estas fórmulas en celdas separadas:

**1. Salario promedio solo de los empleados de IT:**
```
=PROMEDIO.SI(B2:B21;"IT";E2:E21)
```
→ Resultado esperado: 6,160.00

**2. ¿Cuántos empleados ganan más de 4,000?**
```
=CONTAR.SI(E2:E21;">4000")
```
→ Resultado esperado: 10

**3. ¿Cuántos empleados trabajan en Ventas y tienen más de 3 años de antigüedad?**
```
=CONTAR.SI.CONJUNTO(B2:B21;"Ventas";C2:C21;">3")
```
→ Resultado esperado: 2 (E002 y E004)

**4. Salario promedio de empleados con evaluación mayor o igual a 4:**
```
=PROMEDIO.SI(F2:F21;">=4";E2:E21)
```
→ Resultado esperado: ~7,571.43

> **Nota sobre los criterios:** El criterio se escribe como texto entre comillas, combinando un operador (`>`, `<`, `>=`, `=`) con el valor. Para "mayor o igual que 4000" escribís `">=4000"`. Para "igual a IT" escribís `"IT"` (sin operador).

### Diferencia entre `PROMEDIO.SI` y `PROMEDIO.SI.CONJUNTO`

`PROMEDIO.SI` acepta **un solo criterio**. Cuando necesitás filtrar por dos o más condiciones (por ejemplo: departamento = "IT" **y** antigüedad > 5), usás `PROMEDIO.SI.CONJUNTO`. La sintaxis cambia ligeramente: el rango a promediar va **primero** en `PROMEDIO.SI.CONJUNTO`, mientras que en `PROMEDIO.SI` va **último**.

---

## 3. Tablas dinámicas

Las tablas dinámicas son la herramienta más poderosa de Excel para resumir datos. Te permiten agrupar, filtrar y calcular agregados sin escribir una sola fórmula. Si solo aprendés una cosa de Excel, que sea esto.

### 3.1 Crear una tabla dinámica básica

1. Seleccioná todo el rango de datos, incluyendo los encabezados (celdas A1 a F21).
2. Andá a `Insertar > Tabla dinámica`.
3. Verificá que el rango sea correcto (`Hoja1!$A$1:$F$21`).
4. Elegí `Nueva hoja de cálculo` y presioná `Aceptar`.
5. En el panel de la derecha (`Campos de tabla dinámica`), arrastrá:
   - **`departamento`** a la zona de **Filas**.
   - **`salario_mensual`** a la zona de **Valores**.

Por defecto, Excel muestra la **Suma** de salario_mensual por departamento. Pero nosotros no queremos la suma; queremos el promedio.

### 3.2 Cambiar el tipo de agregación

1. En la zona de **Valores**, hacé clic sobre `Suma de salario_mensual`.
2. Seleccioná `Configuración de campo de valor`.
3. En la lista, elegí `Promedio`.
4. Presioná `Aceptar`.

Ahora la tabla muestra el salario promedio por departamento.

### 3.3 Agregar múltiples métricas

Arrastrá `salario_mensual` a Valores **tres veces más** (vas a tener cuatro copias del campo). Configurá cada una con un tipo de resumen distinto:

| Copia | Tipo de resumen | Qué muestra |
|---|---|---|
| 1ª | Promedio | Salario promedio por departamento |
| 2ª | Desvest (seleccioná "DesvEst" en la lista) | Desviación estándar por departamento |
| 3ª | Cuenta | Cantidad de empleados por departamento |
| 4ª | Máx | Salario más alto del departamento |

Hacé doble clic en cada encabezado de columna de la tabla dinámica y renombralo: `Promedio`, `DesvEst`, `Cantidad`, `Máximo`.

> **Mediana en tabla dinámica:** Excel no incluye "Mediana" como opción de resumen en las tablas dinámicas. Dos alternativas:
> 1. Usá Power Pivot (disponible en Excel 2016 y versiones posteriores) para crear una medida DAX: `=MEDIAN([salario_mensual])`.
> 2. Para análisis rápido, calculá la mediana con `=MEDIANA()` en una tabla auxiliar fuera de la tabla dinámica.

### 3.4 Agrupar por antigüedad

Queremos ver el salario promedio según los años de experiencia. Hay dos formas:

**Opción A: Sin agrupar.** Arrastrá `antiguedad` a **Filas**, ubicándolo por encima de `departamento`. La tabla mostrará cada año de antigüedad por separado (1, 2, 3... 15). Es útil para pocos valores únicos, pero con este dataset la tabla queda larga.

**Opción B: Agrupando en intervalos.**
1. Arrastrá `antiguedad` a **Filas** (debajo de `departamento` o en su lugar, según prefieras).
2. Hacé clic derecho sobre cualquier valor de antigüedad en la tabla dinámica.
3. Seleccioná `Agrupar`.
4. En el cuadro de diálogo, configurá:
   - **Desde:** 0
   - **Hasta:** 15
   - **Por:** 3
5. Presioná `Aceptar`.

Ahora la tabla muestra grupos: 0-2, 3-5, 6-8, 9-11 y 12-15. Esto te permite ver que los empleados con 12-15 años de antigüedad tienen salario promedio mucho más alto (el ejecutivo cae en ese grupo).

### 3.5 Agregar filtros

Arrastrá `departamento` a la zona de **Filtros**. Aparece un menú desplegable arriba de la tabla dinámica que te permite ver los datos de un solo departamento a la vez. Útil para presentaciones: creás una tabla y quien la ve puede explorar por departamento.

---

## 4. Histograma en Excel

### Método 1: Gráfico nativo de histograma (Excel 2016+)

Este es el método más rápido y te recomendamos usarlo si tu versión de Excel lo soporta:

1. Seleccioná la columna `salario_mensual` (E1 a E21, incluyendo el encabezado).
2. Andá a `Insertar > Gráficos > Insertar gráfico de estadística > Histograma`.
3. Excel genera un histograma automático. El eje X muestra los intervalos (bins) y el eje Y la frecuencia.
4. Para ajustar el ancho de los intervalos:
   - Hacé clic derecho sobre las barras > `Formato de serie de datos`.
   - En el panel lateral, buscá `Ancho de intervalo` (o `Bin width`).
   - Probá con 2000, 1000 y 500. Observá cómo cambia la forma.
   - Con ancho 2000: ves la cola derecha claramente pero perdés detalle entre 3000 y 5000.
   - Con ancho 500: ves más granularidad pero también más ruido.
   - Elegí el ancho que mejor comunique la historia de los datos sin distorsionarla.

5. Opcional: marcá `Intervalo de desbordamiento` y `Intervalo de subdesbordamiento` para agrupar los valores extremos en una sola barra (por ejemplo, todo lo que supere 10000 en una sola barra).

### Método 2: Analysis ToolPak

El ToolPak genera un histograma con tabla de frecuencias en un solo paso. Es compatible con cualquier versión de Excel.

**Paso previo: activar el complemento.** Si no lo activaste antes:
1. `Archivo > Opciones > Complementos`.
2. En el menú desplegable inferior (`Administrar`), seleccioná `Complementos de Excel` y presioná `Ir`.
3. Marcá `Herramientas para análisis` (Analysis ToolPak) y presioná `Aceptar`.

Ahora, para crear el histograma:
1. `Datos > Análisis de datos > Histograma > Aceptar`.
2. **Rango de entrada:** `$E$2:$E$21` (los salarios, sin encabezado).
3. **Rango de clases:** dejalo en blanco para que Excel calcule los intervalos automáticamente. Alternativamente, creá una columna con los límites superiores de cada bin que vos definas (por ejemplo: 2000, 4000, 6000, 8000, 10000, 26000) y seleccionala acá.
4. Marcá `Crear gráfico`.
5. Elegí dónde querés la salida (nueva hoja o rango en la hoja actual).
6. Presioná `Aceptar`.

El ToolPak genera dos columnas (clase y frecuencia) y un gráfico de barras. El gráfico del ToolPak es menos flexible que el nativo, pero la tabla de frecuencias que produce es muy útil para análisis.

---

## 5. Boxplot en Excel

### 5.1 Boxplot simple (Excel 2016+)

1. Seleccioná la columna `salario_mensual` (E1 a E21).
2. `Insertar > Gráficos > Insertar gráfico de estadística > Diagrama de caja y bigotes` (el ícono muestra una caja con bigotes).
3. Excel genera un boxplot con: mediana (línea dentro de la caja), Q1 y Q3 (bordes de la caja), bigotes que se extienden hasta el valor más alejado dentro de 1.5 × IQR, y puntos individuales para los outliers.

### 5.2 Boxplot por departamento

Este gráfico es mucho más informativo: te permite comparar la distribución de salarios entre departamentos de un vistazo.

1. Seleccioná **dos columnas** a la vez: `departamento` (B1:B21) y `salario_mensual` (E1:E21). Para seleccionar rangos no contiguos, mantené presionada la tecla `Ctrl` (o `Cmd` en Mac) mientras seleccionás.
2. `Insertar > Gráficos > Insertar gráfico de estadística > Diagrama de caja y bigotes`.
3. Excel genera automáticamente una caja por cada departamento.

**Lo que vas a ver en el gráfico:**
- **Ejecutivo:** una caja muy pequeña (un solo empleado) en la parte superior del gráfico — es un outlier en sí mismo.
- **IT:** la caja más alta y más ancha. La mediana de IT (~5,200) es la mediana más alta de los departamentos operativos. La caja es grande: los salarios de IT varían mucho.
- **Marketing y Ventas:** cajas de tamaño mediano, medianas alrededor de 3,000-3,400.
- **RH:** caja compacta, salarios agrupados cerca de la mediana.

> **Limitación del boxplot nativo de Excel:** no muestra outliers individuales con el detalle que ofrece Python/seaborn. Para un análisis minucioso, complementá con el boxplot de seaborn de la sección 2.5, o calculá manualmente los límites de los bigotes (Q1 − 1.5 × IQR y Q3 + 1.5 × IQR) y compará con los valores reales para identificar outliers.

---

## 6. Estadística descriptiva con Analysis ToolPak

El ToolPak te da **todas las medidas en un solo paso**, sin escribir una sola fórmula. Es la forma más rápida de obtener un resumen completo cuando estás en modo exploratorio.

### Activar Analysis ToolPak

Si no lo hiciste en la sección del histograma:
1. `Archivo > Opciones > Complementos`.
2. Abajo, en `Administrar`, seleccioná `Complementos de Excel` y presioná `Ir`.
3. Marcá `Herramientas para análisis` y presioná `Aceptar`.
4. Verificá que aparezca el botón `Análisis de datos` en la pestaña `Datos`.

### Generar el resumen completo

1. Andá a `Datos > Análisis de datos > Estadística descriptiva > Aceptar`.
2. **Rango de entrada:** seleccioná todas las columnas numéricas: `$C$1:$F$21` (antiguedad, horas_semanales, salario_mensual, evaluacion), **incluyendo los encabezados**.
3. Marcá `Rótulos en la primera fila`.
4. **Rango de salida:** elegí una celda vacía donde querés que empiece la tabla de resultados (por ejemplo, `$H$1`).
5. Marcá `Resumen de estadísticas`.
6. Elegí `Nivel de confianza para la media: 95 %` (esto calcula automáticamente el margen de error del intervalo de confianza).
7. Marcá `K-ésimo mayor: 1` y `K-ésimo menor: 1` si querés ver el máximo y mínimo como columnas explícitas (ya aparecen en el resumen, pero esto las agrega aparte).
8. Presioná `Aceptar`.

**El resultado es una tabla con una fila por estadístico y una columna por variable:**

| Estadístico | antiguedad | horas_semanales | salario_mensual | evaluacion |
|---|---|---|---|---|
| Media | ... | ... | 5,285.00 | ... |
| Error típico | ... | ... | 1,108.49 | ... |
| Mediana | ... | ... | 4,000.00 | ... |
| Moda | ... | ... | 3,000.00 | ... |
| Desviación estándar | ... | ... | 4,957.10 | ... |
| Varianza de la muestra | ... | ... | 24,570,815.79 | ... |
| Curtosis | ... | ... | ... | ... |
| Coeficiente de asimetría | ... | ... | ... | ... |
| Rango | ... | ... | 23,400.00 | ... |
| Mínimo | ... | ... | 1,600.00 | ... |
| Máximo | ... | ... | 25,000.00 | ... |
| Suma | ... | ... | 105,700.00 | ... |
| Cuenta | ... | ... | 20 | ... |
| Nivel de confianza (95.0%) | ... | ... | ... | ... |

El **coeficiente de asimetría** (skewness) que reporta el ToolPak confirma lo que ya sospechábamos: es positivo y alto, indicando una cola derecha pronunciada (el ejecutivo). La **curtosis** mide qué tan concentrados están los datos en el centro: un valor alto sugiere que hay un pico central marcado más valores extremos de lo que esperarías en una distribución normal.

---

## 7. Gráfico de densidad (aproximación)

Excel no tiene un gráfico de densidad nativo como el KDE de seaborn, pero podés aproximarlo combinando un histograma de muchos bins con un gráfico de línea. El resultado se parece a una curva de densidad suavizada.

### Paso a paso

1. Creá un histograma usando el **Método 2** (Analysis ToolPak) con un rango de clases que vos definas. Creá una columna auxiliar con los límites de los intervalos cada 500:
   ```
   2000
   2500
   3000
   3500
   ...
   25500
   ```
   (Son 48 intervalos, agrupando todo el rango de 1600 a 25000.)

2. Con el resultado del ToolPak, tenés dos columnas: **Clase** (el límite superior de cada bin) y **Frecuencia**.

3. Seleccioná solo la columna de **Frecuencia**.

4. `Insertar > Gráficos > Línea` o `Línea suavizada`.

5. El gráfico de línea sobre las frecuencias se asemeja a una curva de densidad. Cuantos más bins uses, más suave se ve.

### Alternativa con gráfico combinado

Para un resultado más impactante, combiná barras y línea:
1. Creá el histograma (Método 1).
2. Hacé clic derecho sobre el gráfico > `Cambiar tipo de gráfico`.
3. Elegí `Combinado`: `Columna agrupada` para la frecuencia y `Línea` para la misma serie.
4. Esto superpone la curva sobre las barras del histograma, similar a lo que hace seaborn con `kde=True` en un `histplot`.

---

## 🔧 Ejercicio integrador

Con el dataset de salarios, completá las siguientes tareas. No hace falta que sigas el orden exacto, pero sí que las hagas todas antes de mirar la verificación.

### Tarea 1 — Tabla dinámica por departamento

Creá una tabla dinámica que muestre, por departamento:
- Salario promedio.
- Desviación estándar.
- Cantidad de empleados.
- Salario máximo.

Formateá los números para que se lean con separador de miles y cero decimales.

### Tarea 2 — Filtro de antigüedad

Sobre la tabla anterior, agregá un filtro para mostrar solo los empleados con más de 3 años de antigüedad. ¿Qué departamento queda con un solo empleado? ¿Cómo cambian los promedios al excluir a los más nuevos?

### Tarea 3 — Histograma

Generá un histograma de `salario_mensual` con el **Método 1** (gráfico nativo). Probá tres anchos de intervalo distintos (500, 2000 y 5000). En una celda al lado del gráfico, escribí cuál te parece mejor y por qué.

### Tarea 4 — Boxplot por departamento

Creá un boxplot por departamento. En celdas aparte, respondé:
- ¿Cuál departamento tiene la mediana más alta?
- ¿Cuál departamento tiene el IQR más grande (la caja más ancha)?
- ¿Qué departamento tiene un outlier visible? ¿A qué empleado corresponde?

### Tarea 5 — ToolPak

Ejecutá "Estadística descriptiva" con Analysis ToolPak para las cuatro variables numéricas. Compará los resultados con la tabla de funciones que armaste en la sección 1. ¿Coinciden la media, mediana y desviación estándar? Si hay diferencias, ¿a qué se deben?

### Tarea 6 — Comparación con Python

Abrí el notebook o script de la sección 2.5 y compará los resultados de `df['salario_mensual'].describe()` con los que obtuviste en Excel. ¿Coinciden el Q1, la mediana y el Q3? ¿Coinciden la desviación estándar? Si hay diferencias en los percentiles, revisá qué método de interpolación usa cada herramienta (`PERCENTIL.INC` en Excel vs. el método por defecto de pandas).

---

## 🔧 Verificación: ¿lo lograste?

Marcá cada casillero solo si podés hacerlo sin mirar la respuesta:

- [ ] Calcular media, mediana, moda, desviación estándar, varianza, percentiles, IQR y rango con funciones de Excel, y explicar la diferencia entre `DESVEST.M` y `DESVEST.P`.
- [ ] Usar `PROMEDIO.SI`, `CONTAR.SI` y sus variantes con múltiples criterios (`CONJUNTO`) para análisis condicional.
- [ ] Crear una tabla dinámica, cambiar el tipo de agregación (suma → promedio → desviación estándar), agregar múltiples métricas y aplicar filtros.
- [ ] Agrupar valores numéricos en intervalos dentro de una tabla dinámica.
- [ ] Generar un histograma, ajustar el ancho de intervalo manualmente y explicar cómo la elección del ancho cambia la interpretación de la distribución.
- [ ] Generar un boxplot simple y un boxplot por categoría (departamento), identificando mediana, IQR, bigotes y outliers.
- [ ] Activar el complemento Analysis ToolPak y ejecutar "Estadística descriptiva" para obtener el resumen completo en un solo paso.
- [ ] Interpretar el coeficiente de asimetría y la curtosis que reporta el ToolPak.
- [ ] Comparar los resultados obtenidos en Excel con los de Python (sección 2.5) y explicar cualquier diferencia por el método de interpolación o por la fórmula de varianza usada.

---
⬅ [Anterior: 2.5 Práctica — resúmenes estadísticos en Python](05-practica-resumenes-estadisticos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.7 Cómo las estadísticas descriptivas engañan](07-como-las-estadisticas-descriptivas-enganan.md)

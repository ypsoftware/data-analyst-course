# RESPUESTAS — Módulo 2: Estadística Descriptiva

> **Atención:** leé estas respuestas solo después de haber completado el test por tu cuenta.

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-tipos-de-datos-y-datos-estructurados.md)

---

### Pregunta 1
**C)** Nivel de satisfacción (bajo, medio, alto)

Es ordinal porque las categorías tienen un orden natural, pero no hay una distancia fija entre ellas. Temperatura es numérica continua, cantidad de hijos es numérica discreta, y país de origen es categórica nominal.

---

### Pregunta 2
**C)** Categórica nominal

Aunque los códigos postales están formados por dígitos, no representan cantidades. No tiene sentido calcular "el código postal promedio". Son etiquetas que identifican zonas geográficas, sin orden intrínseco.

---

### Pregunta 3
**A)** $2,000

Hay 10 valores. Ordenados: 2000 (×9), 30000. n = 10 (par), la mediana es el promedio de los valores en las posiciones 5 y 6. Ambos son 2000, por lo tanto la mediana es $2,000.

---

### Pregunta 4
**B)** Porque descarta valores extremos, como la mediana, pero promedia el resto, como la media

La media recortada elimina un porcentaje fijo de valores en ambos extremos (protección contra outliers, como la mediana) y luego calcula la media de los valores restantes (usando más datos que la mediana).

---

### Pregunta 5
**C)** Tiene cola a la derecha (asimetría positiva)

Cuando hay valores muy altos (outliers hacia la derecha), arrastran la media hacia arriba, pero la mediana —que solo depende del orden— se mantiene cerca del centro de la masa de datos. Media > Mediana es el signo clásico de asimetría positiva.

---

### Pregunta 6
**C)** Rango intercuartílico (IQR)

El IQR solo depende de Q1 y Q3 (los percentiles 25 y 75). Un valor extremo no cambia estos cuartiles. La varianza y la desviación estándar usan todos los datos y elevan las desviaciones al cuadrado, lo que las hace muy sensibles a outliers. El rango también es sensible porque usa solo el mínimo y el máximo.

---

### Pregunta 7
**A)** Producto A, porque su coeficiente de variación es 0,50 (50 %)

CV_A = 4/8 = 0,50 (50 %). CV_B = 10/80 = 0,125 (12,5 %). Aunque B tiene mayor desviación estándar absoluta, en términos relativos a su media, A es mucho más disperso. El CV permite comparar dispersión entre escalas distintas.

---

### Pregunta 8
**B)** La desviación estándar mide dispersión de los datos individuales; el error estándar mide precisión de la estimación de la media

SD describe cuánto varían los datos alrededor de la media. SE = SD / √n describe qué tan precisa es tu estimación de la media poblacional. Son conceptos distintos con interpretaciones distintas.

---

### Pregunta 9
**C)** Disminuye, porque la estimación de la media es más precisa

SE = SD / √n. Al aumentar n, el denominador crece y por lo tanto SE disminuye. Esto refleja que con más datos, nuestra estimación de la media poblacional es más precisa (oscila menos entre muestras).

---

### Pregunta 10
**B)** La altura total de la caja

La caja del boxplot se extiende desde Q1 (borde inferior) hasta Q3 (borde superior). La altura de la caja = Q3 − Q1 = IQR. Los bigotes se extienden hasta 1,5 × IQR desde los cuartiles.

---

### Pregunta 11
**C)** Se pierde detalle; la distribución se ve más suave y con menos barras

Bins más anchos agrupan más datos en cada barra. Esto suaviza la distribución y puede ocultar patrones finos (como bimodalidad o gaps). Bins demasiado angostos muestran ruido. El arte está en encontrar el equilibrio.

---

### Pregunta 12
**B)** No depende de la elección arbitraria del ancho de bin

A diferencia del histograma, donde la elección del ancho de bin puede cambiar drásticamente la apariencia, el KDE produce una curva suave basada en una estimación de densidad. Sin embargo, el KDE sí depende del parámetro de ancho de banda (bandwidth), que también influye en la suavidad de la curva.

---

### Pregunta 13
**C)** La muestra contenga dos subgrupos con comportamientos distintos

Una distribución bimodal sugiere fuertemente que hay dos poblaciones mezcladas. En vez de calcular una sola media, conviene separar los datos por el factor que causa la bimodalidad (ej. turno matutino vs. vespertino, hombres vs. mujeres) y analizar cada grupo por separado.

---

### Pregunta 14
**B)** La distribución tiene cola a la derecha (asimetría positiva)

Si la mediana está más cerca de Q1, significa que el 50 % inferior de los datos está más comprimido (la primera mitad de la caja es más corta) y el 50 % superior está más disperso (la segunda mitad de la caja es más larga). Eso produce una cola hacia la derecha.

---

### Pregunta 15
**B)** Un resumen con media, desviación estándar, mínimo, cuartiles y máximo de las columnas numéricas

`describe()` es el método más rápido para obtener estadísticas descriptivas en pandas. Por defecto incluye count, mean, std, min, 25 %, 50 %, 75 % y max para cada columna numérica. Con `include='all'` también resume columnas categóricas.

---

### Pregunta 16
**B)** La primera es la desviación estándar; la segunda es el error estándar de la media

`df['salario'].std()` calcula la desviación estándar muestral. Dividirla por √n la convierte en el error estándar de la media, que cuantifica la precisión de la media como estimador.

---

### Pregunta 17
**C)** `=MEDIANA()`

`=PROMEDIO()` calcula la media, `=MODA.UNO()` calcula la moda, `=PERCENTIL.INC()` calcula un percentil específico (por ejemplo, `=PERCENTIL.INC(rango;0,5)` también daría la mediana). Pero la función directa para la mediana es `=MEDIANA()`.

---

### Pregunta 18
**A)** `DESVEST.M` usa (n − 1) para muestras; `DESVEST.P` usa n para poblaciones completas

La "M" viene de "muestra" y la "P" de "población". En análisis de negocio, casi siempre trabajás con muestras, por lo que `DESVEST.M` (o `DESVEST` a secas en versiones anteriores) es la que más vas a usar.

---

### Pregunta 19
**B)** Comparar dólares nominales de épocas distintas sin ajustar por inflación distorsiona la comparación

Un dólar de 1939 compra mucho más que un dólar de 2009. Comparar recaudaciones en valores nominales, sin ajustar por inflación, hace que la comparación no signifique lo que parece significar. Ajustada a dólares de hoy, *Lo que el viento se llevó* recauda más que Avatar.

---

### Pregunta 20
**C)** La mediana (para detectar si la media está inflada por valores extremos)

En distribuciones de ingreso/gasto, unos pocos clientes con valores muy altos pueden inflar la media. Si la mediana es, por ejemplo, $120, sabés que la media de $350 está distorsionada por los clientes grandes y que el cliente "típico" gasta mucho menos.

---

### Pregunta 21
**B)** Controlar la estacionalidad: comparar diciembre con diciembre del año anterior (interanual), no con noviembre

Diciembre siempre vende más que noviembre en comercio minorista por las fiestas, sin importar la estrategia. La comparación que aísla el efecto de la estrategia es diciembre de este año contra diciembre del año anterior.

---

### Pregunta 22
**B)** Usan distinta unidad de análisis: contar productos da una historia, contar ingresos da la opuesta, porque los productos estrella (pocos) concentran la mayor parte del ingreso

Es el mismo fenómeno que el caso de las escuelas y los estudiantes (Pregunta 24): la conclusión depende de qué estás contando. Los productos de nicho, que son muchos, vendieron menos; los pocos productos estrella, que concentran el grueso del ingreso, vendieron más.

---

### Pregunta 23
**B)** Ajuste por inflación (valores nominales vs. reales) y control de estacionalidad (comparación interanual)

Comparar años sin ajustar por inflación confunde crecimiento real con ilusión monetaria. Comparar meses consecutivos sin controlar estacionalidad confunde un patrón calendario recurrente con un cambio real de tendencia. Son dos ajustes distintos para dos tipos de comparación distintos.

---

### Pregunta 24
**C)** Están usando distinta unidad de análisis: escuelas vs. estudiantes; si las escuelas que empeoraron son las más chicas, ambas afirmaciones pueden ser ciertas

Este es un caso clásico de cambio de unidad de análisis. Si las 10 escuelas más chicas (con 50 alumnos cada una) empeoraron, "la mayoría de las escuelas empeoró" es cierto (10 de 15, por ejemplo). Pero si las 5 escuelas grandes (con 5000 alumnos cada una) mejoraron, "la mayoría de los estudiantes mejoró" también es cierto. La paradoja se resuelve al identificar qué se está contando.

---

### Pregunta 25
**B)** La media bajaría notoriamente; la mediana bajaría apenas — la mediana es más robusta a valores extremos

Un solo valor extremo (el CEO) arrastra la media porque la media usa la magnitud de todos los valores. La mediana solo depende de la posición central de los datos ordenados, así que un único outlier casi no la mueve. Esta es la razón por la que preferís la mediana cuando sospechás valores extremos.

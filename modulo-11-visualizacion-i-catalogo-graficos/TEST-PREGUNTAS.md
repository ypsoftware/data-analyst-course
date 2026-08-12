# TEST — Módulo 11: Visualización I — Catálogo de gráficos

## Preguntas de autoevaluación

Respondé cada pregunta seleccionando la opción correcta. Después contrastá con `TEST-RESPUESTAS.md`. Si fallás una pregunta, volvé a la sección indicada antes de avanzar al Módulo 12.

> ⬅ [Volver a 11.8 Práctica — gráficos en Excel](08-practica-graficos-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

### Sección 11.1 — Del dato a la estética visual

**1.** ¿Cuál de las siguientes estéticas NO puede representar datos continuos?

A) Posición
B) Tamaño
C) Forma
D) Color

**2.** En una visualización de temperaturas diarias de cuatro ciudades, mapeamos temperatura al eje *y*, día del año al eje *x* y ciudad al color de línea. ¿Cuántas escalas estamos usando?

A) Dos (los dos ejes)
B) Tres (x, y, color)
C) Cuatro (una por cada ciudad)
D) Cinco (x, y, y tres colores)

**3.** ¿Cuándo conviene usar una escala logarítmica en el eje?

A) Cuando los datos tienen valores negativos
B) Cuando trabajamos con ratios o los datos abarcan varios órdenes de magnitud
C) Cuando queremos que todos los valores se vean del mismo tamaño
D) Cuando el eje representa una variable categórica

**4.** ¿Qué tipo de escala de color usarías para mostrar el porcentaje de votantes de cada partido en un mapa de municipios?

A) Escala cualitativa (colores distintos pero equivalentes)
B) Escala secuencial de un solo tono
C) Escala de acento
D) Escala divergente, porque hay más de dos partidos

---

### Sección 11.2 — Cantidades y distribuciones

**5.** ¿Por qué un gráfico de barras debe empezar en cero?

A) Porque si no, el eje *x* queda descentrado
B) Porque la longitud de la barra codifica el valor, y una barra que no empieza en cero tiene una longitud visual que no es proporcional al dato
C) Porque Excel no permite otro valor de inicio
D) Por convención estética, pero no afecta la interpretación

**6.** ¿En qué situación un dot plot (gráfico de puntos) es preferible a un gráfico de barras?

A) Cuando los valores están muy cerca de cero
B) Cuando hay muchas categorías y los valores son muy similares
C) Cuando los valores están lejos de cero y las diferencias entre ellos son lo que importa
D) Nunca; las barras siempre son mejores

**7.** ¿Cuál es el principal problema de los histogramas apilados para comparar distribuciones?

A) Ocupan demasiado espacio vertical
B) No se sabe dónde empiezan las barras que no tocan el eje, lo que hace imposible comparar sus alturas
C) Los colores se mezclan y generan confusión
D) Solo funcionan con datos continuos

**8.** ¿Qué ventaja tiene un violin plot sobre un boxplot?

A) Ocupa menos espacio
B) Es más fácil de calcular
C) Puede mostrar bimodalidad y la forma completa de la distribución
D) No requiere conocer la mediana

---

### Sección 11.3 — Proporciones

**9.** ¿En qué situación un gráfico de torta puede ser la mejor opción?

A) Cuando tenemos más de 10 categorías
B) Cuando queremos comparar la evolución de proporciones a lo largo del tiempo
C) Cuando tenemos pocas categorías y queremos enfatizar fracciones simples como 1/2 o 1/3
D) Nunca; el gráfico de torta siempre es mala elección

**10.** ¿Qué combinación de variables es adecuada para un mosaic plot?

A) Dos variables categóricas donde toda combinación es posible y cada una cubre el 100% de los datos
B) Una variable cuantitativa y una categórica
C) Dos variables cuantitativas continuas
D) Una serie temporal y una variable categórica

**11.** ¿Por qué las barras apiladas con más de 2 categorías son difíciles de interpretar?

A) Porque los colores se vuelven indistinguibles
B) Porque las barras del medio cambian de posición entre columnas, perdiendo la línea de base común
C) Porque ocupan demasiado ancho
D) Porque no se pueden etiquetar correctamente

---

### Sección 11.4 — Relaciones entre variables

**12.** ¿Cuál es la principal desventaja de un bubble chart?

A) Solo puede mostrar dos variables
B) El ojo humano es peor para comparar áreas que para comparar posiciones
C) No se puede usar con variables categóricas
D) Requiere software especializado

**13.** ¿Qué nos dice un coeficiente de correlación r = -0.9?

A) No hay relación entre las variables
B) Hay una relación positiva muy débil
C) Cuando una variable aumenta, la otra tiende a disminuir fuertemente
D) La relación es exactamente inversa y perfecta

**14.** ¿Para qué tipo de datos es especialmente útil un slopegraph?

A) Datos con muchas categorías y una sola medición
B) Datos apareados (antes/después) donde importa identificar cada elemento individual
C) Series temporales con cientos de puntos
D) Datos geoespaciales

---

### Sección 11.5 — Series temporales

**15.** ¿Por qué en una serie temporal es mejor etiquetar las curvas directamente en vez de usar una leyenda separada?

A) Porque la leyenda ocupa más memoria en el archivo
B) Porque reduce la carga cognitiva: el lector no tiene que ir y venir entre la leyenda y las curvas
C) Porque las leyendas no funcionan con gráficos de líneas
D) Porque es obligatorio según las normas ISO de visualización

**16.** ¿Qué técnica de suavizado NO sufre el problema de perder datos en los extremos de la serie?

A) Promedio móvil centrado
B) Promedio móvil con lag
C) LOESS bien configurado
D) Todos los métodos de suavizado pierden datos en los extremos

---

### Sección 11.6 — Datos geoespaciales e incertidumbre

**17.** ¿Qué distorsiona la proyección de Mercator?

A) Las áreas cerca del ecuador
B) Las áreas cerca de los polos, que se ven mucho más grandes de lo que son
C) Los ángulos de navegación
D) Las distancias entre continentes

**18.** En un mapa de coropletas, ¿qué es preferible colorear?

A) Valores totales (población total, PBI total)
B) Densidades (población por km², PBI per cápita)
C) Nombres de países
D) Siempre valores totales, independientemente del tamaño de la región

**19.** ¿Cuál es el principal problema con las barras de error?

A) Son difíciles de calcular
B) Visualmente idénticas pueden representar cosas muy distintas (desviación estándar, error estándar, intervalo de confianza...)
C) No se pueden dibujar en Excel
D) Solo funcionan con datos categóricos

**20.** ¿Qué son las barras de error graduadas?

A) Barras de error que cambian de color según el valor
B) Varias barras de error concéntricas que representan distintos niveles de confianza (ej. 80%, 95%, 99%)
C) Barras de error que solo se dibujan en gráficos 3D
D) Barras de error calculadas con un algoritmo especial de machine learning

---

### Sección 11.7 — Práctica Python

**21.** ¿Qué librería de Python está optimizada para gráficos estadísticos con una API de alto nivel?

A) Matplotlib
B) Seaborn
C) Plotly
D) Pandas

**22.** ¿Qué función de Seaborn combina un histograma y una curva de densidad en un solo gráfico?

A) `sns.boxplot()`
B) `sns.displot()` o `sns.histplot()` con `kde=True`
C) `sns.lineplot()`
D) `sns.scatterplot()`

---

### Sección 11.8 — Práctica Excel

**23.** ¿Qué herramienta de Excel permite aplicar escalas de color a celdas según su valor, similar a un heatmap?

A) Gráficos recomendados
B) Formato condicional
C) Tabla dinámica
D) Analysis ToolPak

**24.** ¿Cómo se agrega una línea de tendencia a un gráfico de dispersión en Excel?

A) Insertar > Forma > Línea
B) Clic derecho sobre los puntos del gráfico > Agregar línea de tendencia
C) Fórmula =TENDENCIA() en una celda
D) No se puede; hay que usar Python

**25.** ¿Cuál es una ventaja clave de los gráficos de barras horizontales sobre los verticales en Excel?

A) Ocupan menos espacio vertical
B) Son más fáciles de leer cuando las etiquetas de categoría son largas
C) Son el único tipo que permite etiquetas de datos
D) Siempre se ven más profesionales

---

**Fin del test.** Verificá tus respuestas en `TEST-RESPUESTAS.md`.

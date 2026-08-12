# TEST — Módulo 2: Estadística Descriptiva

## Instrucciones

- **25 preguntas** de selección múltiple.
- Una sola respuesta correcta por pregunta.
- Cada pregunta indica la sección de referencia entre paréntesis.
- Resolvé sin mirar los apuntes primero. Después contrastá con `TEST-RESPUESTAS.md`.
- Si fallás una pregunta, volvé a la sección indicada antes de avanzar al Módulo 3.

> ⬅ [Volver a 2.7 Cómo las estadísticas descriptivas engañan](07-como-las-estadisticas-descriptivas-enganan.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

### Pregunta 1 (Sección 2.1)
¿Cuál de las siguientes variables es **categórica ordinal**?

A) Temperatura en grados Celsius  
B) Cantidad de hijos  
C) Nivel de satisfacción (bajo, medio, alto)  
D) País de origen  

---

### Pregunta 2 (Sección 2.1)
Un dataset contiene una columna llamada `codigo_postal` con valores como 00142, 02108 y 1412. ¿Qué tipo de variable es?

A) Numérica continua  
B) Numérica discreta  
C) Categórica nominal  
D) Categórica ordinal  

---

### Pregunta 3 (Sección 2.2)
En una empresa, 9 empleados ganan $2,000 y el gerente general gana $30,000. ¿Cuál es la **mediana** de los salarios?

A) $2,000  
B) $4,800  
C) $30,000  
D) $16,000  

---

### Pregunta 4 (Sección 2.2)
¿Por qué la media recortada (trimmed mean) es un compromiso entre la media y la mediana?

A) Porque usa solo el valor central, como la mediana  
B) Porque descarta valores extremos, como la mediana, pero promedia el resto, como la media  
C) Porque da más peso a los valores centrales que a los extremos  
D) Porque siempre da el mismo resultado que el promedio de la media y la mediana  

---

### Pregunta 5 (Sección 2.2)
Si la media de una distribución es **mucho mayor** que la mediana, ¿qué podés afirmar sobre la forma de la distribución?

A) Es simétrica  
B) Tiene cola a la izquierda (asimetría negativa)  
C) Tiene cola a la derecha (asimetría positiva)  
D) Es bimodal  

---

### Pregunta 6 (Sección 2.3)
¿Cuál de estas medidas de dispersión es **más resistente** a valores atípicos?

A) Varianza  
B) Desviación estándar  
C) Rango intercuartílico (IQR)  
D) Rango  

---

### Pregunta 7 (Sección 2.3)
Tenés dos productos: el Producto A cuesta en promedio $8 con desviación estándar $4; el Producto B cuesta en promedio $80 con desviación estándar $10. ¿Cuál tiene **mayor dispersión relativa**?

A) Producto A, porque su coeficiente de variación es 0,50 (50 %)  
B) Producto B, porque su desviación estándar es mayor ($10 vs. $4)  
C) Producto A, porque su desviación estándar es menor en términos absolutos  
D) No se puede comparar porque las medias son muy distintas  

---

### Pregunta 8 (Sección 2.3)
¿Cuál es la diferencia entre **desviación estándar** y **error estándar**?

A) Son lo mismo; el nombre depende del software que uses  
B) La desviación estándar mide dispersión de los datos individuales; el error estándar mide precisión de la estimación de la media  
C) El error estándar siempre es mayor que la desviación estándar  
D) La desviación estándar usa (n − 1) en el denominador; el error estándar usa n  

---

### Pregunta 9 (Sección 2.3)
¿Qué le pasa al error estándar cuando el tamaño de la muestra aumenta?

A) Aumenta, porque hay más datos que medir  
B) Se mantiene igual, porque la dispersión de la población no cambia  
C) Disminuye, porque la estimación de la media es más precisa  
D) Depende únicamente de la desviación estándar; el tamaño de muestra no influye  

---

### Pregunta 10 (Sección 2.4)
¿Qué componente del boxplot representa el **rango intercuartílico (IQR)**?

A) La distancia entre los extremos de los bigotes  
B) La altura total de la caja  
C) La distancia entre la mediana y el borde superior de la caja  
D) La longitud total del gráfico, desde el valor mínimo hasta el máximo  

---

### Pregunta 11 (Sección 2.4)
En un histograma, ¿qué efecto tiene **aumentar el ancho de los bins**?

A) Se ven más detalles y patrones finos en los datos  
B) El gráfico se vuelve más preciso estadísticamente  
C) Se pierde detalle; la distribución se ve más suave y con menos barras  
D) No cambia nada, porque los datos son los mismos  

---

### Pregunta 12 (Sección 2.4)
¿Cuál es la principal ventaja de un gráfico de densidad (KDE) sobre un histograma?

A) Muestra los datos exactos, no aproximaciones  
B) No depende de la elección arbitraria del ancho de bin  
C) Siempre es más fácil de leer  
D) Oculta los outliers para no distraer  

---

### Pregunta 13 (Sección 2.4)
Si un histograma muestra **dos picos claramente separados**, lo más probable es que:

A) Los datos tengan un error de medición  
B) La media y la mediana sean iguales  
C) La muestra contenga dos subgrupos con comportamientos distintos  
D) La desviación estándar sea cero  

---

### Pregunta 14 (Sección 2.4)
¿Qué podés concluir si la mediana en un boxplot está **más cerca de Q1 que de Q3**?

A) La distribución es simétrica  
B) La distribución tiene cola a la derecha (asimetría positiva)  
C) La distribución tiene cola a la izquierda (asimetría negativa)  
D) Los datos son uniformes  

---

### Pregunta 15 (Sección 2.5)
En pandas, ¿qué devuelve `df.describe()`?

A) Solo la media de cada columna numérica  
B) Un resumen con media, desviación estándar, mínimo, cuartiles y máximo de las columnas numéricas  
C) Una tabla con todas las filas del DataFrame  
D) Un gráfico de barras de cada columna  

---

### Pregunta 16 (Sección 2.5)
¿Qué diferencia hay entre `df['salario'].std()` y `df['salario'].std() / np.sqrt(len(df))`?

A) La primera es la mediana; la segunda es la media  
B) La primera es la desviación estándar; la segunda es el error estándar de la media  
C) La primera es la varianza; la segunda es la desviación estándar  
D) Son exactamente lo mismo  

---

### Pregunta 17 (Sección 2.6)
En Excel, ¿qué función usás para calcular la **mediana**?

A) `=PROMEDIO()`  
B) `=MODA.UNO()`  
C) `=MEDIANA()`  
D) `=PERCENTIL.INC()`  

---

### Pregunta 18 (Sección 2.6)
¿Cuál es la diferencia entre `DESVEST.M()` y `DESVEST.P()` en Excel?

A) `DESVEST.M` usa (n − 1) para muestras; `DESVEST.P` usa n para poblaciones completas  
B) `DESVEST.P` es más precisa siempre  
C) `DESVEST.M` solo funciona con datos categóricos  
D) No hay diferencia; son nombres distintos para la misma función  

---

### Pregunta 19 (Sección 2.7)
Avatar (2009) recaudó \$2,923 millones en taquilla, más que cualquier otra película "en la historia". Pero *Lo que el viento se llevó* (1939) recaudó el equivalente a más de \$3,700 millones si ajustás por inflación. ¿Qué error se comete al declarar a Avatar "la película más taquillera de la historia" usando solo la cifra de 2009?

A) Ninguno; la cifra nominal es la única correcta para comparar películas  
B) Comparar dólares nominales de épocas distintas sin ajustar por inflación distorsiona la comparación  
C) El error es no usar la moda en vez de la media  
D) El error es no truncar el eje Y del gráfico  

---

### Pregunta 20 (Sección 2.2)
Una empresa reporta: "Nuestro ingreso promedio por cliente es de $350." ¿Qué información adicional es **más importante** para evaluar si esta cifra es representativa?

A) El ingreso mínimo  
B) La moda  
C) La mediana (para detectar si la media está inflada por valores extremos)  
D) El número de teléfono del director financiero  

---

### Pregunta 21 (Sección 2.7)
"Las ventas crecieron un 35 % en diciembre respecto a noviembre. ¡La nueva estrategia de precios está funcionando!" ¿Qué falta para poder afirmar esto con confianza?

A) Nada, un 35 % de crecimiento siempre es significativo  
B) Controlar la estacionalidad: comparar diciembre con diciembre del año anterior (interanual), no con noviembre  
C) Convertir el porcentaje a un gráfico de torta  
D) Calcular la desviación estándar de las ventas de diciembre  

---

### Pregunta 22 (Sección 2.7)
Un gerente de producto dice "el 70 % de nuestros productos vendió menos este mes" mientras el gerente comercial dice "el 80 % de nuestros ingresos vino de productos que aumentaron sus ventas". Ambos tienen razón. ¿Por qué?

A) Uno de los dos está manipulando los datos  
B) Usan distinta unidad de análisis: contar productos da una historia, contar ingresos da la opuesta, porque los productos estrella (pocos) concentran la mayor parte del ingreso  
C) Se refieren a meses distintos  
D) Es imposible que ambos tengan razón al mismo tiempo  

---

### Pregunta 23 (Sección 2.7)
Antes de comparar ingresos de tu empresa entre 2019 y 2025, y antes de comparar las ventas de este diciembre con las de este noviembre, ¿qué dos ajustes deberías considerar en cada caso respectivamente?

A) Redondeo de decimales y color del gráfico  
B) Ajuste por inflación (valores nominales vs. reales) y control de estacionalidad (comparación interanual)  
C) Cambiar de media a moda en ambos casos  
D) Ninguno; las comparaciones directas siempre son válidas  

---

### Pregunta 24 (Sección 2.7)
Dos analistas presentan conclusiones opuestas sobre los mismos datos de rendimiento escolar. El Analista A dice que "la mayoría de las escuelas empeoró" y el Analista B dice que "la mayoría de los estudiantes mejoró". ¿Cómo es posible que ambos tengan razón?

A) Uno de los dos está manipulando los datos  
B) Están usando distintos años como referencia  
C) Están usando distinta unidad de análisis: escuelas vs. estudiantes; si las escuelas que empeoraron son las más chicas, ambas afirmaciones pueden ser ciertas  
D) Es imposible; si los estudiantes mejoraron, las escuelas necesariamente también  

---

### Pregunta 25 (Sección 2.1–2.6)
Un dataset de salarios tiene media = \$5,285, mediana = \$4,000 y un solo valor extremo (el sueldo del CEO) muy por encima del resto. ¿Qué le pasaría a la media y a la mediana si excluís al CEO del cálculo?

A) Ambas bajarían por igual  
B) La media bajaría notoriamente; la mediana bajaría apenas — la mediana es más robusta a valores extremos  
C) Ninguna de las dos cambiaría  
D) La mediana bajaría notoriamente; la media casi no cambiaría  

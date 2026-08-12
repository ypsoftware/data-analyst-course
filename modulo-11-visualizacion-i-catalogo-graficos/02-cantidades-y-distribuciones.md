# 11.2: Cantidades y distribuciones

En esta sección vamos a cubrir dos de las preguntas más frecuentes al analizar datos: **"¿cuánto hay de cada cosa?"** (cantidades) y **"¿cómo se reparten los valores?"** (distribuciones). Son dos caras de una misma moneda: la primera compara magnitudes entre categorías, la segunda describe cómo varía una variable.

```mermaid
flowchart TD
    PREG["¿Qué querés mostrar?"] --> CANT["📊 Cantidades<br/>barras, dot plot, heatmap"]
    PREG --> DIST["📈 Distribuciones<br/>histograma, boxplot, KDE, ECDF"]
    PREG --> PROP["🥧 Proporciones<br/>barras apiladas, waffle, treemap"]
    PREG --> REL["🔗 Relaciones<br/>scatterplot, burbujas, correlograma"]
    PREG --> TIEM["⏳ Series temporales<br/>líneas, slopegraph, conectado"]
    PREG --> GEO["🗺️ Geoespacial<br/>coropletas, cartogramas, proyecciones"]
    PREG --> INCE["⚠️ Incertidumbre<br/>barras de error, bandas de confianza"]
```

> ⬅ [Anterior: 11.1 Del dato a la estética visual](01-del-dato-a-la-estetica-visual.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.3 Proporciones](03-proporciones.md)

---

## Cantidades: visualizar magnitudes

Cuando tenemos un conjunto de categorías con un valor numérico asociado —ventas por marca, habitantes por ciudad, medallas por país—, el énfasis está en la **magnitud** de esos valores. La herramienta estándar para esto es el **gráfico de barras**, pero no es la única.

### Gráficos de barras

El gráfico de barras representa cada categoría con una barra que empieza en cero y se extiende hasta el valor correspondiente. La longitud de la barra es proporcional a la cantidad.

**Ejemplo.** Las cinco películas más taquilleras del fin de semana previo a Navidad de 2017:

| Película | Recaudación (USD) |
|---|---|
| Star Wars: The Last Jedi | $71,565,498 |
| Jumanji: Welcome to the Jungle | $36,169,328 |
| Pitch Perfect 3 | $19,928,525 |
| The Greatest Showman | $8,805,843 |
| Ferdinand | $7,316,746 |

Un gráfico de barras verticales muestra de inmediato que Star Wars recaudó casi el doble que la segunda. Pero hay un problema: los títulos de películas son largos y ocupan mucho espacio horizontal.

**¿Solución?** Dos opciones:
1. Rotar las etiquetas. Funciona, pero es incómodo de leer.
2. **Usar barras horizontales.** Es la mejor solución: el texto se lee naturalmente de izquierda a derecha, y todo el gráfico queda compacto y legible. Esta es mi recomendación por defecto para datos categóricos con etiquetas largas.

#### El orden de las barras importa

Cuando las categorías **no tienen un orden natural** (marcas, países, películas), ordená las barras **de mayor a menor** (o viceversa). Nunca uses orden alfabético u otro orden arbitrario: un gráfico con barras desordenadas es confuso y no comunica nada.

**Ejemplo.** Si ordenamos las películas por la longitud del título en vez de por recaudación, perdemos toda capacidad de comparar. El ojo va a tardar el doble en encontrar cuál recaudó más.

Cuando las categorías **tienen un orden natural** (grupos de edad, meses, niveles educativos), **respetá ese orden**. No ordenes los grupos de edad por ingreso mediano aunque quede "más lindo": perdés el sentido de progresión.

### Barras agrupadas y apiladas

Cuando tenés **dos variables categóricas**, podés usar barras agrupadas o apiladas.

**Barras agrupadas** (*grouped bar plot*): dibujás un grupo de barras (una por cada valor de la segunda variable) en cada posición del eje. Son útiles pero se vuelven confusas rápido. Con 7 grupos de 4 barras cada uno, ya cuesta comparar.

**Consejo práctico:** si el gráfico agrupado te queda difícil de leer, separalo en **múltiples gráficos individuales** (uno por cada valor de la segunda variable). Esto elimina la necesidad de colores distintos y hace la comparación mucho más directa. Es lo que Wilke llama *small multiples* y es una técnica poderosa.

**Barras apiladas** (*stacked bar plot*): las barras se ponen una arriba de otra. Solo tienen sentido cuando **la suma de las partes es significativa**. Apilar ingresos medianos no tiene sentido (la suma de dos medianas no significa nada); apilar conteos de pasajeros por clase y género sí (la barra total es el total de pasajeros).

**Ejemplo.** Los pasajeros del Titanic viajaban en 1ª, 2ª o 3ª clase. Si apilamos hombres y mujeres para cada clase, la barra completa representa el total de pasajeros de esa clase. Además, si ponemos los números directamente sobre las barras, podemos eliminar el eje *y*: el gráfico es más limpio y la información más precisa.

### Gráficos de puntos (dot plots)

Las barras **deben empezar en cero**, porque la longitud de la barra codifica el valor. Pero hay casos donde esto es un problema: si todos los valores están en un rango angosto lejos del cero (digamos, entre 60 y 81), las barras serían enormes y casi idénticas. El ojo se va al medio de las barras, no a los extremos, y la comparación falla.

**Solución: el dot plot.** En vez de barras, ponemos un punto en la posición exacta del valor, y limitamos el eje al rango relevante.

**Ejemplo.** Expectativa de vida en países de América (2007). Va de ~60 años (Bolivia, Haití) a ~81 (Canadá). Con barras que empiezan en cero, todas miden casi lo mismo. Con puntos, la diferencia entre Bolivia (60) y Canadá (81) es inmediata y dramática.

> **Regla:** si tus valores están lejos de cero y las diferencias entre ellos son lo que importa, usá puntos, no barras.

![Barras vs. Dot plot — cuando los valores no empiezan en cero, los puntos muestran diferencias que las barras ocultan](files/11-02-barras-vs-dotplot.png)

### Mapas de calor (heatmaps)

Cuando tenés **muchas** categorías (20 países × 23 años), ni las barras ni los puntos funcionan: el gráfico sería una selva de elementos. En ese caso, usamos un **heatmap**: una cuadrícula donde cada celda se colorea según el valor.

**Ejemplo.** Porcentaje de usuarios de internet en 20 países, de 1994 a 2016. En un heatmap, cada fila es un país y cada columna un año. El color va de azul oscuro (0%) a amarillo claro (~95%). De un vistazo ves:
- Qué países adoptaron internet temprano (EE.UU., Canadá, Reino Unido: franja amarilla desde ~2000).
- Qué países llegaron tarde pero rápido (Israel, Francia).
- Qué países todavía tienen baja penetración en 2016.

La clave del heatmap es **el orden de las filas**. Si ordenás por penetración en 2016, el mensaje es "quiénes lideran hoy". Si ordenás por año en que superaron el 20%, el mensaje es "quiénes fueron pioneros". La misma tabla, dos historias distintas.

---

## Distribuciones: visualizar cómo se reparten los datos

Cuando queremos entender **cómo se distribuye** una variable —edades de pasajeros, temperaturas diarias, ingresos—, entramos al territorio de las distribuciones. Las herramientas principales son histogramas, gráficos de densidad, boxplots y violin plots.

### Histogramas

Un histograma divide el rango de la variable en **bins** (intervalos) de igual ancho y dibuja barras cuya altura es la cantidad de observaciones en cada bin.

**Ejemplo.** Edades de 756 pasajeros del Titanic. Un histograma con bins de 5 años muestra un pico entre 20 y 25 años (muchos adultos jóvenes), pocos niños y una cola que se extiende hasta los 70.

#### El ancho del bin es una decisión crítica

El mismo conjunto de datos se ve **completamente distinto** según el ancho de bin que elijas:

- **Bin demasiado chico (1 año):** el histograma es un peine caótico, lleno de picos y valles sin sentido.
- **Bin demasiado grande (15 años):** se pierden detalles importantes, como la caída alrededor de los 10 años (pocos niños de esa edad viajaban en el Titanic).
- **Bin adecuado (3-5 años):** se ve la forma general sin perder los detalles relevantes.

> **Regla de oro del histograma:** siempre probá varios anchos de bin. El que viene por defecto en tu software casi nunca es el mejor.

![Ancho de bin en histogramas — muy pocos bins esconden la forma, demasiados bins generan ruido](files/11-02-bins-histograma.png)

### Gráficos de densidad

En vez de contar observaciones en bins discretos, un **gráfico de densidad** estima una curva continua que representa la distribución subyacente. Técnicamente, se obtiene mediante **estimación de densidad por kernel** (KDE): se coloca una pequeña curva (típicamente una campana gaussiana) sobre cada punto de datos y se suman todas.

La densidad tiene dos ventajas sobre el histograma:
1. No depende de dónde empiezan los bins.
2. Es mucho mejor para **comparar múltiples distribuciones** en un mismo gráfico.

Pero también tiene una **trampa**: puede generar la ilusión de datos donde no los hay, especialmente en las colas. Una densidad de edades puede extenderse hacia edades negativas, lo cual es un sinsentido.

> **Regla:** siempre verificá que tu densidad no prediga valores imposibles (edades negativas, probabilidades fuera de [0,1], etc.).

El parámetro equivalente al ancho de bin es el **ancho de banda** (*bandwidth*). Muy chico = curva ruidosa y llena de picos. Muy grande = curva demasiado suave que oculta la estructura real. El kernel también importa (gaussiano, rectangular, etc.), pero con suficientes datos la elección del kernel influye poco.

### Comparar varias distribuciones: histogramas apilados no

Cuando queremos comparar la distribución de una variable entre dos o más grupos (por ejemplo, edades de hombres vs. mujeres en el Titanic), surge la tentación del **histograma apilado**: barras de mujeres sobre barras de hombres con colores distintos. **No lo uses.** Tiene dos problemas fatales:
1. No se sabe dónde empiezan las barras de mujeres (¿en cero o donde cambia el color?).
2. Las alturas de las barras de mujeres no son comparables entre sí porque cada una arranca a una altura distinta.

**Alternativas que sí funcionan:**
- **Densidades superpuestas:** curvas de distinto color en el mismo gráfico. Funcionan bien mientras las distribuciones no se solapen demasiado.
- **Densidades como proporción del total:** mostrás cuánto contribuye cada grupo a la distribución general. Muy útil para ver dónde un grupo sobrerrepresenta o subrepresenta.
- **Pirámide de edades:** dos histogramas rotados 90°, uno apuntando a la izquierda y otro a la derecha. Solo funciona para exactamente dos grupos.

> **Consejo:** para más de dos distribuciones, las densidades superpuestas suelen ser la mejor opción.

![Stacked histogram vs. densidades superpuestas — comparar distribuciones sin barras flotantes](files/11-02-stacked-vs-density.png)

### Boxplots

El **boxplot** (diagrama de caja) resume una distribución con cinco números:
- La **caja** abarca del percentil 25 al 75 (el 50% central de los datos).
- La **línea del medio** es la mediana.
- Los **bigotes** se extienden hasta el valor más lejano que no sea atípico (dentro de 1.5 veces la altura de la caja).
- Los **puntos sueltos** son valores atípicos (*outliers*).

El boxplot es simple e informativo, y escala bien cuando necesitás comparar **muchas distribuciones lado a lado** (por ejemplo, temperaturas diarias de 12 meses).

Pero tiene una limitación: **no muestra bimodalidad**. Si tus datos tienen dos picos, el boxplot te va a mostrar una caja ancha y simétrica sin revelar la estructura bimodal.

### Violin plots

El **violin plot** es una evolución del boxplot: en vez de una caja, dibuja la densidad estimada rotada 90° y espejada. El ancho del "violín" en cada valor *y* representa la densidad de puntos en ese valor.

**Ventaja sobre el boxplot:** revela bimodalidad, asimetrías y cualquier otra estructura que el boxplot oculta.

**Ejemplo.** Temperaturas diarias en Lincoln, Nebraska. El boxplot de noviembre muestra una caja ancha. El violin plot de noviembre revela **dos grupos de temperaturas**: uno alrededor de 50°F y otro alrededor de 35°F. Con el boxplot solo, esa estructura bimodal era invisible.

![Boxplot vs. Violin plot — el violin revela bimodalidad que el boxplot esconde](files/11-02-boxplot-vs-violin.png)

### Ridgeline plots

Cuando tenés **muchas** distribuciones que comparar y querés ver cómo evolucionan a lo largo de una variable ordenada (como el tiempo), el **ridgeline plot** es imbatible.

Cada distribución se dibuja como una densidad en el eje *x*, y se escalona verticalmente según la variable de agrupación (por ejemplo, cada mes del año). El resultado parece el perfil de una cadena montañosa.

**Ejemplo.** Duración de películas desde 1913 a 2005 (~100 distribuciones, una por año). El ridgeline plot muestra que en los años 20 las películas tenían duraciones muy variadas, pero desde ~1960 se estandarizaron alrededor de los 90 minutos. Un solo gráfico, 100 años de historia del cine comprensibles de un vistazo.

### ECDF: la función de distribución empírica acumulada

Tanto el histograma como la densidad dependen de parámetros que el analista elige (ancho de bin, ancho de banda). La **ECDF** (*Empirical Cumulative Distribution Function*) no requiere ninguna elección arbitraria: muestra **todos los datos**, sin resumir ni suavizar.

Una ECDF se construye ordenando los datos de menor a mayor, y graficando para cada valor *x* la proporción de observaciones que son ≤ *x*. El resultado es una curva escalonada que va de 0 a 1 (o de 0 a *n* si no normalizamos).

**¿Para qué sirve?**
- Leer percentiles directamente: la mediana es el valor donde la curva cruza 0.5. El percentil 90, donde cruza 0.9.
- Ver la forma de la distribución: una curva muy empinada al principio = muchos valores chicos. Una curva que sube lentamente = cola larga.
- Comparar distribuciones sin los sesgos del binning ni del suavizado.

![Histograma + densidad vs. ECDF — la ECDF no depende de parámetros arbitrarios como el ancho de bin](files/11-02-ecdf.png)

**Ejemplo.** Notas de 50 estudiantes en un examen (0-100 puntos). En la ECDF vemos que el 25% de los estudiantes sacó menos de 75 puntos, la mediana es 81, y el 20% sacó 90 o más. También vemos un "escalón" horizontal justo debajo de 80 —tres estudiantes sacaron 80, el siguiente sacó 76— que nos ayuda a decidir dónde poner el corte entre B y C.

### QQ-plots: ¿mis datos siguen una distribución conocida?

El **QQ-plot** (*quantile-quantile plot*) compara tus datos contra una distribución teórica (típicamente la normal). Si los puntos caen sobre la diagonal *x* = *y*, tus datos siguen esa distribución.

**Ejemplo.** Las notas de los estudiantes, contra una distribución normal. Vemos que en general siguen la curva normal, con algunas desviaciones en los extremos (el máximo teórico de 100 puntos trunca la cola superior).

**Ejemplo.** ¿La población de los condados de EE.UU. sigue una distribución log-normal? Si aplicamos logaritmo a las poblaciones y hacemos un QQ-plot contra la normal, los puntos caen casi perfectamente sobre la diagonal. Efectivamente, es log-normal.

---

## Puntos clave de esta sección

- **Cantidades:** usá barras (horizontales si las etiquetas son largas), ordenadas de mayor a menor si no hay orden natural. Si los valores están lejos de cero, usá puntos. Si hay muchas categorías, usá heatmaps.
- **Histogramas:** siempre probá varios anchos de bin.
- **Densidades:** mejores que histogramas para comparar múltiples distribuciones, pero cuidado con datos imposibles en las colas.
- **Boxplots:** buenos para muchas distribuciones lado a lado, pero no muestran bimodalidad.
- **Violin plots:** muestran la forma completa de la distribución, incluyendo bimodalidad.
- **Ridgeline plots:** ideales para ver cómo evolucionan distribuciones a lo largo del tiempo.
- **ECDF:** muestra todos los datos sin parámetros arbitrarios. Excelente para leer percentiles y comparar con precisión.
- **QQ-plot:** para verificar si tus datos siguen una distribución teórica (normal, log-normal, etc.).

---

⬅ [Anterior: 11.1 Del dato a la estética visual](01-del-dato-a-la-estetica-visual.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.3 Proporciones](03-proporciones.md)

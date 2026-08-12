# 11.5: Series temporales

Cuando una de las variables es el **tiempo**, el gráfico cambia. Los puntos ya no son independientes: tienen un orden, un antecesor y un sucesor. El tiempo impone una estructura que debemos respetar y, cuando conviene, aprovechar visualmente.

El gráfico por defecto para series temporales es el **gráfico de líneas** (*line graph*). Pero hay variantes y matices que conviene dominar.

> ⬅ [Anterior: 11.4 Relaciones entre variables](04-relaciones-entre-variables.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.6 Datos geoespaciales e incertidumbre](06-datos-geoespaciales-e-incertidumbre.md)

---

## Series temporales individuales

### De los puntos a las líneas

Una serie temporal puede empezar como un scatterplot donde el eje *x* es el tiempo y cada punto es una observación.

**Ejemplo.** Envíos mensuales al servidor de preprints bioRxiv, desde noviembre 2013 hasta abril 2018. Cada punto es la cantidad de envíos en un mes. Se ve un crecimiento sostenido.

Pero este scatterplot es distinto a los del capítulo anterior: los puntos están **equidistantes y ordenados**. Podemos —y debemos— enfatizar ese orden conectando puntos vecinos con líneas. El resultado es un **gráfico de líneas**.

Las líneas entre puntos no representan datos reales (no sabemos qué pasó entre dos meses). Son una **guía visual** que ayuda a seguir la tendencia. Es una convención aceptada; si querés ser riguroso, aclará en la leyenda: "las líneas son una guía visual".

### ¿Con puntos o sin puntos?

- **Con puntos:** enfatizás cada observación individual. Útil cuando hay pocos datos o los intervalos son irregulares.
- **Sin puntos:** enfatizás la tendencia general. El gráfico es más limpio. Ideal cuando los datos son densos (series diarias, horarias).

**Ejemplo.** Para los envíos mensuales de bioRxiv (54 puntos en 4.5 años), omitir los puntos funciona bien. La curva de crecimiento exponencial se lee con claridad.

![Serie temporal con solo puntos vs. con puntos y líneas — la línea guía el ojo hacia la tendencia](files/11-05-puntos-vs-lineas.png)

### Área bajo la curva

Rellenar el área bajo la línea con un color sólido enfatiza aún más la tendencia. **Pero solo es válido si el eje *y* empieza en cero**: el área coloreada debe ser proporcional al valor acumulado.

> **Caso real.** En diciembre de 2011, el programa *America's Newsroom* de Fox News mostró un gráfico de barras con la tasa de desempleo mensual de EE.UU. a lo largo de ese año. La escala vertical estaba tan comprimida y mal calibrada que la barra de octubre (9.0%) y la de noviembre (8.6%) —una caída real de 0.4 puntos— se veían casi de la misma altura, ocultando visualmente la mejora. Meses después, en julio de 2012, el mismo canal (esta vez en *Cavuto*, de Fox Business) mostró otro gráfico sobre un posible aumento de impuestos de 35% a 39.6%: el eje vertical arrancaba en 34 en vez de en 0, haciendo que un incremento de 4.6 puntos porcentuales pareciera una barra casi tres veces más alta que la otra. Ambos casos circulan hoy como ejemplos de manual de cómo un eje mal calibrado puede exagerar —o esconder— el mensaje real de una serie de datos a lo largo del tiempo.
> *Fuente: Media Matters for America, "A History Of Dishonest Fox Charts".*

---

## Múltiples series temporales

Cuando tenés varias series en el mismo gráfico, el desafío es mantenerlas legibles.

### El peligro de los puntos sueltos

**Ejemplo.** Tres servidores de preprints (bioRxiv, arXiv q-bio, PeerJ Preprints). Si ponemos solo puntos de tres colores, es un caos: no se sabe qué punto pertenece a qué serie. Las **líneas** resuelven esto: cada serie es una curva que el ojo sigue naturalmente.

### Etiquetas directas vs. leyendas

Una leyenda separada obliga al lector a ir y venir entre la leyenda y las curvas. Es carga cognitiva innecesaria. **Etiquetá las curvas directamente.**

**Ejemplo.** En vez de una leyenda con "bioRxiv = azul, arXiv = rojo, PeerJ = verde", escribí el nombre de cada servidor al final de su curva. El gráfico gana en claridad y elegancia.

![Leyenda separada vs. etiquetas directas sobre las curvas — eliminar el viaje de ida y vuelta](files/11-05-leyenda-vs-etiquetas.png)

### Small multiples para series temporales

Cuando tenés **muchas** series y compararlas en un solo gráfico es imposible, usá **small multiples**: un panel por cada serie, todos con la misma escala. Es la técnica más limpia para mostrar patrones individuales sin sacrificar la comparabilidad.

---

## Series temporales con dos variables de respuesta

En macroeconomía y negocios es común tener **dos variables** que evolucionan juntas en el tiempo y queremos ver cómo se relacionan. Por ejemplo:
- Precio de viviendas y tasa de desempleo.
- Ingresos y gastos de una empresa.
- Temperatura y consumo eléctrico.

### Opción A: dos gráficos de líneas apilados

Simple y directo. Cada variable en su propio panel, con escalas independientes. Pero comparar es tedioso: tenés que ir y venir entre paneles para ver si las curvas se mueven juntas o en direcciones opuestas.

### Opción B: scatterplot conectado

Graficamos una variable contra la otra (ignorando el tiempo en los ejes), y **conectamos los puntos en orden cronológico** con una línea. El resultado es un *connected scatterplot*.

**Ejemplo.** Cambio anual en precios de viviendas vs. tasa de desempleo en EE.UU., 2001-2017. En el scatterplot conectado vemos dos **espirales en sentido antihorario**: una pequeña (2001-2005) y una grande (2005-2017). Esto revela un comportamiento cíclico que en los dos gráficos de líneas separados es difícil de detectar.

**Reglas para el scatterplot conectado:**
1. **Indicá la dirección del tiempo.** Con un degradado de color (más oscuro = más reciente) o con flechas.
2. **Marcá algunos puntos de referencia temporal** (enero de cada año, o eventos clave) para que el lector no se pierda.

Sin estas pistas, el scatterplot conectado se convierte en un garabato ilegible.

### ¿Cuál es mejor?

Los gráficos de líneas separados son más fáciles de leer para la mayoría de las personas. El scatterplot conectado revela patrones cíclicos y relaciones no lineales entre las variables, pero requiere más práctica para interpretar. La elección depende de tu audiencia y del mensaje.

---

## Visualizar tendencias

A menudo, más que los puntos individuales, nos interesa la **tendencia subyacente**. Hay dos enfoques para mostrarla: suavizado y ajuste de curvas.

### Suavizado (smoothing)

**Promedio móvil.** Tomás una ventana de *k* días, calculás el promedio, y te movés día a día. Es simple pero tiene desventajas:
- La curva suavizada es más corta que la original (faltan datos al principio o al final).
- Incluso con ventanas grandes, puede tener irregularidades por cómo entran y salen los puntos de la ventana.

**LOESS** (*Locally Estimated Scatterplot Smoothing*). Ajusta polinomios locales a subconjuntos de los datos, dando más peso a los puntos cercanos. El resultado es mucho más suave que un promedio móvil. LOESS no se limita a series temporales: funciona en cualquier scatterplot.

> **Advertencia:** distintos métodos de suavizado pueden dar curvas muy distintas para los mismos datos, especialmente en los bordes. Siempre probá varias opciones antes de decidir.

![Media móvil vs. Spline cúbico (similar a LOESS) — dos enfoques para suavizar una serie con ruido](files/11-05-media-movil-vs-loess.png)

### Ajuste con forma funcional definida

Cuando conocés (o sospechás) la forma matemática de la relación, ajustar una curva con esa forma es más informativo que un suavizado genérico.

**Caso lineal.** Muchísimas relaciones en el mundo real son aproximadamente lineales. Una recta de regresión sobre un scatterplot ayuda al lector a ver la tendencia.

**Caso exponencial.** Si los envíos a bioRxiv crecen un porcentaje fijo cada mes, la curva es exponencial. Podemos ajustar una función *y* = *A*·exp(*mx*)... pero es mejor transformar los datos: **graficar en escala logarítmica** y ajustar una recta. ¿Por qué? Porque el ajuste exponencial minimiza desviaciones al cuadrado, y los valores grandes dominan el ajuste, haciendo que la curva ignore los valores chicos. En cambio, el ajuste lineal sobre datos log-transformados trata a todos los puntos de manera más equilibrada.

> **Regla:** es mejor ajustar una recta a datos transformados que una curva no lineal a datos sin transformar.

**Tipos de transformaciones comunes:**
- **Log-lineal** (eje *y* logarítmico, *x* lineal): para crecimiento exponencial.
- **Log-log** (ambos ejes logarítmicos): para leyes de potencia (*y* ~ *x^α*).
- **Lineal-log** (*y* lineal, *x* logarítmico): para relaciones logarítmicas (*y* ~ log(*x*)).

### Descomposición de series temporales

Una serie temporal puede descomponerse en componentes:
1. **Tendencia** de largo plazo (crecimiento, decrecimiento).
2. **Estacionalidad** (ciclos regulares: diario, semanal, anual).
3. **Residuo** (lo que queda: ruido aleatorio o eventos puntuales).

**Ejemplo.** La curva de Keeling (concentración de CO₂ atmosférico desde 1958, en Mauna Loa, Hawái). La descomposición revela:
- **Tendencia:** aumento sostenido de ~50 ppm en 30 años, más rápido que lineal.
- **Estacionalidad:** fluctuación anual de ~8 ppm (las plantas del hemisferio norte absorben CO₂ en primavera/verano).
- **Residuo:** fluctuaciones menores a 1.6 ppm (ruido de medición).

Esta descomposición se puede hacer con métodos como STL (*Seasonal Decomposition of Time Series by LOESS*).

---

## Puntos clave de esta sección

- **Gráfico de líneas:** el estándar para series temporales. Omití los puntos si los datos son densos. Rellená el área solo si el eje *y* empieza en cero.
- **Múltiples series:** usá líneas, no puntos sueltos. Etiquetá las curvas directamente, no con leyenda.
- **Scatterplot conectado:** para ver la relación entre dos variables que evolucionan en el tiempo. Siempre indicá la dirección temporal.
- **Suavizado:** promedio móvil (simple pero con limitaciones) o LOESS (más suave y flexible). Probá varias opciones.
- **Ajuste funcional:** preferí ajustar una recta a datos transformados (log-lineal, log-log) que una curva no lineal a datos crudos.
- **Descomposición:** separá tendencia, estacionalidad y residuo para entender qué impulsa tu serie.

---

⬅ [Anterior: 11.4 Relaciones entre variables](04-relaciones-entre-variables.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.6 Datos geoespaciales e incertidumbre](06-datos-geoespaciales-e-incertidumbre.md)

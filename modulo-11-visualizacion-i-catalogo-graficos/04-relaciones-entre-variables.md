# 11.4: Relaciones entre variables

Hasta ahora trabajamos con una o dos variables a la vez. Pero en el mundo real los datasets tienen muchas variables, y con frecuencia queremos entender **cómo se relacionan entre sí**. ¿Los autos más pesados consumen más combustible? ¿La altura y el peso de una persona están correlacionados? ¿Cómo varía la emisión de CO₂ de un país entre 1970 y 2010? Esta sección cubre las herramientas visuales para responder ese tipo de preguntas.

> ⬅ [Anterior: 11.3 Proporciones](03-proporciones.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.5 Series temporales](05-series-temporales.md)

---

## El scatterplot: la herramienta reina

El **gráfico de dispersión** (*scatterplot*) es la forma más directa de ver la relación entre dos variables cuantitativas. Cada punto representa una observación: su posición en *x* es el valor de una variable, su posición en *y* el de la otra.

**Ejemplo.** Longitud de cabeza (mm) vs. masa corporal (g) de 123 arrendajos azules (*blue jays*). Cada punto es un pájaro. Los puntos forman una nube dispersa, pero se ve una **tendencia clara**: los pájaros más pesados tienden a tener cabezas más largas.

### Agregar más dimensiones al scatterplot

¿Qué pasa si queremos meter una tercera variable? Tenemos varias opciones:

**Color.** Coloreamos los puntos según el sexo del pájaro. Resultado inmediato: a igual masa corporal, los machos tienen la cabeza más larga que las hembras (específicamente, el pico más largo). Además, las hembras son más livianas en promedio.

**Tamaño (bubble chart).** Usamos el tamaño del punto para una tercera variable numérica (por ejemplo, tamaño del cráneo). Puntos más grandes = cráneos más grandes. Pero ojo: **el ojo humano es mucho peor para comparar áreas que para comparar posiciones**. Diferencias chicas en el tamaño del cráneo se traducen en diferencias de área casi imperceptibles. Los bubble charts son visualmente atractivos pero imprecisos.

**Forma.** Podemos usar formas distintas (círculo, triángulo, cuadrado) para otra variable categórica.

**Paneles (facets).** En vez de saturar un solo gráfico, separamos en múltiples scatterplots pequeños, uno por cada valor de la variable categórica. Es casi siempre la opción más clara.

![Tres formas de agregar una tercera variable al scatterplot — color, tamaño y forma](files/11-04-color-vs-size-vs-shape.png)

### Matriz de scatterplots

Cuando tenemos **más de 3 variables cuantitativas**, podemos hacer una **matriz de dispersión** (*scatterplot matrix* o *pairs plot*): una cuadrícula donde cada celda es el scatterplot de dos variables.

**Ejemplo.** Para cabeza, masa y cráneo de los arrendajos, una matriz 3×3 muestra los tres pares posibles. De un vistazo:
- Masa vs. cabeza: tendencia positiva, separación por sexo (machos arriba, hembras abajo).
- Cráneo vs. masa: tendencia positiva, machos y hembras más mezclados.
- Cabeza vs. cráneo: relación fuerte, con la misma separación por sexo (los machos tienen picos más largos para un mismo tamaño de cráneo).

La matriz de scatterplots es transparente y precisa. Su límite práctico está en 5-6 variables: más allá, la matriz se vuelve gigante e inmanejable.

---

## Correlogramas: cuando hay demasiadas variables

Cuando tenés 7, 10 o 20 variables, ni la matriz de scatterplots alcanza. Ahí entran los **correlogramas**, que visualizan la **matriz de correlación**.

El **coeficiente de correlación *r*** mide la fuerza y dirección de la relación lineal entre dos variables:
- *r* = 1: relación lineal positiva perfecta (si una sube, la otra sube exactamente en proporción).
- *r* = 0: ninguna relación lineal.
- *r* = −1: relación lineal negativa perfecta (si una sube, la otra baja exactamente en proporción).

Valores intermedos: +0.8 es fuerte, +0.3 es débil, −0.5 es moderada negativa.

**Ejemplo.** Composición química de 214 fragmentos de vidrio forense (7 minerales: Mg, Ca, Fe, K, Na, Al, Ba). Eso da 21 correlaciones. En un correlograma:
- Cada celda de la matriz es una correlación.
- El color va de azul (*r* = −1) a rojo (*r* = +1).
- Vemos de inmediato que el magnesio está negativamente correlacionado con casi todos los demás, y que aluminio y bario tienen una correlación positiva muy fuerte.

**Mejora visual:** además del color, codificar la magnitud de la correlación con el **tamaño** de un círculo. Las correlaciones cercanas a cero se vuelven puntitos casi invisibles; las fuertes (cercanas a ±1) son círculos grandes que saltan a la vista.

**Advertencia:** los correlogramas son abstractos. Ocultan los datos originales. Mostrar *r* sin el scatterplot es peligroso: el cuarteto de Anscombe demostró que cuatro datasets con idéntica correlación (r = 0.816) pueden tener scatterplots radicalmente distintos (uno lineal, uno curvo, uno con un outlier, uno vertical). **Siempre que puedas, mostrá los datos crudos.**

![Cuarteto de Anscombe — cuatro datasets con idéntico r = 0.816 pero relaciones completamente distintas](files/11-04-anscombe.png)

### Caso real: un *r* altísimo y una relación absurda

> **Caso real.** En 2012, el cardiólogo Franz Messerli publicó una nota en el *New England Journal of Medicine* que se volvió viral: al graficar el consumo de chocolate per cápita de 23 países contra su cantidad de premios Nobel por cada 10 millones de habitantes, encontró una correlación positiva fuerte y estadísticamente significativa (*r* = 0.791, *p* < 0.0001). Suiza lideraba en ambas variables — y, dato curioso, Messerli es suizo. El propio autor aclaró que el hallazgo era una broma seria: ni el chocolate causa premios Nobel ni al revés. Lo más probable es que ambas variables estén ligadas a un tercer factor, como el nivel de desarrollo económico del país (que permite tanto comprar más chocolate como financiar más investigación). El caso se volvió un ejemplo clásico de cátedra para enseñar que **correlación no es causalidad**, incluso cuando el estudio es real, revisado por pares y el *r* es alto.
> *Fuente: Messerli, F. H. (2012). "Chocolate Consumption, Cognitive Function, and Nobel Laureates". New England Journal of Medicine.*

---

## Datos apareados: antes y después

Un caso especial son los **datos apareados** (*paired data*): dos o más mediciones de la misma cantidad bajo condiciones distintas. Por ejemplo:
- Peso de una persona antes y después de una dieta.
- Emisiones de CO₂ de cada país en 1970 y en 2010.
- Longitud del brazo derecho vs. brazo izquierdo.

En estos casos, las mediciones de un mismo par son más parecidas entre sí que con mediciones de otros pares. La visualización debe destacar **las diferencias dentro de cada par**, no los valores absolutos.

### Scatterplot con diagonal

La herramienta más simple y efectiva: scatterplot con una línea diagonal *x* = *y*.

**Ejemplo.** Emisiones de CO₂ per cápita en 166 países, 1970 vs. 2010. Cada punto es un país. La diagonal marca "mismas emisiones en ambos años". Observaciones:
- La mayoría de los puntos están **cerca** de la diagonal: las emisiones de un país son consistentes a lo largo de 40 años.
- Pero están **sistemáticamente por encima** de la diagonal: en la mayoría de los países, las emisiones de 2010 fueron mayores que las de 1970.

### Gráficos de pendiente (slopegraphs)

Cuando tenés **pocas observaciones** y te interesa la identidad de cada una, usá un **slopegraph**: dos columnas de puntos (una para cada momento), unidas por líneas. La pendiente de cada línea indica la magnitud y dirección del cambio.

**Ejemplo.** Los 10 países con mayor cambio en emisiones de CO₂ entre 2000 y 2010. El slopegraph muestra:
- China: aumento brutal (de ~3 a ~6 toneladas per cápita).
- Trinidad y Tobago: aumento enorme (de ~18 a ~35).
- Dinamarca y Reino Unido: disminución.

Un slopegraph condensa mucha información: valores absolutos (los puntos), dirección del cambio (la pendiente), magnitud del cambio (la inclinación), y permite identificar casos atípicos de un vistazo.

Además, el slopegraph se extiende naturalmente a **tres o más momentos** en el tiempo. Con tres columnas (2000, 2005, 2010), podemos ver si un cambio fue constante o si hubo un quiebre en la tendencia.

![Slopegraph — ranking de ventas antes y después de una campaña, mostrando qué subió y qué bajó](files/11-04-slopegraph.png)

---

## Reducción de dimensionalidad: PCA

Cuando tenés **muchísimas** variables correlacionadas, podés aplicar **Análisis de Componentes Principales** (*PCA*). La idea: encontrar unas pocas direcciones (componentes) que capturen la mayor parte de la variación de los datos.

**Intuición.** Imaginá un dataset con altura, peso, longitud de brazos, circunferencia de cintura, etc. Todas estas variables están correlacionadas porque dependen del **tamaño general** de la persona. PCA encuentra esa dirección de "tamaño general" (Componente Principal 1) y luego direcciones ortogonales que capturan otras fuentes de variación (por ejemplo, Componente Principal 2 podría capturar la diferencia entre contextura y altura).

**Visualización de PCA.** Dos gráficos complementarios:

1. **Composición de los componentes:** un gráfico de flechas que muestra cuánto contribuye cada variable original a cada componente. Flechas largas = mucha contribución. Flechas que apuntan en la misma dirección = variables correlacionadas positivamente.

2. **Proyección de los datos:** un scatterplot de los datos en el espacio de los dos primeros componentes. Si los puntos forman grupos, es porque hay **clusters** naturales en los datos.

**Ejemplo.** Fragmentos de vidrio forense (7 minerales). En el espacio PC1-PC2:
- Los vidrios de faros de auto forman un grupo compacto a la izquierda.
- Los vidrios de ventana forman otro grupo compacto a la derecha.
- Vajilla y envases están en el medio, más dispersos.

Interpretando las flechas del primer gráfico, deducimos: los faros tienen más bario, aluminio y sodio (PC1 negativo). Las ventanas tienen más magnesio (PC1 positivo). Esto tiene sentido químico y forense.

---

## Puntos clave de esta sección

- **Scatterplot:** la herramienta fundamental para dos variables cuantitativas. Agregá color, forma o facets para más dimensiones.
- **Bubble chart:** atractivo pero impreciso. Preferí una matriz de scatterplots si necesitás precisión.
- **Correlograma:** para muchas variables. Usá color + tamaño de círculo para destacar correlaciones fuertes. Pero nunca confíes solo en el número *r*: siempre mirá los datos.
- **Datos apareados:** scatterplot con diagonal *x* = *y* para muchos puntos. Slopegraph para pocos puntos donde importa la identidad de cada uno.
- **PCA:** para reducir decenas de variables a 2 o 3 componentes que capturan la estructura esencial. Visualizá tanto la composición de los componentes como la proyección de los datos.

---

⬅ [Anterior: 11.3 Proporciones](03-proporciones.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.5 Series temporales](05-series-temporales.md)

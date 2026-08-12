# 11.1: Del dato a la estética visual

La visualización de datos es parte arte y parte ciencia. El desafío es lograr que el arte sea correcto sin que la ciencia falle, y viceversa. Una visualización tiene que, antes que nada, representar los datos con fidelidad. No debe distorsionar ni engañar. Si un número es el doble que otro, en el gráfico debe verse el doble. Al mismo tiempo, una visualización debe ser agradable a la vista. Colores estridentes, elementos desbalanceados o distracciones visuales le hacen más difícil al lector interpretar el gráfico correctamente.

En este módulo vas a aprender a elegir el gráfico correcto según el tipo de datos que tengas y la pregunta que quieras responder. Vamos a recorrer el catálogo completo: cantidades, distribuciones, proporciones, relaciones, series temporales, mapas e incertidumbre. Pero antes de entrar en cada tipo de gráfico, necesitamos entender el lenguaje común que comparten todos ellos: la estética visual.

> ▶ [Siguiente: 11.2 Cantidades y distribuciones](02-cantidades-y-distribuciones.md)

---

## Antes de la estética: tres clásicos que cambiaron la historia

Para entender por qué la visualización de datos importa tanto, conviene mirar atrás. Mucho antes de que existieran las hojas de cálculo o las librerías de gráficos, tres visualizaciones cambiaron decisiones de vida o muerte. Se las sigue citando hoy porque cada una resolvió, de una forma distinta, el mismo problema: convertir datos crudos en algo que una persona entienda de un vistazo y sobre lo que pueda actuar.

> **El mapa del cólera de John Snow (Londres, 1854).** Durante un brote de cólera en el barrio de Soho, el médico John Snow marcó en un mapa de calles la ubicación de cada muerte por cólera. Los casos se agrupaban con claridad alrededor de una bomba de agua pública en Broad Street. El 7 de septiembre de 1854, Snow convenció a las autoridades locales de quitarle la manija a esa bomba, y el brote remitió casi de inmediato. Después se confirmó que un pozo negro filtraba aguas residuales hacia el pozo de esa bomba. **Qué principio ilustra:** poner los datos en su contexto geográfico puede revelar una causa que ninguna tabla de números muestra por sí sola. Por eso se lo considera el caso fundacional de la epidemiología moderna y de la visualización geoespacial como herramienta de análisis, no solo de presentación.
> *Fuente: London Museum, "John Snow: Cholera & the Broad Street pump"; Wikipedia, "1854 Broad Street cholera outbreak".*

> **El diagrama de rosa de Florence Nightingale (Guerra de Crimea, 1858).** Nightingale trabajó como enfermera durante la Guerra de Crimea (1853-1856) y, al volver, analizó las causas de muerte de los soldados británicos. En 1858 publicó su "Diagrama de las causas de mortalidad en el ejército de Oriente": un gráfico polar (conocido como *coxcomb* o "rosa") con una cuña por mes, donde el área de cada cuña representa la cantidad de muertes por causa — enfermedades prevenibles en azul, heridas de combate en rojo, otras causas en negro. El diagrama mostró, de forma imposible de ignorar, que murieron muchísimos más soldados por enfermedades prevenibles (cólera, disentería, tifus) que por heridas de combate. El informe influyó en las reformas sanitarias del ejército británico. **Qué principio ilustra:** un buen gráfico no solo informa, también persuade. Nightingale diseñó el coxcomb pensando en un público (políticos y militares) que no iba a leer una tabla estadística, pero sí iba a entender de un vistazo un área que grita "esto se podía evitar".
> *Fuente: McGill University, Office for Science and Society, "How Florence Nightingale Used Data Visualization to Save Lives"; HistData (Michael Friendly), dataset "Nightingale".*

> **El mapa de Charles Minard de la campaña de Napoleón (1869, sobre hechos de 1812).** El ingeniero francés Charles Joseph Minard publicó en 1869 un mapa de flujo que todavía se considera una de las mejores visualizaciones jamás hechas. En una sola imagen combina seis variables: el tamaño del ejército de Napoleón (el ancho de la banda: ~422.000 soldados al cruzar hacia Rusia en junio de 1812, apenas ~10.000 al volver), su ubicación geográfica, la dirección de la marcha (banda dorada para el avance, negra para la retirada), las fechas y la temperatura durante el retiro en pleno invierno ruso. El historiador de la estadística Edward Tufte lo llamó "posiblemente el mejor gráfico estadístico jamás producido". **Qué principio ilustra:** se pueden mapear muchas variables a la vez sin saturar al lector, siempre que cada estética (posición, ancho, color) tenga un propósito claro y ninguna compita con las demás por la atención. Es el ancestro directo de la idea de "mapear varias variables a la vez" que vas a ver más abajo en esta misma sección.
> *Fuente: National Geographic, "The Underappreciated Man Behind the 'Best Graphic Ever Produced'"; Science Norway (Universidad de Oslo), "Charles-Joseph Minard's map of Napoleon's flawed Russian campaign".*

Estos tres casos comparten algo: ninguno necesitó estadística avanzada. Necesitaron elegir bien qué dato mapear a qué estética visual, y respetar los datos sin distorsionarlos. Es exactamente el lenguaje que vamos a formalizar en el resto de esta sección.

## La estética: el lenguaje común de todos los gráficos

Cada vez que hacemos un gráfico, tomamos valores de datos y los convertimos en elementos visuales. Aunque un gráfico de dispersión, uno de torta y un mapa de calor parezcan no tener nada en común, todos pueden describirse con un mismo lenguaje. La idea clave es esta: **toda visualización mapea valores de datos a atributos cuantificables del gráfico resultante.** A esos atributos los llamamos **estéticas** (*aesthetics*).

Las estéticas describen cada aspecto de un elemento gráfico. Los ejemplos más comunes son:

| Estética | Qué representa | ¿Acepta datos continuos? |
|---|---|---|
| **Posición** (x, y) | Dónde se ubica el elemento | Sí |
| **Forma** (shape) | Círculo, cuadrado, triángulo, estrella... | No (solo discretos) |
| **Tamaño** (size) | Qué tan grande es el elemento | Sí |
| **Color** | Tono, saturación, luminosidad | Sí |
| **Ancho de línea** | Grosor del trazo | Sí |
| **Tipo de línea** | Continua, punteada, discontinua... | No (solo discretos) |

Las estéticas que aceptan datos continuos (posición, tamaño, color, ancho de línea) pueden representar valores con infinitos intermedios: 50.5, 50.51, 50.50001... Las que solo aceptan datos discretos (forma, tipo de línea) trabajan con categorías finitas: no existe "un círculo y medio".

## Tipos de datos que podemos visualizar

No todos los datos son números. En una visualización podemos encontrarnos con varios tipos de variables:

| Tipo de variable | Ejemplos | Escala apropiada |
|---|---|---|
| **Numérica continua** | 1.3, 5.7, 83, 1.5×10⁻² | Continua |
| **Numérica discreta** | 1, 2, 3, 4 | Discreta |
| **Categórica no ordenada** | perro, gato, pez | Discreta |
| **Categórica ordenada** | bueno, regular, malo | Discreta |
| **Fecha u hora** | 5 Ene 2018, 8:03am | Continua o discreta |
| **Texto** | "El veloz zorro marrón..." | Ninguna o discreta |

A las variables numéricas las llamamos **cuantitativas** y a las categóricas **cualitativas**. Dentro de las cualitativas, si las categorías tienen un orden natural (malo < regular < bueno), hablamos de **factores ordenados**.

**Ejemplo concreto.** Imaginá una tabla con temperaturas diarias de cuatro ciudades de EE.UU.:

| Mes | Día | Ciudad | ID Estación | Temperatura (°F) |
|---|---|---|---|---|
| Ene | 1 | Chicago | USW00014819 | 25.6 |
| Ene | 1 | San Diego | USW00093107 | 55.2 |
| Ene | 1 | Houston | USW00012918 | 53.9 |
| Ene | 1 | Death Valley | USC00042319 | 51.0 |

Acá tenemos cinco variables: **Mes** es un factor ordenado, **Día** es numérico discreto, **Ciudad** es un factor no ordenado, **ID Estación** también es un factor no ordenado, y **Temperatura** es numérica continua.

## Escalas: el puente entre el dato y la estética

Para mapear datos a estéticas necesitamos especificar qué valor de dato corresponde a qué valor de estética. Por ejemplo, si el gráfico tiene un eje *x*, necesitamos definir qué valores caen en qué posiciones. Ese mapeo se hace mediante **escalas**.

Una escala define una correspondencia **uno a uno** entre datos y estéticas: cada valor de dato tiene exactamente un valor de estética, y viceversa. Si la escala no es uno a uno, la visualización se vuelve ambigua.

**Ejemplo.** Tomemos la tabla de temperaturas. Podemos mapear:
- Temperatura → eje *y*
- Día del año → eje *x*
- Ciudad → color de línea

El resultado es un gráfico de líneas estándar con cuatro curvas de colores distintos, una por ciudad.

Pero nada nos obliga a ese mapeo. Podríamos decidir mapear:
- Temperatura → **color**
- Mes → eje *x*
- Ciudad → eje *y*

En ese caso, en vez de líneas usaríamos cuadrados de colores, uno por cada mes y ciudad, coloreados según la temperatura promedio de ese mes. La elección del mapeo depende de **qué historia querés contar**.

## Sistemas de coordenadas

Para ubicar elementos en un gráfico 2D necesitamos dos escalas de posición. La combinación de esas escalas y su disposición geométrica define el **sistema de coordenadas**.

### Coordenadas cartesianas

Es el sistema más usado: dos ejes perpendiculares (*x* horizontal, *y* vertical) con espaciado uniforme. Los ejes pueden representar unidades distintas (temperatura vs. días, por ejemplo).

Cuando los dos ejes miden la misma unidad (por ejemplo, temperatura en Houston vs. temperatura en San Diego), **las cuadrículas deben formar cuadrados perfectos**. Si no respetamos esto, distorsionamos la relación visual entre las variables.

Un detalle importante: si cambiás las unidades de tus datos (de Fahrenheit a Celsius, por ejemplo), el gráfico **se ve exactamente igual** siempre que ajustes los ejes. El sistema cartesiano es invariante ante transformaciones lineales.

### Ejes no lineales: la escala logarítmica

En un eje lineal, un paso de una unidad corresponde a sumar (o restar) una cantidad fija. En un **eje logarítmico** (o escala log), un paso corresponde a **multiplicar** (o dividir) por una cantidad fija.

**¿Cuándo usar escala log?**
- Cuando trabajás con **ratios** o proporciones. El valor 1 es el punto medio natural en una escala log.
- Cuando tus datos abarcan **varios órdenes de magnitud** (por ejemplo, población de condados: algunos tienen 82 habitantes, otros 4 millones).
- Cuando el crecimiento es **exponencial** (una curva exponencial se ve como una recta en escala log).

**Ejemplo.** Si graficamos la población de los condados de Texas como ratio respecto a la mediana, en escala lineal los condados con población menor a la mediana se aplastan contra el cero. En escala log, vemos simetría: hay tantos condados con 100 veces más habitantes que la mediana como condados con 100 veces menos.

Hay una alternativa a la escala log cuando tenemos ceros en los datos (el logaritmo de 0 es menos infinito, no se puede graficar): la **escala de raíz cuadrada**. Comprime los valores grandes pero permite el cero. Sin embargo, tiene desventajas: el significado de un paso en la escala depende de dónde estés parado, y no hay una forma natural de ubicar las marcas del eje.

> **Regla práctica:** si tus datos se obtienen por multiplicación o división (ratios, crecimiento porcentual), usá escala log. Si hay ceros, considerá la escala de raíz cuadrada.

![Escala lineal vs. logarítmica — la misma distribución de datos se ve completamente distinta según la escala del eje](files/11-01-lineal-vs-log.png)

### Coordenadas polares

En vez de ejes *x* e *y* rectos, usamos un ángulo y una distancia radial desde el origen. Son útiles para datos **periódicos** o **cíclicos**, donde el final de la escala se conecta lógicamente con el principio.

**Ejemplo.** Las temperaturas diarias a lo largo del año tienen naturaleza cíclica: el 31 de diciembre está a un día del 1 de enero. En coordenadas polares, las curvas de temperatura de cuatro ciudades forman figuras cerradas que muestran de un vistazo qué meses tienen temperaturas similares entre ciudades. En coordenadas cartesianas, diciembre y enero quedan en extremos opuestos del gráfico y esa conexión se pierde.

![Coordenadas cartesianas vs. polares para datos cíclicos — en polares diciembre y enero son adyacentes](files/11-01-cartesianas-vs-polares.png)

## Escalas de color: los tres usos fundamentales

El color en visualización de datos tiene tres propósitos bien distintos, y cada uno requiere un tipo de escala diferente:

### 1. Color para distinguir grupos (escala cualitativa)

Cuando queremos diferenciar categorías **sin orden intrínseco** (países, marcas, regiones). Usamos una **escala cualitativa**: un conjunto finito de colores que se ven claramente distintos entre sí pero que son equivalentes (ninguno "pesa" más que otro).

**Ejemplo.** En un gráfico de crecimiento poblacional por estado de EE.UU., colorear cada barra según su región (Oeste, Sur, Medio Oeste, Noreste) revela patrones geográficos: los estados del Oeste y del Sur crecieron más.

### 2. Color para representar valores (escala secuencial)

Cuando el color representa una magnitud (ingresos, temperatura, velocidad). Usamos una **escala secuencial**: una progresión de colores que indica claramente qué valores son mayores y qué tan distantes están.

Las escalas secuenciales pueden ser de un solo tono (azul oscuro → azul claro) o de múltiples tonos (rojo oscuro → amarillo claro). Las multitonales suelen seguir gradientes que vemos en la naturaleza. La inversa (amarillo oscuro → azul claro) se ve antinatural y no funciona.

Un caso especial es la **escala divergente**: dos escalas secuenciales unidas en un punto medio claro. Se usa cuando hay un punto de referencia con sentido (cero, 50%, la media). Por ejemplo, para mostrar porcentaje de población blanca por condado, el 50% es el punto medio natural: valores arriba de 50% indican mayoría blanca, abajo indican minoría.

### 3. Color para destacar (escala de acento)

Cuando queremos dirigir la atención del lector hacia elementos específicos. Usamos una **escala de acento**: colores apagados para el contexto + uno o dos colores intensos para lo importante.

**Ejemplo.** En el mismo gráfico de crecimiento poblacional, ponemos todos los estados en gris claro excepto Texas y Louisiana en azul fuerte y naranja. El mensaje es inmediato: dos estados vecinos, uno de los que más creció y otro de los que menos.

> **Regla de oro del acento:** si los colores de fondo compiten con el acento, directamente eliminá el color de todo lo que no querés destacar. Gris es tu amigo.

## Mapear varias variables a la vez

Un gráfico puede usar más de dos o tres escalas simultáneamente. Por ejemplo, un gráfico de eficiencia de combustible de autos puede usar **cinco escalas** a la vez:

1. Eje *x* → cilindrada del motor
2. Eje *y* → eficiencia de combustible
3. Color → potencia
4. Tamaño del punto → peso del auto
5. Forma del punto → número de cilindros

Pero ojo: cuantas más escalas agregues, más carga cognitiva le imponés al lector. La pregunta no es *¿cuántas variables puedo meter?*, sino *¿cuántas necesita mi audiencia para entender el mensaje?*.

## Puntos clave de esta sección

- Toda visualización mapea **datos → estéticas** (posición, forma, tamaño, color...) mediante **escalas**.
- Las variables pueden ser **continuas, discretas, categóricas** (ordenadas o no), **fechas** o **texto**.
- El sistema de coordenadas más común es el **cartesiano** (x, y). Las **coordenadas polares** son útiles para datos cíclicos.
- Usá **escala logarítmica** para ratios, datos con muchos órdenes de magnitud o crecimiento exponencial.
- El color tiene tres usos: **distinguir** (cualitativa), **representar valores** (secuencial/divergente) y **destacar** (acento).
- Podés mapear muchas variables a la vez, pero cada escala adicional le cuesta al lector. Menos es más.

---

▶ [Siguiente: 11.2 Cantidades y distribuciones](02-cantidades-y-distribuciones.md)

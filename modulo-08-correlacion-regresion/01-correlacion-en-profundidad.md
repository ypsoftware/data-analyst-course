# 8.1: Correlación en profundidad

Imaginate que trabajás en una empresa de comercio electrónico. Tenés montones de datos: visitas al sitio, tiempo en página, edad del cliente, ingresos mensuales, cantidad de productos comprados... Y el gerente te pregunta: *"¿Qué cosas hacen que un cliente gaste más?"*. Para responder esa pregunta, necesitás una herramienta que mida **cuánto se relacionan dos variables entre sí**. Esa herramienta se llama **correlación**.

Antes de seguir: este módulo concentra **toda** la correlación y regresión del curso. En módulos anteriores analizamos variables de a una (univariado). Ahora analizamos **relaciones entre variables** (bivariado y multivariado).

> ▶ [Siguiente: 8.2 Regresión lineal simple](02-regresion-lineal-simple.md)

---

## Covarianza: la intuición detrás de la correlación

Para entender la correlación, empecemos por la idea que está debajo: la **covarianza**. La covarianza mide si dos variables tienden a moverse juntas.

**Intuición.** Pensá en la altura y el peso de las personas. En general, las personas más altas pesan más; las más bajas pesan menos. Altura y peso varían juntas en la misma dirección. Eso es **covarianza positiva**.

Ahora pensá en la cantidad de ejercicio y el peso. Las personas que hacen más ejercicio tienden a pesar menos. Ejercicio y peso varían en direcciones opuestas. Eso es **covarianza negativa**.

La fórmula de la covarianza entre dos variables X e Y es:

$$\text{Cov}(X, Y) = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{n - 1}$$

Veamos un ejemplo concreto con dos variables chicas:

```
X (horas de estudio):  [2, 3, 5, 7, 9]
Y (nota del examen):   [55, 60, 68, 75, 82]
```

1. Media de X = (2+3+5+7+9) / 5 = 5.2
2. Media de Y = (55+60+68+75+82) / 5 = 68
3. Para cada punto: (x − media_x) × (y − media_y):

| X | Y | X−media_x | Y−media_y | Producto |
|---|---|---|---|---|
| 2 | 55 | −3.2 | −13 | 41.6 |
| 3 | 60 | −2.2 | −8 | 17.6 |
| 5 | 68 | −0.2 | 0 | 0 |
| 7 | 75 | 1.8 | 7 | 12.6 |
| 9 | 82 | 3.8 | 14 | 53.2 |

4. Suma de productos = 41.6 + 17.6 + 0 + 12.6 + 53.2 = 125
5. Covarianza = 125 / (5−1) = 125 / 4 = **31.25**

La covarianza es positiva, lo cual dice que efectivamente horas de estudio y nota se mueven en la misma dirección. Pero... ¿31.25 es mucho o poco? **No lo sabemos**. La covarianza tiene un problema grave: **depende de las unidades de las variables**. Si midiéramos las horas de estudio en minutos en vez de horas, la covarianza sería 60 veces más grande. Inútil para comparar.

Por eso necesitamos la correlación.

---

## Coeficiente de correlación de Pearson (r)

El **coeficiente de correlación de Pearson** (r) resuelve el problema de las unidades estandarizando la covarianza. La fórmula divide la covarianza por el producto de las desviaciones estándar de ambas variables:

$$r = \frac{\text{Cov}(X, Y)}{s_x \cdot s_y} = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{(n-1) \, s_x \, s_y}$$

El resultado es un número **sin unidades** que siempre cae entre **−1 y +1**. Esto es lo que hace mágica a la correlación: podés comparar la relación entre altura (en centímetros) y peso (en kilos) directamente con la relación entre horas de estudio y nota de examen, aunque sean escalas completamente distintas.

Sigamos con el ejemplo de horas de estudio y notas:

- s_x (desviación estándar de X) = 2.86
- s_y (desviación estándar de Y) = 10.95
- Cov(X,Y) = 31.25

$$r = \frac{31.25}{2.86 \times 10.95} = \frac{31.25}{31.32} = 0.997$$

¡r ≈ 0.997! Una correlación casi perfecta. Esto nos dice que las horas de estudio y la nota del examen están fuertísimamente relacionadas.

### ¿Qué hace exactamente la fórmula?

La intuición no es difícil. La fórmula de Pearson hace tres cosas:

1. **Convierte todo a "distancias desde la media".** Para cada observación, calcula cuánto se desvía de su media en cada variable.
2. **Estandariza esas distancias.** Las divide por la desviación estándar, así que el resultado se expresa en "cantidad de desviaciones estándar desde la media". A esto se le llama **puntuación z** o **unidades estándar**. Una altura de 72 pulgadas con media 66" y desviación 5" se convierte en z = (72−66)/5 = 1.2.
3. **Multiplica las puntuaciones z de ambas variables y promedia.** Si una persona es alta para su grupo (z positiva en altura) y también pesada para su grupo (z positiva en peso), el producto es positivo y grande. Si es alta pero liviana, el producto es negativo. Promediando todos esos productos obtenés r.

**Ejemplo con altura y peso.** Supongamos que la altura media de un grupo es 66 pulgadas (desviación 5") y el peso medio es 177 libras (desviación 10 lb). Una persona de 72" y 168 lb tiene:

- z_altura = (72 − 66)/5 = **+1.2** (más alta que el promedio)
- z_peso = (168 − 177)/10 = **−0.9** (más liviana que el promedio)
- Producto = 1.2 × (−0.9) = −1.08

Es una persona inusual: alta pero liviana. Su contribución empuja la correlación hacia abajo (negativo). Si la mayoría de las personas altas también son pesadas, los productos positivos dominan y r termina siendo positivo y alto (~0.4 para altura y peso en adultos).

---

## Interpretando el valor de r

| Valor de r | Interpretación |
|---|---|
| r = +1.0 | Correlación positiva perfecta: cada aumento en X viene con un aumento proporcional exacto en Y |
| r = +0.7 a +0.9 | Correlación positiva fuerte |
| r = +0.4 a +0.7 | Correlación positiva moderada |
| r = +0.1 a +0.4 | Correlación positiva débil |
| r ≈ 0 | Sin correlación lineal (puede haber relación no lineal, ojo) |
| r = −0.1 a −0.4 | Correlación negativa débil |
| r = −0.4 a −0.7 | Correlación negativa moderada |
| r = −0.7 a −0.9 | Correlación negativa fuerte |
| r = −1.0 | Correlación negativa perfecta |

**Ejemplos del mundo real:**

- Altura y peso en hombres adultos: r ≈ 0.4 (moderada)
- SAT y promedio de primer año universitario: r ≈ 0.56 (moderada)
- Horas de estudio y nota de examen: r ≈ 0.5−0.7 (moderada a fuerte)
- Temperatura y venta de helados: r ≈ 0.7−0.8 (fuerte, positiva)
- Ejercicio intenso y peso corporal: r ≈ −0.3 a −0.5 (negativa moderada)
- Número de televisores en casa y puntuación SAT: **positiva** (sí, positiva — y no, comprar más televisores no mejora el SAT. Ya vamos a llegar a eso.)

---

## El supuesto de linealidad

**Pearson mide relación *lineal*.** Si la relación entre X e Y no es lineal, r puede ser engañosamente bajo aunque exista una relación perfecta. Este es uno de los errores más comunes al usar correlación.

**Ejemplo clásico: la curva de Laffer.** Imaginá la relación entre la tasa de impuestos (X) y la recaudación fiscal (Y):

- Con tasa 0%, la recaudación es $0.
- A medida que sube la tasa, la recaudación sube.
- Pero cuando la tasa se acerca al 100%, la gente evade o deja de trabajar, y la recaudación vuelve a caer.

La forma es una U invertida. Si calculás r de Pearson sobre estos datos, puede dar **cercano a cero** aunque la relación es perfectamente predecible: hay una relación, simplemente no es una línea recta. Este es el caso en el que necesitás otra herramienta.

Para esos casos existe la **correlación de Spearman**.

---

## Correlación de Spearman (ρ): para relaciones no lineales

La **correlación de Spearman** (rho, ρ) es la prima robusta de Pearson. En vez de trabajar con los valores originales, trabaja con los **rangos** (posiciones ordenadas) de los datos. Esto la hace:

- **Robusta a outliers:** un valor extremo no distorsiona el resultado porque solo importa su posición en el ranking, no su magnitud.
- **Capaz de detectar relaciones monótonas no lineales:** si Y siempre sube cuando X sube (aunque no de forma recta), Spearman lo captura.

**¿Qué es una relación monótona?** Es una relación donde Y siempre se mueve en la misma dirección que X (o siempre en dirección opuesta), sin importar si el ritmo de cambio es constante. La curva de Laffer **no** es monótona (sube y después baja), así que ni Spearman la captura bien.

**Ejemplo concreto.** Supongamos que medimos los ingresos de 5 personas y su felicidad autodeclarada (escala 1−10):

| Persona | Ingreso ($) | Felicidad |
|---|---|---|
| A | 15000 | 3 |
| B | 28000 | 4 |
| C | 42000 | 5 |
| D | 60000 | 7 |
| E | 250000 | 8 |

Pearson podría dar ≈ 0.73 — afectado por el outlier E (ingreso altísimo). Spearman convierte todo a rangos:

| Persona | Rango Ingreso | Rango Felicidad |
|---|---|---|
| A | 1 | 1 |
| B | 2 | 2 |
| C | 3 | 3 |
| D | 4 | 4 |
| E | 5 | 5 |

¡Rangos perfectamente alineados! Spearman da ρ = 1.0. La relación es monótona perfecta: a mayor ingreso, mayor felicidad, aunque el "precio" de la felicidad adicional se encarezca en los ingresos altos.

---

## Visualizando correlaciones

### Scatterplot (diagrama de dispersión)

El scatterplot es la forma más directa de ver la relación entre dos variables. Cada punto es una observación; el eje X es una variable y el eje Y la otra.

**Qué mirar en un scatterplot:**

- **Dirección:** ¿los puntos van de abajo-izquierda a arriba-derecha (positiva) o de arriba-izquierda a abajo-derecha (negativa)?
- **Forma:** ¿es una nube alargada (lineal) o una curva?
- **Dispersión:** ¿los puntos están muy apretados alrededor de la tendencia (correlación fuerte) o muy dispersos (correlación débil)?
- **Outliers:** ¿hay puntos solitarios lejos de la nube principal?

### Matriz de correlación y heatmap

Cuando tenés **muchas** variables, no podés hacer un scatterplot para cada par. Ahí entra la **matriz de correlación**: una tabla cuadrada donde filas y columnas son las variables, y cada celda contiene la correlación entre ese par.

**Ejemplo con rendimientos diarios de acciones de telecomunicaciones** (datos reales del S&P 500, julio 2012 a junio 2015):

| | T (AT&T) | CTL | FTR | VZ (Verizon) | LVLT |
|---|---|---|---|---|---|
| **T** | 1.000 | 0.475 | 0.328 | 0.678 | 0.279 |
| **CTL** | 0.475 | 1.000 | 0.420 | 0.417 | 0.287 |
| **FTR** | 0.328 | 0.420 | 1.000 | 0.287 | 0.260 |
| **VZ** | 0.678 | 0.417 | 0.287 | 1.000 | 0.242 |
| **LVLT** | 0.279 | 0.287 | 0.260 | 0.242 | 1.000 |

**Observaciones:**
- La diagonal siempre es 1 (toda variable se correlaciona perfectamente consigo misma).
- La matriz es simétrica (la correlación entre T y VZ es igual a la correlación entre VZ y T).
- AT&T y Verizon (los dos gigantes) tienen la correlación más alta (0.678): se mueven juntas.
- Level 3 (infraestructura) tiene las correlaciones más bajas con todas: su negocio es distinto.

Un **heatmap** convierte esta tabla numérica en colores: rojo para correlaciones positivas fuertes, azul para negativas fuertes, blanco para correlaciones cercanas a cero. Es la forma más rápida de detectar grupos de variables que se mueven juntas.

---

## Correlación espuria

**Correlación espuria:** dos variables muestran una correlación estadísticamente significativa pero la relación es pura coincidencia o está causada por una tercera variable oculta.

### Tipo 1: Coincidencia pura

Hay sitios web enteros dedicados a coleccionar correlaciones espurias ridículas. Ejemplos reales:

- El consumo de queso per cápita en EE.UU. correlaciona fuertemente (r ≈ 0.95) con la cantidad de personas que mueren enredadas en sus sábanas.
- El gasto en ciencia y tecnología en EE.UU. correlaciona con los suicidios por ahorcamiento y estrangulamiento.

Estas correlaciones son reales en los datos, pero absurdas causalmente. Son producto de buscar entre miles de variables hasta encontrar dos que casualmente coinciden.

### Tipo 2: Tercera variable oculta (confounding)

Este es el caso más común y peligroso. X e Y correlacionan porque ambas son causadas por Z.

**Ejemplo: TVs en casa y puntuación SAT.** Hogares con más televisores tienen hijos con mejores puntuaciones SAT. ¿Comprar televisores te hace más inteligente? Por supuesto que no. La variable oculta es el **nivel educativo y económico de los padres**: padres con más educación ganan más dinero, compran más televisores *y* tienen hijos que rinden mejor en exámenes estandarizados. La correlación SAT-TV es real pero no causal.

**Otro ejemplo clásico: venta de helados y ahogamientos.** En verano hay correlación positiva fuerte entre la venta de helados y los ahogamientos en piscinas. ¿El helado causa ahogamientos? No. La variable oculta es la **temperatura**: el calor hace que la gente compre más helado *y* también que nade más, lo cual produce más ahogamientos.

### Cómo detectar una correlación espuria

1. **Preguntate si hay un mecanismo causal plausible.** ¿Por qué X causaría Y?
2. **Buscá terceras variables** que puedan afectar a ambas.
3. **Probá si la correlación se mantiene controlando por esas terceras** (esto es justamente lo que hace la regresión múltiple, que veremos en la sección 8.3).
4. **Replicá en otro contexto.** Si la correlación entre queso y muertes por sábanas solo aparece en datos de 2000−2009, desconfiá.

---

## Falacia ecológica

La **falacia ecológica** ocurre cuando asumís que una correlación observada a nivel de **grupo** (país, ciudad, empresa) se aplica automáticamente a nivel de **individuo**.

**Ejemplo clásico.** A nivel de países, hay una correlación positiva entre el ingreso promedio y la tasa de cáncer de mama. Países más ricos → más cáncer de mama. Pero esto **no** significa que dentro de un país, las mujeres más ricas tengan más cáncer. De hecho, dentro de EE.UU. la relación puede ser al revés según el subgrupo.

**Ejemplo de negocio.** Medís la satisfacción del cliente por sucursal bancaria y ves que las sucursales con clientes de mayor edad promedio tienen mayor satisfacción. Concluir que "los clientes mayores están más satisfechos" puede ser una falacia ecológica: puede que en cada sucursal, los clientes *jóvenes* sean los más satisfechos, pero las sucursales con más viejos tienen mejor atención en general.

---

## Correlación no implica causalidad

Esta frase es el mantra del analista. La repetimos una y otra vez porque es la trampa más frecuente. Que dos variables estén correlacionadas no significa que una cause la otra. Hay al menos cuatro explicaciones posibles para cualquier correlación observada:

1. **X causa Y** (ej: estudiar más → mejor nota)
2. **Y causa X** — causalidad inversa (ej: sacar buenas notas motiva a estudiar más)
3. **Z causa X y Z causa Y** — variable de confusión (ej: la inteligencia causa tanto más horas de estudio como mejores notas)
4. **Coincidencia** (ej: queso y muertes por sábanas)

**Netflix y la correlación.** Netflix no "te conoce". Lo que hace es buscar clientes cuyas calificaciones de películas tengan **alta correlación** con las tuyas. Si a vos te gustaron las mismas películas que a María, y María le puso 5 estrellas a un documental que vos no viste, Netflix te lo recomienda. Es estadística pura, no psicología.

En 2006 Netflix lanzó un concurso público con un premio de un millón de dólares para quien mejorara su algoritmo de recomendación en al menos un 10%. Más de 480,000 usuarios, 18,000 películas y 100 millones de calificaciones. Ganó un equipo de 7 estadísticos de EE.UU., Austria, Canadá e Israel en 2009. El paper explicando el sistema tiene 92 páginas. La esencia: correlación a escala masiva.

---

## Resumen visual: qué gráfico usar

| Querés ver... | Gráfico | Herramienta |
|---|---|---|
| Relación entre 2 variables numéricas | Scatterplot | matplotlib, seaborn, Excel |
| Correlaciones entre muchas variables | Heatmap de matriz de correlación | seaborn.heatmap |
| Relación con variable categórica | Boxplot por categoría | seaborn.boxplot |
| Correlación en el tiempo | Scatterplot con línea de tiempo | matplotlib |

---

En la próxima sección vamos a dar el salto de "estas dos cosas están relacionadas" a "puedo predecir una a partir de la otra con una ecuación". Eso es la **regresión lineal**.

---
▶ [Siguiente: 8.2 Regresión lineal simple](02-regresion-lineal-simple.md)


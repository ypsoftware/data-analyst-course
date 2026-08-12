# 2.4: Explorar la distribución de los datos

Calcular medidas de centro y dispersión es necesario, pero no suficiente. Dos datasets pueden tener la **misma media y la misma desviación estándar** y verse completamente distintos. Para ver la forma real de tus datos, necesitás gráficos. Y para hacer buenos gráficos, necesitás entender las herramientas que tenés a disposición.

> ⬅ [Anterior: 2.3 Medidas de dispersión](03-medidas-de-dispersion.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.5 Práctica — resúmenes estadísticos en Python](05-practica-resumenes-estadisticos-python.md)

---

## Tablas de frecuencia

El primer paso para entender una variable numérica es **contar cuántas veces aparece cada valor**, o cuántas observaciones caen en cada rango. Eso es una tabla de frecuencia: la versión numérica de un histograma.

> **Ejemplo concreto:** edades de 20 clientes que entraron a una tienda un sábado a la mañana:
>
> ```
> 22, 25, 25, 28, 30, 30, 30, 32, 33, 34,
> 35, 35, 35, 36, 38, 40, 40, 42, 45, 48
> ```

### Frecuencia absoluta

Es simplemente contar cuántas veces aparece cada valor distinto. Es la tabla más cruda y directa:

| Edad | Frecuencia absoluta |
|---|---|
| 22 | 1 |
| 25 | 2 |
| 28 | 1 |
| 30 | 3 |
| 32 | 1 |
| 33 | 1 |
| 34 | 1 |
| 35 | 3 |
| 36 | 1 |
| 38 | 1 |
| 40 | 2 |
| 42 | 1 |
| 45 | 1 |
| 48 | 1 |

Con 20 observaciones y 14 valores distintos, la tabla ya es larga para leer de un vistazo. Por eso, cuando tenés muchos datos, conviene **agrupar en intervalos** (volvemos a esto en la sección de histogramas).

### Frecuencia relativa

La frecuencia relativa convierte los conteos en **proporciones o porcentajes** del total. Es mucho más fácil de comparar entre grupos de distinto tamaño:

```
frecuencia relativa = frecuencia absoluta / n
```

Donde `n` es el total de observaciones (en este caso, 20).

### Frecuencia acumulada

La frecuencia acumulada responde a la pregunta: **¿cuántas observaciones (o qué porcentaje) son ≤ este valor?** Se construye sumando las frecuencias fila por fila, de menor a mayor.

Juntemos todo en una tabla con los valores agrupados para que sea más legible:

| Edad | Freq absoluta | Freq relativa | Freq relativa acumulada |
|---|---|---|---|
| 22 | 1 | 5 % | 5 % |
| 25 | 2 | 10 % | 15 % |
| 28 | 1 | 5 % | 20 % |
| 30 | 3 | 15 % | 35 % |
| 32 | 1 | 5 % | 40 % |
| 33 | 1 | 5 % | 45 % |
| 34 | 1 | 5 % | 50 % |
| 35 | 3 | 15 % | 65 % |
| 36 | 1 | 5 % | 70 % |
| 38 | 1 | 5 % | 75 % |
| 40 | 2 | 10 % | 85 % |
| 42 | 1 | 5 % | 90 % |
| 45 | 1 | 5 % | 95 % |
| 48 | 1 | 5 % | 100 % |

> **¿Cómo se lee?** La frecuencia acumulada te dice: "el 50 % de los clientes tiene 34 años o menos", "el 75 % tiene 38 años o menos", "el 90 % tiene 42 años o menos". Es una herramienta excelente para responder preguntas del tipo "¿qué porcentaje de mis clientes está por debajo de cierta edad?"

---

## Diagrama de tallo y hojas (stem-and-leaf plot)

El diagrama de tallo y hojas es un primo hermano del histograma, pero con una ventaja fundamental: **conserva los valores originales**. Fue inventado por John Tukey —el mismo del boxplot— y es ideal para datasets chicos (hasta unos 100 datos), donde querés ver la forma de la distribución **sin perder los números**.

### Cómo se construye

1. **Separás cada número en dos partes:** el "tallo" (stem) son todos los dígitos menos el último; la "hoja" (leaf) es el último dígito.
2. **Agrupás por tallo:** cada tallo es una fila. Las hojas se escriben a la derecha, ordenadas.
3. **Leés el gráfico:** cada hoja representa una observación individual. El largo de cada fila de hojas te muestra la frecuencia, como un histograma girado 90 grados.

> **Ejemplo con las mismas 20 edades:**
>
> Con edades de dos dígitos, el tallo son las decenas y la hoja las unidades:
>
> ```
> Tallo | Hojas
> ------+-------------------
>    2  | 2 5 5 8
>    3  | 0 0 0 2 3 4 5 5 5 6 8
>    4  | 0 0 2 5 8
> ```
>
> - **Tallo 2, hojas 2 5 5 8:** edades 22, 25, 25, 28. Cuatro clientes entre 20 y 29 años.
> - **Tallo 3, hojas 0 0 0 2 3 4 5 5 5 6 8:** edades 30, 30, 30, 32, 33, 34, 35, 35, 35, 36, 38. Once clientes en los 30 — acá está el pico.
> - **Tallo 4, hojas 0 0 2 5 8:** edades 40, 40, 42, 45, 48. Cinco clientes entre 40 y 49.

### Qué información te da

| Lo que ves | Lo que significa |
|---|---|
| **Dónde están las hojas más largas** | La moda — el grupo de edad más frecuente (30-39 años) |
| **Forma general** | Leída de costado, las hojas dibujan la silueta de la distribución — como un histograma acostado |
| **Valores individuales** | Podés reconstruir cada observación: 22, 25, 25, 28... Esto no lo podés hacer con un histograma |
| **Valores atípicos** | Un tallo aislado con pocas hojas — o un tallo entero separado del resto — te alerta sobre outliers |

### Cuándo usarlo y cuándo no

| Situación | ¿Sirve? | Por qué |
|---|---|---|
| Dataset chico (n < 100) | Muy útil | Conserva los datos y muestra la forma |
| Dataset mediano (100-500) | Útil con cuidado | Necesitás elegir bien la unidad del tallo (podés usar decenas, centenas...) |
| Dataset grande (n > 500) | No recomendado | Las filas de hojas se vuelven ilegibles. Mejor histograma |
| Querés comunicar a gerencia | Generalmente no | Es una herramienta de **exploración** para el analista, no de comunicación. Preferí histograma o boxplot |

> **En la práctica:** el diagrama de tallo y hojas es tu amigo cuando estás en la etapa exploratoria, con un bloc de notas o una terminal de Python (`stemgraphic` o manual en pandas). Te deja ver los números reales mientras inspeccionás la forma. Es como un histograma con transparencia.

---

## Histogramas

El histograma es **el gráfico más importante para explorar una variable numérica**. Divide los datos en intervalos (llamados **bins** o clases) y muestra con barras verticales cuántas observaciones caen en cada uno. A diferencia del diagrama de tallo y hojas, no conserva los valores individuales, pero escala a cualquier cantidad de datos y comunica la forma de manera inmediata.

### La elección del ancho de bin: el parámetro que cambia todo

El ancho de bin **no es un detalle cosmético**. Cambiarlo puede hacer que una distribución parezca simétrica, asimétrica, bimodal... o que no se entienda nada. La misma verdad, tres historias distintas.

> **Ejemplo con las mismas edades, tres anchos de bin diferentes:**
>
> **Demasiado pocos bins (ancho 15):**
> ```
>  |████████████████████████
>  |████████████████████████
>  |████████████████████████████████████
> 20              35              50
> ```
> Solo dos barras: una para 20-34 y otra para 35-50. Perdiste completamente la concentración en los 30-35 años. Parece que los clientes se reparten parejo entre "jóvenes" y "mayores", lo cual es falso.
>
> **Bins razonables (ancho 5):**
> ```
>  |    ██
>  |    ██  ██
>  |    ██  ██  ██
>  | ██ ██  ██  ██  ██
>  | ██ ██  ██  ██  ██
> 20  25  30  35  40  45  50
> ```
> Se ve un pico claro alrededor de los 30-35 años y una cola suave que se extiende hacia la derecha hasta los 48. La forma de la distribución es evidente.
>
> **Demasiados bins (ancho 2):**
> ```
>  |  █
>  |  █  █     █
>  |  █  █     █  █
>  |█ ██ █ █  ██ █ █
> 20              50
> ```
> Ruido puro. Cada barra tiene 0, 1 o 2 observaciones. Los huecos entre barras te hacen ver "valles" que son puro azar de una muestra chica. No se entiende nada.

**Moraleja:** el ancho de bin correcto es el que **revela la forma verdadera** sin esconderla en muy pocas barras ni ahogarla en ruido.

### Reglas prácticas para elegir el número de bins

Ninguna regla es perfecta. Estas tres son puntos de partida útiles, pero la decisión final siempre es visual:

| Regla | Fórmula | Cuándo usarla |
|---|---|---|
| **Sturges** | `k = ⌈log₂(n) + 1⌉` | Buena para datos aproximadamente normales y muestras chicas |
| **Freedman-Diaconis** | `ancho = 2 × IQR / ∛n` | Robusta a outliers, recomendada para distribuciones asimétricas |
| **Scott** | `ancho = 3,5 × σ / ∛n` | Asume normalidad; sensible a outliers |

Donde `n` es el número de observaciones, `IQR` es el rango intercuartílico, y `σ` es la desviación estándar.

> **Ejemplo con nuestras 20 edades:**
>
> - **Sturges:** k = ⌈log₂(20) + 1⌉ = ⌈4,32 + 1⌉ = 6 bins
> - **Freedman-Diaconis:** IQR ≈ 40 − 30 = 10, ancho = 2 × 10 / ∛20 ≈ 20 / 2,71 ≈ 7, con rango 48−22=26 → 26/7 ≈ 4 bins
> - **Scott:** σ ≈ 7, ancho ≈ 3,5 × 7 / 2,71 ≈ 9, → 26/9 ≈ 3 bins
>
> Ninguna regla da exactamente lo mismo. ¿Cuál usar? Las tres como orientación inicial, y después **probar visualmente**. La regla de oro es: generá histogramas con 5, 10, 15 y 20 bins, miralos uno al lado del otro, y elegí el que mejor comunique la forma.

En Python: `plt.hist(datos, bins=10)`; en Excel, configurás el ancho de intervalo en "Formato de serie de datos > Opciones de serie > Ancho de intervalo".

---

## Diagrama de caja (boxplot)

El boxplot resume la distribución en **cinco números** —mínimo, Q1, mediana, Q3, máximo— y destaca visualmente los valores atípicos. Fue inventado por John Tukey en los años 70 y es, junto con el histograma, una de las herramientas más poderosas de la estadística descriptiva.

### Anatomía del boxplot

```
        outlier ○
                    ─── máximo (sin contar outliers)
                ┌───┐
                │   │ ← Q3 (percentil 75)
        ┌───────┤   ├────────┐
        │   ┌───┤───┤───┐   │
        │   │   │   │   │   │  ← IQR = Q3 − Q1 (el 50 % central de los datos)
        │   └───┤───┤───┘   │
        └───────┤   ├────────┘
                │   │ ← Q2 (mediana)
                └───┘
                    │
                    └── Q1 (percentil 25)
                    ─── mínimo (sin contar outliers)
```

| Elemento | Qué representa | Cómo se calcula |
|---|---|---|
| **Caja** | El rango intercuartílico (IQR): de Q1 a Q3 | Contiene el 50 % central de los datos |
| **Línea dentro de la caja** | La mediana (Q2, percentil 50) | El valor que divide los datos en dos mitades iguales |
| **Bigotes (whiskers)** | El alcance de los datos "normales" | Se extienden hasta el valor más lejano que esté dentro de 1,5 × IQR desde Q1 (hacia abajo) o desde Q3 (hacia arriba) |
| **Puntos fuera de los bigotes** | Outliers potenciales | Valores que caen a más de 1,5 × IQR de los cuartiles |

> **El 1,5 no es arbitrario:** bajo una distribución normal, aproximadamente el 99,3 % de los datos cae dentro de 1,5 × IQR desde los cuartiles. Si un valor está fuera de ese rango, es estadísticamente inusual — aunque no necesariamente un error.

### Cómo leer la asimetría desde la posición de la mediana

El boxplot te muestra la simetría o asimetría de un solo vistazo, sin necesidad de calcular ningún número:

| Posición de la mediana dentro de la caja | Interpretación | Forma de la distribución |
|---|---|---|
| **Centrada** (equidistante de Q1 y Q3) | Distribución simétrica | Campana equilibrada |
| **Más cerca de Q1** que de Q3 | Cola larga a la derecha (asimetría positiva) | La mayoría de los datos se concentra en valores bajos; unos pocos tiran hacia arriba |
| **Más cerca de Q3** que de Q1 | Cola larga a la izquierda (asimetría negativa) | La mayoría de los datos se concentra en valores altos; unos pocos tiran hacia abajo |

> **Ejemplo con nuestras edades:** Q1 = 30, mediana = 34, Q3 = 40. La mediana está un poco más cerca de Q1 (distancia 4) que de Q3 (distancia 6). Esto sugiere una ligera asimetría positiva — la cola se estira un poco hacia la derecha (clientes mayores), lo cual es razonable: en una tienda un sábado a la mañana, la mayoría son adultos jóvenes, con algunos clientes mayores que estiran la distribución.

### Boxplot vs. histograma: no son rivales, son complementarios

| | Boxplot | Histograma |
|---|---|---|
| **Qué muestra** | Resumen de 5 números + outliers | La forma completa de la distribución |
| **Escala a muchos grupos** | Excelente — podés poner 10 boxplots lado a lado y comparar de un vistazo | Malo — muchos histogramas apilados son ilegibles |
| **Detecta multimodalidad** | No — una distribución bimodal puede verse como una caja ancha sin alertarte | Sí — los dos picos son visibles |
| **Detecta outliers** | Sí, explícitamente | Solo si son muy extremos y el bin lo permite |
| **Depende de parámetros** | No — el boxplot no tiene parámetros libres | Sí — el ancho de bin cambia todo |

> **Regla práctica:** usá el histograma para entender **una** variable en profundidad. Usá el boxplot para **comparar** la misma variable entre muchos grupos (ventas por región, salarios por departamento, tiempos de carga por tipo de dispositivo). Lo ideal es usar los dos: histograma para la exploración detallada, boxplots para las comparaciones.

---

## Gráficos de densidad (KDE)

Un gráfico de densidad es una **curva suave** que estima la distribución subyacente de los datos. Pensalo como un histograma al que le sacaste las barras discretas y le pasaste una mano de pintura para alisarlo. La técnica que produce esta curva se llama **estimación de densidad por kernel** (KDE, por Kernel Density Estimation).

### ¿Cómo funciona un KDE?

Imaginá que en cada punto de tus datos ponés una pequeña campana de Gauss (el "kernel") y luego sumás todas esas campanas. El resultado es una curva suave que sigue la forma de los datos:

```
Histograma (barras discretas):        Densidad (curva suave):
    ██                                     ___
    ██ ██                               _-'   '-_
  ██ ██ ██ ██                        _-'         '-_
  ██ ██ ██ ██  ██                  _/               \_
 20     35     50                 20       35        50
```

> **Analogía:** es como si cada dato fuera una piedrita que cae en un estanque y genera una onda circular. Donde caen muchas piedritas juntas, las ondas se suman y el agua sube más. La superficie del agua —la envolvente de todas las ondas— es tu curva de densidad.

### El parámetro clave: el ancho de banda (bandwidth)

Así como el histograma depende del ancho de bin, el KDE depende del **ancho de banda** (bandwidth), que controla qué tan suave es la curva:

| Ancho de banda | Efecto | Parecido a... |
|---|---|---|
| **Muy chico** | La curva sigue cada dato individual, creando muchos picos y valles falsos | Histograma con demasiados bins — puro ruido |
| **Razonable** | Revela la forma general sin perderse en el ruido | Histograma con bins bien elegidos |
| **Muy grande** | La curva es demasiado suave y esconde detalles importantes (bimodalidad, asimetría) | Histograma con muy pocos bins |

> **Ejemplo con nuestras edades:**
>
> - **Bandwidth chico (2 años):** la curva sube y baja siguiendo cada edad individual: picos en 30, 35, 40... parecen modas separadas pero son artefactos de tener pocos datos.
> - **Bandwidth razonable (5 años):** una curva suave con un pico claro ~32-35 y cola derecha. La forma coincide con lo que vimos en el histograma.
> - **Bandwidth grande (12 años):** una sola joroba ancha centrada en ~35, la cola derecha casi desaparece. Parece simétrica, lo cual no es cierto.

**Ventajas del KDE sobre el histograma:**
- No sufre el problema de "dónde empieza el primer bin" — la curva es continua.
- Es más fácil superponer varias densidades en un mismo gráfico para comparar grupos.
- Visualmente más elegante para报告es y presentaciones.

**Desventajas:**
- El ancho de banda es otro parámetro a elegir (aunque las bibliotecas modernas como seaborn lo seleccionan automáticamente con reglas como la de Scott o Silverman).
- Puede mostrar densidad donde no hay datos (los bordes de la curva se extienden más allá del mínimo y el máximo real).
- En Excel no hay gráfico de densidad nativo; la alternativa es un histograma con bins finos.

En Python: `sns.kdeplot(datos)` (seaborn) o `df.plot.kde()` (pandas). Ambas eligen el bandwidth automáticamente.

---

## Funciones de distribución empírica acumulada (ECDF)

La ECDF (*Empirical Cumulative Distribution Function*) es una alternativa al histograma y al KDE que tiene una ventaja decisiva: **no depende de ningún parámetro**. No hay ancho de bin que elegir, no hay ancho de banda que ajustar. Mostrás los datos tal cual son.

### Qué es y cómo se lee

La ECDF responde, para cada valor posible `x`, a la pregunta: **¿qué proporción de los datos es ≤ x?** Es exactamente la frecuencia relativa acumulada que calculamos en la primera sección, pero graficada como una función escalonada.

```
  1.0 ┤                                    ┌─────
      ┤                                ┌───┘
  0.8 ┤                            ┌───┘
      ┤                        ┌───┘
  0.6 ┤                    ┌───┘
      ┤                ┌───┘
  0.4 ┤            ┌───┘
      ┤        ┌───┘
  0.2 ┤    ┌───┘
      ┤┌───┘
    0 ┼────┬────┬────┬────┬────┬────
     20    25    30    35    40    45
```

Cada escalón horizontal representa una observación (o grupo de observaciones con el mismo valor). La altura del escalón en un punto `x` te dice el percentil de ese valor.

### Cómo leer la forma desde la ECDF

| Lo que ves en la ECDF | Lo que significa |
|---|---|
| La curva sube rápido en cierto rango | Hay muchos datos concentrados ahí (alta densidad) |
| La curva sube lento (escalones chatos) | Pocos datos en ese rango (baja densidad) |
| La curva se estira horizontalmente hacia la derecha sin subir | Cola larga a la derecha — valores extremos altos |
| La mediana | El valor de `x` donde la curva cruza 0,5 (50 %) |

> **Ejemplo con nuestras edades:** la ECDF sube rápido entre 30 y 36 años (donde está el pico de densidad), y después crece más despacio de 40 a 48 (la cola derecha). Si trazás ECDFs de dos grupos distintos —por ejemplo, clientes de la mañana vs. clientes de la tarde— en el mismo gráfico, las diferencias saltan a la vista inmediatamente.

### ECDF vs. histograma vs. KDE

| | ECDF | Histograma | KDE |
|---|---|---|---|
| **Parámetros libres** | Ninguno | Ancho de bin | Ancho de banda |
| **Muestra outliers** | Como escalones largos horizontales | Solo si caen en un bin visible | Los suaviza |
| **Compara grupos** | Excelente — las curvas no se solapan | Difícil — las barras se tapan | Bueno — curvas transparentes |
| **Intuitivo para gerencia** | Menos — hay que explicarlo | Muy intuitivo | Intuitivo |
| **Lectura de percentiles** | Directa e inmediata | Hay que estimar a ojo | Hay que integrar mentalmente |

La ECDF no reemplaza al histograma; lo complementa. Es particularmente útil cuando querés comparar distribuciones de manera objetiva, sin la subjetividad de la elección de bins. En la práctica, si tu audiencia es técnica (otros analistas, científicos de datos), la ECDF es una herramienta de comunicación excelente. Si tu audiencia es gerencia general, quedate con el histograma.

En Python: `sns.ecdfplot(datos)` (seaborn) o `plt.step(np.sort(datos), np.arange(1, n+1)/n)` (matplotlib manual).

---

## Formas de distribución: aprendé a reconocerlas

Saber leer una distribución es como aprender a leer una radiografía: al principio ves manchas, con práctica ves patrones que te cuentan una historia. Estas son las cinco formas fundamentales que vas a encontrar una y otra vez.

### Simétrica

Los datos se distribuyen parejo a ambos lados del centro. La media y la mediana casi coinciden.

```
        ██
      ██████
    ██████████
  ██████████████
  ────────────────
```

**Ejemplos reales:** alturas de personas adultas del mismo sexo, errores de medición de un instrumento calibrado, temperaturas diarias en una ciudad sin estaciones extremas.

**Qué hacer:** si es simétrica, la media es un buen resumen. La desviación estándar describe bien la dispersión. Podés usar pruebas estadísticas que asumen normalidad (prueba t, ANOVA) — pero siempre verificá visualmente que la simetría se sostiene.

### Asimétrica positiva (cola a la derecha, right-skewed)

La mayoría de los datos se concentra a la izquierda, con una **cola larga hacia la derecha**. La media es mayor que la mediana porque los valores extremos altos la estiran.

```
  ██████
  ██████████
  ████████████████
  ██████████████████████
  ────────────────────────────
```

**Ejemplos reales:** ingresos personales, precios de viviendas, tiempo de espera en un call center, duración de visitas a un sitio web, monto de transacciones con tarjeta de crédito.

**Qué hacer:**
- **No uses la media sola:** reportá media y mediana juntas. Si la diferencia es grande, la mediana es el mejor resumen del "valor típico".
- **Considerá transformar los datos:** una transformación logarítmica (`log(x)`) suele "desinflar" la cola derecha y hacer la distribución más simétrica. Esto es útil si vas a aplicar modelos que asumen normalidad.
- **Los outliers de la derecha probablemente no son errores:** en ingresos o precios, los valores altos son reales — son los clientes premium, las propiedades de lujo. No los descartes sin pensar.

### Asimétrica negativa (cola a la izquierda, left-skewed)

La mayoría de los datos se concentra a la derecha, con una **cola larga hacia la izquierda**. La media es **menor** que la mediana porque los valores extremos bajos la estiran hacia abajo.

```
                        ██████
                      ██████████
                ████████████████
  ██████████████████████████████
  ──────────────────────────────
```

**Ejemplos reales:** edad de fallecimiento en países desarrollados (la mayoría muere después de los 70, pero hay muertes prematuras que estiran la cola izquierda), notas de un examen fácil (la mayoría saca 80-100, algunos sacan mucho menos), tiempo de entrega de un servicio eficiente (la mayoría entrega rápido, pero algunos pedidos se demoran mucho menos — son los que se procesaron sin cola).

**Qué hacer:**
- Igual que con la asimetría positiva, pero en espejo: reportá mediana además de media.
- Preguntate **por qué existen esos valores bajos:** ¿son errores de medición? ¿son un segmento distinto de clientes? ¿son fallas del proceso?
- Una transformación `x²` o exponencial puede ayudar a simetrizar, pero es menos común que el log para colas derechas.

### Bimodal (y multimodal)

Dos (o más) picos bien diferenciados. Casi siempre indica que tus datos contienen **dos subpoblaciones mezcladas**.

```
      ████        ████
    ████████    ████████
  ████████████████████████
  ──────────────────────────
```

**Ejemplos reales:**
- Alturas de una población con hombres y mujeres juntos → un pico en ~1,65 m (mujeres) y otro en ~1,78 m (hombres).
- Horarios de atención al cliente → picos a las 10:00 (llamadas de particulares) y a las 15:00 (llamadas de empresas en su pausa).
- Tiempos de carga de un sitio web → pico rápido (usuarios con fibra óptica) y pico lento (usuarios con conexión móvil 3G).
- Consumo eléctrico diario → pico matutino y pico vespertino.

**Qué hacer — esto es crítico:**
- **Jamás calcules una sola media.** La media de dos grupos mezclados no describe a ninguno de los dos. En el ejemplo de alturas, la media general es ~1,71 m — un valor que no representa bien ni a hombres ni a mujeres.
- **Encontrá la variable que separa los grupos.** ¿Hay una columna en tu dataset que explique la bimodalidad? (género, tipo de cliente, canal de venta, región geográfica, dispositivo).
- **Separá y analizá cada grupo por separado.** Una vez que identificás los subgrupos, calculá medias, medianas y desviaciones para cada uno. La historia está en la diferencia entre ellos.

### Uniforme

Todos los valores aparecen con frecuencia aproximadamente igual. No hay un valor "típico": cualquier valor es igual de probable.

```
  ██████████████████████████████
  ──────────────────────────────
```

**Ejemplos reales:** números generados por un dado justo, números de lotería (idealmente), fechas de nacimiento en una muestra grande sin estacionalidad, llegadas de clientes en una hora de tráfico constante.

**Qué hacer:**
- La media y la mediana describen el centro pero **no capturan que no hay concentración**. No alcanza con reportarlas.
- Un histograma o un gráfico de barras es la mejor forma de mostrar que los datos son uniformes.
- Preguntate: ¿es uniforme porque así es el fenómeno, o es uniforme porque mis datos están mal? Si medís "temperatura corporal de pacientes" y te da uniforme entre 35 y 42 grados, algo está roto: la temperatura corporal real no es uniforme.

---

## Tabla resumen: formas de distribución

| Forma | ¿Cómo se ve? | Media vs. Mediana | ¿Qué hacer? |
|---|---|---|---|
| **Simétrica** | Campana equilibrada | Media ≈ Mediana | Usar media y desviación estándar con confianza |
| **Asimétrica positiva** | Pico a la izquierda, cola derecha larga | Media > Mediana | Reportar mediana; considerar transformación log |
| **Asimétrica negativa** | Pico a la derecha, cola izquierda larga | Media < Mediana | Reportar mediana; investigar causa de valores bajos |
| **Bimodal** | Dos picos separados | Media entre ambos picos (no describe a nadie) | Identificar la variable que separa los grupos; analizar cada grupo por separado |
| **Uniforme** | Plana, todas las barras iguales | Media ≈ Mediana ≈ centro del rango | Verificar que los datos sean correctos; graficar para mostrar uniformidad |

---

```mermaid
flowchart TD
    PREG["¿Qué querés ver<br/>de la distribución?"] --> FORMA{"¿Forma general?"}
    FORMA -->|"Sí"| HIST["📊 Histograma<br/>dividir en bins, contar frecuencia"]
    FORMA -->|"Sí"| KDE["📈 KDE / Densidad<br/>curva suave estimada"]
    PREG --> COMP{"¿Comparar<br/>muchos grupos?"}
    COMP -->|"Sí"| BOX["📦 Boxplot<br/>mediana, cuartiles, outliers<br/>ideal para muchos grupos lado a lado"]
    COMP -->|"Sí"| VIOLIN["🎻 Violin plot<br/>boxplot + densidad<br/>más detalle, más espacio"]
    PREG --> PERC{"¿Leer percentiles<br/>exactos?"}
    PERC -->|"Sí"| ECDF["📐 ECDF<br/>escalera acumulativa<br/>cada salto = un dato real"]
    PREG --> NORM{"¿Verificar<br/>normalidad?"}
    NORM -->|"Sí"| QQ["📏 QQ-plot<br/>puntos sobre la diagonal = normal"]
```

---

> **En criollo:** antes de calcular un solo número, mirá la forma de tus datos. Un histograma vale más que mil medias. Una tabla de frecuencia te dice exactamente dónde está la concentración. Un boxplot te muestra de un saque si hay outliers y si la distribución es simétrica. Un KDE te dibuja la curva suave para que veas la silueta general. Una ECDF te deja comparar grupos sin que un parámetro arbitrario te distorsione la vista.
>
> La estadística descriptiva empieza con los ojos. Si solo mirás números, podés pasar por alto una bimodalidad que esconde dos poblaciones distintas, una cola extrema que está inflando tu media, o datos que simplemente no tienen sentido. Graficar no es el paso final para embellecer un informe: es el paso **inicial** para entender qué está pasando.
>
> **Regla de oro práctica:** cada vez que abras un dataset nuevo, generá estas cuatro cosas antes de tocar nada más: (1) una tabla de frecuencias o `.describe()`, (2) un histograma con 3 anchos de bin distintos, (3) un boxplot para detectar outliers, y (4) chequeá media vs. mediana para confirmar la simetría. En 30 segundos ya sabés más sobre tus datos que en una hora de calcular promedios a ciegas.

---
⬅ [Anterior: 2.3 Medidas de dispersión](03-medidas-de-dispersion.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.5 Práctica — resúmenes estadísticos en Python](05-practica-resumenes-estadisticos-python.md)

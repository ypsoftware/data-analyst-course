# 9.2: Descomposición de series temporales

En la sección anterior aprendiste a limpiar y visualizar una serie temporal. Ahora vamos a separarla en sus piezas fundamentales. **Descomponer** una serie significa dividirla en tres componentes: tendencia, estacionalidad y residuo. Es como tomar un plato cocinado y separarlo en sus ingredientes originales.

¿Por qué descomponer? Porque cada componente cuenta una historia distinta:

- La **tendencia** te dice hacia dónde va el negocio en el largo plazo.
- La **estacionalidad** te dice qué patrones se repiten y cuándo esperar picos y valles.
- El **residuo** te dice qué eventos inesperados ocurrieron — y qué tan impredecible es tu serie.

```mermaid
flowchart LR
    S["📈 Serie original<br/>Y(t)"] --> T["🔹 Tendencia<br/>suavizar con media móvil"]
    S --> D["🔸 Sin tendencia<br/>Y(t) − T(t)"]
    D --> E["🔹 Estacionalidad<br/>promedio por período<br/>enero, febrero..."]
    D --> R["🔸 Residuo<br/>Y(t) − T(t) − E(t)<br/>lo que no es tendencia<br/>ni estacionalidad"]
```

> ⬅ [Anterior: 9.1 Exploración y limpieza de series temporales](01-exploracion-y-limpieza-de-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.3 Modelado y pronóstico](03-modelado-y-pronostico.md)

---

## Los dos modelos de descomposición

Hay dos maneras estándar de combinar los componentes. La elección depende de si la estacionalidad se mantiene constante o crece con la tendencia.

```mermaid
flowchart TD
    PREG{"¿La amplitud<br/>estacional es constante<br/>a lo largo del tiempo?"} -->|"✅ Sí"| ADI["➕ Modelo ADITIVO<br/>Y = T + E + R<br/>las fluctuaciones suman/restan<br/>una cantidad fija"]
    PREG -->|"❌ No<br/>crece con la tendencia"| MULTI["✖️ Modelo MULTIPLICATIVO<br/>Y = T × E × R<br/>las fluctuaciones son<br/>proporcionales al nivel"]
    MULTI --> ALT["💡 Alternativa:<br/>aplicar log(Y) y usar<br/>modelo aditivo"]
```

### Modelo aditivo

$$Y_t = T_t + E_t + R_t$$

La serie es la **suma** de tendencia, estacionalidad y residuo. Esto aplica cuando la amplitud de la estacionalidad es **constante** a lo largo del tiempo: el pico de diciembre es 5,000 unidades por encima de la tendencia todos los años, sin importar si la tendencia está en 10,000 o en 20,000.

**Ejemplo concreto.** Una tienda vende 2,000 camisetas extra cada diciembre, todos los años, haya crecido el negocio o no. La estacionalidad suma siempre el mismo número.

### Modelo multiplicativo

$$Y_t = T_t \times E_t \times R_t$$

La serie es el **producto** de los componentes. Esto aplica cuando la amplitud de la estacionalidad **crece o decrece** con la tendencia: si el negocio duplicó su tamaño, el pico de diciembre también se duplica.

**Ejemplo concreto.** Una cadena de cafeterías que crece año a año. Si en 2019 la estacionalidad de diciembre implicaba un 20% extra de ventas sobre la tendencia, en 2024 ese 20% representa una cantidad absoluta mucho mayor. La estacionalidad **multiplica** la tendencia, no le suma una constante.

¿Cómo saber cuál usar? Graficá la serie. Si las crestas y los valles mantienen más o menos la misma amplitud de principio a fin de la serie, usá el modelo aditivo. Si las oscilaciones se agrandan con el tiempo, usá el multiplicativo.

En la práctica, el modelo aditivo cubre muchísimos casos de negocio. Y si la serie crece mucho, siempre podés aplicarle un logaritmo para estabilizar la varianza y usar el aditivo sobre la serie transformada:

$$\log(Y_t) = \log(T_t) + \log(E_t) + \log(R_t)$$

---

## Extraer la tendencia: suavizado por media móvil

El primer componente que queremos aislar es la tendencia. La idea es simple: **suavizar** la serie para eliminar las fluctuaciones de corto plazo y quedarnos solo con el movimiento de largo plazo.

La técnica más intuitiva es la **media móvil** (*moving average*). Para cada punto en el tiempo, calculás el promedio de ese punto y sus vecinos. Los picos y valles se promedian entre sí y quedan suavizados.

### Media móvil simple

Para una media móvil de orden k, cada valor suavizado es:

$$\hat{T}_t = \frac{1}{k} \sum_{i=0}^{k-1} Y_{t-i}$$

Si k = 3, el valor suavizado del mes de marzo es el promedio de enero, febrero y marzo. Si k = 12, es el promedio de los últimos 12 meses.

**Ejemplo.** Ventas mensuales del primer año (1960):

| Mes | Ventas | MA(3) | MA(5) |
|---|---|---|---|
| Ene | 6,550 | — | — |
| Feb | 8,728 | (6550+8728+12026)/3 = 9,101 | — |
| Mar | 12,026 | (8728+12026+11891)/3 = 10,882 | (6550+8728+12026+11891+9484)/5 = 9,736 |
| Abr | 11,891 | (12026+11891+9484)/3 = 11,134 | (8728+12026+11891+9484+10460)/5 = 10,518 |
| May | 9,484 | (11891+9484+10460)/3 = 10,612 | (12026+11891+9484+10460+10988)/5 = 10,970 |
| Jun | 10,460 | ... | ... |

Fijate que los primeros y últimos valores no tienen suficientes vecinos y quedan sin definir (los guiones en la tabla). Con k más grande, esto es más notorio.

**¿Cuánto vale k?** Depende de la frecuencia de tus datos:
- Datos diarios con estacionalidad semanal: k = 7.
- Datos mensuales con estacionalidad anual: k = 12.
- Datos trimestrales con estacionalidad anual: k = 4.

Usando k = 12 para datos mensuales, la media móvil anula la estacionalidad anual: un año completo — con sus 12 meses de subidas y bajadas — se condensa en un solo número. Lo que sobrevive es la tendencia.

### Media móvil centrada

La media móvil que vimos arriba usa solo el pasado (es "hacia atrás"). Para descomposición, es mejor usar una **media móvil centrada** que tome el mismo número de puntos a cada lado:

$$\hat{T}_t = \frac{1}{m} \sum_{i=-h}^{h} Y_{t+i}$$

Por ejemplo, para k = 5 centrada, el valor de marzo es el promedio de enero, febrero, marzo, abril y mayo. La tendencia en marzo "sabe" lo que pasó después, lo cual es correcto para descomposición (estamos describiendo, no prediciendo).

En Python, la media móvil centrada se obtiene con `rolling(..., center=True)`:

```python
df["tendencia"] = df["sales"].rolling(window=12, center=True).mean()
```

**Problema práctico.** Si tu ventana es par (como 12), el centro de la ventana cae entre dos observaciones. Con k = 12, el "centro" de enero a diciembre es entre junio y julio. Las bibliotecas como `statsmodels` aplican un promedio móvil de 2×12 para corregir esto internamente. Es un detalle técnico; lo importante es que entiendas la intuición.

---

## Extraer la estacionalidad

Una vez que tenés la tendencia, obtener la estacionalidad es una resta (o división, según el modelo).

### En el modelo aditivo

Restás la tendencia de la serie original. Lo que queda es estacionalidad + residuo:

$$(E_t + R_t) = Y_t - \hat{T}_t$$

Después, para aislar la estacionalidad pura, promediás esos "desvíos" para cada período del ciclo. En datos mensuales con ciclo anual: promediás todos los eneros, todos los febreros, etc.

**Ejemplo concreto.** Para la serie de ventas de autos:

1. A cada mes le restamos su tendencia (media móvil centrada de 12 meses).
2. Obtenemos una serie de "desvíos" de aproximadamente 108 valores.
3. Agrupamos por mes del año:
   - Todos los eneros: [desvío_enero_1960, desvío_enero_1961, ..., desvío_enero_1968]
   - Todos los febreros: [desvío_febrero_1960, desvío_febrero_1961, ..., desvío_febrero_1968]
   - ...
4. Calculamos el promedio de cada mes: el **índice estacional** de enero es el promedio de los 9 desvíos de enero.
5. Centramos los índices (para que sumen cero en el modelo aditivo).

El resultado es un perfil de 12 números — uno por mes — que nos dice cuánto hay que sumarle o restarle a la tendencia en cada mes del año.

### En el modelo multiplicativo

Dividimos en vez de restar:

$$\frac{Y_t}{\hat{T}_t} = E_t \times R_t$$

Creamos índices estacionales que multiplican la tendencia (en lugar de sumarse). Un índice de 1.15 para diciembre significa "las ventas de diciembre son 15% más altas que la tendencia".

---

## El residuo: lo que el modelo no puede explicar

El residuo es lo que queda después de extraer tendencia y estacionalidad. En el modelo aditivo:

$$R_t = Y_t - \hat{T}_t - \hat{E}_t$$

El residuo **debería** ser ruido blanco: valores que oscilan alrededor de cero sin ningún patrón visible. Si en el residuo todavía ves una tendencia o un ciclo, es señal de que la descomposición no fue exitosa — hay estructura que no capturaste.

**¿Para qué sirve el residuo?**

1. **Detectar anomalías.** Un residuo muy grande (en valor absoluto) es un mes donde pasó algo inusual. Tal vez una campaña de marketing inesperadamente exitosa, o un problema de suministro.

2. **Validar el modelo.** Si el residuo tiene patrones, la descomposición no es adecuada. Por ejemplo, si los residuos son positivos durante varios años seguidos, probablemente la tendencia estimada es demasiado baja.

3. **Medir la impredecibilidad.** La desviación estándar del residuo te dice qué tan predecible es tu serie. Una desviación chica = serie predecible. Una desviación grande = mucho ruido, difícil de pronosticar.

---

## Descomposición con statsmodels

`statsmodels` tiene una función `seasonal_decompose` que hace todo lo anterior en una línea. Veamos cómo usarla:

```python
from statsmodels.tsa.seasonal import seasonal_decompose

# Descomposición aditiva
resultado = seasonal_decompose(df["sales"], model="additive", period=12)

# Los componentes quedan en:
# resultado.trend    -> tendencia estimada
# resultado.seasonal -> estacionalidad estimada
# resultado.resid    -> residuo estimado
```

El parámetro `period` es la longitud del ciclo estacional. Para datos mensuales con estacionalidad anual, `period=12`. Para datos diarios con estacionalidad semanal, `period=7`. Para datos horarios con estacionalidad diaria, `period=24`.

Podés graficar los cuatro paneles juntos:

```python
plt.figure(figsize=(12, 8))

plt.subplot(4, 1, 1)
plt.plot(df.index, df["sales"], color="steelblue", linewidth=0.8)
plt.title("Serie original")
plt.grid(True, alpha=0.3)

plt.subplot(4, 1, 2)
plt.plot(df.index, resultado.trend, color="darkorange", linewidth=0.8)
plt.title("Tendencia")
plt.grid(True, alpha=0.3)

plt.subplot(4, 1, 3)
plt.plot(df.index, resultado.seasonal, color="green", linewidth=0.8)
plt.title("Estacionalidad")
plt.grid(True, alpha=0.3)

plt.subplot(4, 1, 4)
plt.plot(df.index, resultado.resid, color="gray", linewidth=0.8)
plt.title("Residuo")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

---

## Leyendo los cuatro paneles de la descomposición

Vamos a interpretar qué nos dice la descomposición sobre nuestra serie de ventas de autos:

### Serie original (panel 1)

Ya la conocemos: ventas subiendo de ~10,000 a ~22,000 en 9 años, con picos anuales visibles y ruido considerable.

### Tendencia (panel 2)

La línea de tendencia es mucho más suave que la serie original. Sube de manera aproximadamente lineal hasta 1966-1967, y después parece aplanarse. Esto es información de negocio valiosa: **el crecimiento se está desacelerando**. Si solo miraras la serie original llena de picos y valles, ese aplanamiento podría pasarte desapercibido.

### Estacionalidad (panel 3)

El patrón estacional es clarísimo: valle profundo en invierno (enero-febrero), pico en verano (junio-julio). La amplitud es de aproximadamente ±3,000 a ±4,000 autos sobre/bajo la tendencia. Es decir, **la estacionalidad explica una variación de hasta 8,000 autos entre el peor y el mejor mes**, que es casi la mitad del nivel base de ventas. Ignorar la estacionalidad en este negocio sería suicida.

### Residuo (panel 4)

Los residuos oscilan alrededor de cero. La mayoría están en el rango de −5,000 a +5,000. No se ve una tendencia clara ni un patrón cíclico persistente — buena señal. Pero hay algunos residuos grandes (positivos y negativos) que merecen investigación: ¿qué pasó en esos meses?

---

## Estacionalidad vs. ciclos: no son lo mismo

Un error común es confundir **estacionalidad** con **ciclos**. La diferencia es crucial:

| Característica | Estacionalidad | Ciclo |
|---|---|---|
| Duración | Fija y conocida (12 meses, 7 días, 24 horas) | Variable e impredecible |
| Causa | Factores calendáricos (estaciones, feriados, fin de semana) | Factores económicos (recesión, expansión) |
| Frecuencia | Múltiples ciclos dentro del rango de datos | Poco frecuente (quizás 1 o 2 en toda la serie) |
| Tratamiento | Se modela explícitamente | Se absorbe en la tendencia o se trata como residuo |

**Ejemplo.** Las ventas de autos tienen estacionalidad anual (más ventas en verano, menos en invierno), pero también pueden tener un ciclo económico de 5-7 años (la economía se expande y se contrae). La estacionalidad la podés modelar con variables trigonométricas o índices estacionales. El ciclo es más difícil de predecir porque no sabés cuándo empieza ni cuánto dura.

---

## Cuándo la descomposición no es suficiente

La descomposición clásica que vimos — media móvil + promedios estacionales — funciona bien bajo ciertos supuestos que no siempre se cumplen:

1. **La estacionalidad es constante.** Si la estacionalidad cambia con el tiempo (por ejemplo, el pico de diciembre se volvió más intenso en los últimos años), la descomposición clásica promedia todos los años y pierde ese cambio.

2. **La tendencia es suave.** Si la tendencia tiene quiebres abruptos (la empresa abrió 10 sucursales nuevas en un mes), la media móvil los va a suavizar excesivamente.

3. **No hay valores atípicos.** Un outlier puede distorsionar la media móvil de varios períodos alrededor.

Para estos casos existen métodos más avanzados como STL (*Seasonal-Trend decomposition using LOESS*), disponibles en `statsmodels.tsa.seasonal.STL`. STL maneja mejor la estacionalidad cambiante y es robusto a outliers, pero para la mayoría de las series de negocio, la descomposición clásica es suficiente.

---

## Resumen: el flujo completo de descomposición

1. **Elegí el modelo** (aditivo o multiplicativo) según si la amplitud estacional es constante o creciente.
2. **Extraé la tendencia** con una media móvil del largo del ciclo estacional (12 para datos mensuales).
3. **Extraé la estacionalidad** como el promedio de los desvíos de cada período del ciclo.
4. **Calculá el residuo** como lo que sobra.
5. **Inspeccioná los cuatro paneles.** Verificá que el residuo no tenga patrones y que la estacionalidad capture ciclos regulares.
6. **Usá los componentes** para lo que sigue: la tendencia para entender hacia dónde va el negocio, la estacionalidad para planificar recursos, y el residuo para investigar anomalías.

En la próxima sección, vas a usar lo que aprendiste sobre descomposición para construir **modelos de pronóstico**. Vas a modelar la tendencia con regresión, capturar la estacionalidad con términos trigonométricos, y evaluar la calidad del pronóstico con métricas de error.

---
⬅ [Anterior: 9.1 Exploración y limpieza de series temporales](01-exploracion-y-limpieza-de-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.3 Modelado y pronóstico](03-modelado-y-pronostico.md)


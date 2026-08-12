# 2.3: Medidas de dispersión

Saber que "el ingreso promedio es 3000 USD" no te dice nada sobre cuán distintos son los ingresos entre sí. Dos grupos pueden tener exactamente la misma media y ser mundos completamente diferentes:

| | Valor 1 | Valor 2 | Valor 3 | Valor 4 | Valor 5 | Media |
|---|---|---|---|---|---|---|
| **Grupo A** | 2900 | 3000 | 3100 | 2950 | 3050 | **3000** |
| **Grupo B** | 100 | 500 | 8400 | 5500 | 500 | **3000** |

Misma media. Pero en el Grupo A todos ganan cerca de 3000. En el Grupo B los ingresos están por todos lados — desde 100 hasta 8400. **Un promedio sin medida de dispersión es un número huérfano.** No sabés si estás viendo un grupo homogéneo o un caos.

> ⬅ [Anterior: 2.2 Medidas de posición central](02-medidas-de-posicion-central.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.4 Explorar la distribución de los datos](04-explorar-la-distribucion-de-los-datos.md)

---

## Rango: lo más simple (y lo más frágil)

El rango es la diferencia entre el valor máximo y el valor mínimo:

```
rango = máximo − mínimo
```

> **Ejemplo:** Grupo A → rango = 3100 − 2900 = **200 USD**. Grupo B → rango = 8400 − 100 = **8300 USD**. La diferencia es abismal: el Grupo B es 40 veces más disperso que el A en términos de rango.

**El problema del rango:** usa solo dos valores de todo el dataset. Un solo outlier lo dispara. Es extremadamente frágil.

> **Ejemplo:** en el Grupo B, si el ingreso más alto fuera 50000 en vez de 8400, el rango pasaría a ser 49900. Todos los demás datos siguen igual, pero el rango se multiplicó por seis. El rango te habla de los extremos, no del grupo.

**¿Cuándo sirve el rango?** Para detectar errores de datos rápidamente. Si cargás una base de clientes y el rango de edades es de 0 a 250, algo está mal — probablemente hay un error de tipeo o un valor por defecto mal puesto. El rango es tu primera alarma antifraude de datos. Pero para describir dispersión, necesitás medidas más robustas.

---

## Percentiles y cuartiles: dividir los datos en partes

Un **percentil** es el valor por debajo del cual cae un porcentaje dado de los datos. Es una idea simple pero poderosísima: en vez de pensar en "el promedio", pensás en "qué valor deja al X % de los datos por debajo".

| Percentil | Nombre | Significado |
|---|---|---|
| **P25** | Primer cuartil (Q1) | El 25 % de los datos está por debajo de este valor |
| **P50** | Segundo cuartil (Q2) o Mediana | El 50 % está por debajo (es la mediana) |
| **P75** | Tercer cuartil (Q3) | El 75 % está por debajo; solo el 25 % está por encima |
| **P90** | Percentil 90 | El 10 % con mayores valores está por encima de este punto |
| **P10** | Percentil 10 | Solo el 10 % tiene valores más bajos que este |

> **Ejemplo concreto:** en una empresa de 1000 empleados, el salario en el percentil 90 es $8500. Esto significa que el 10 % de los empleados (100 personas) gana más de $8500, y el 90 % (900 personas) gana $8500 o menos. No necesitás saber el salario de cada uno para entender la estructura.

> **Ejemplo cotidiano:** si tu hijo está en el percentil 85 de altura para su edad, significa que es más alto que el 85 % de los niños de su misma edad. No necesitás saber cuánto mide exactamente ni cuánto miden los demás; el percentil ya te ubica en la distribución.

### Cómo calcular percentiles (conceptualmente)

1. Ordenás los datos de menor a mayor.
2. El percentil P se encuentra en la posición: `pos = (P/100) × (n + 1)`, donde n es la cantidad de datos.
3. Si la posición es un número entero, tomás ese valor. Si es decimal, interpolás entre los dos valores adyacentes.

> **Ejemplo con 7 datos ordenados:** 100, 200, 350, 500, 700, 900, 1200
>
> Q1 (percentil 25): posición = 0,25 × (7 + 1) = 2 → el segundo valor es **200**. El 25 % de los datos está por debajo de 200.
>
> Q3 (percentil 75): posición = 0,75 × (7 + 1) = 6 → el sexto valor es **900**. El 75 % está por debajo de 900, y el 25 % está por encima.

En la práctica no hacés esto a mano: `df['columna'].quantile(0.25)` en pandas, `=PERCENTIL.INC(rango; 0,25)` en Excel. Pero entender el concepto te permite interpretar lo que el software calcula.

---

## Rango intercuartílico (IQR): la dispersión del 50 % central

El IQR mide la dispersión de la mitad central de los datos, ignorando completamente los extremos. Es, junto con la mediana, la medida robusta por excelencia.

```
IQR = Q3 − Q1
```

> **Ejemplo con ingresos desordenados:**
> Valores: 12000, 700, 900, 600, 800
>
> Ordenados: 600, 700, 800, 900, 12000
> - Q1 ≈ Posición 1,5 → entre 600 y 700 → ~650
> - Q3 ≈ Posición 4,5 → entre 900 y 12000 → más cerca de 900
>
> Con un dataset pequeño la interpolación es aproximada. Pero la idea es clara: el IQR captura la dispersión del 50 % central, y los $12,000 del extremo no lo afectan para nada.

> **Ejemplo más realista:** tiempos de entrega de un e-commerce (en días), 1000 pedidos:
> - Q1 = 2 días (el 25 % más rápido entrega en 2 días o menos)
> - Q3 = 5 días (el 75 % entrega en 5 días o menos)
> - IQR = 5 − 2 = **3 días**
>
> Esto significa que el 50 % central de los pedidos llega en una ventana de solo 3 días (entre 2 y 5 días). Compará eso con el rango total si el pedido más demorado tardó 30 días. El IQR ignora ese extremo y describe la experiencia típica. El rango, en cambio, te hace pensar que el servicio es un desastre.

**El IQR como detector de outliers:** una regla muy usada (la regla de Tukey) dice que un valor es un outlier si está a más de 1,5 × IQR por debajo de Q1 o por encima de Q3:

- Límite inferior = Q1 − 1,5 × IQR
- Límite superior = Q3 + 1,5 × IQR

Esta es la lógica detrás de los "bigotes" del boxplot que vemos en la sección 2.4.

---

## Varianza y desviación estándar: las medidas clásicas

Son las medidas de dispersión más usadas en estadística inferencial y en modelos. Miden qué tan lejos están los datos de la media, en promedio. A diferencia del IQR, usan todos los datos — lo cual es una ventaja (más información) y una desventaja (sensibles a outliers).

### Varianza

Es el promedio de las distancias al cuadrado entre cada dato y la media:

```
varianza = Σ (xᵢ − media)² / (n − 1)
```

Usamos (n − 1) en vez de n cuando trabajamos con una **muestra** (que es casi siempre en análisis de datos). Esto se llama **corrección de Bessel** y produce una estimación menos sesgada de la varianza poblacional. Si tuvieras la población completa, usarías n.

> **Ejemplo paso a paso con el Grupo A:** 2900, 3000, 3100. Media = 3000.
>
> | Valor | Desviación de la media | Desviación al cuadrado |
> |---|---|---|
> | 2900 | 2900 − 3000 = −100 | (−100)² = 10000 |
> | 3000 | 3000 − 3000 = 0 | 0² = 0 |
> | 3100 | 3100 − 3000 = +100 | 100² = 10000 |
>
> Suma de cuadrados = 20000
> Varianza = 20000 / (3 − 1) = **10000 USD²**
>
> ¿El problema? El resultado está en **unidades al cuadrado**. "Dólares cuadrados" no significa nada intuitivamente. ¿Qué es un dólar cuadrado? Nada que puedas explicarle a un gerente.

### Desviación estándar

Es simplemente **la raíz cuadrada de la varianza**. Al sacar la raíz, volvemos a las unidades originales, y el número vuelve a tener sentido:

```
desviación estándar (SD) = √varianza
```

> **Ejemplo:** SD del Grupo A = √10000 = **100 USD**
>
> Esto sí es interpretable: "los ingresos del Grupo A se desvían, en promedio, unos 100 USD de la media de 3000 USD". Corto, claro, con sentido físico.

> **Ejemplo de interpretación práctica:** medís los tiempos de carga de 500 páginas de tu sitio web. Media = 2,1 segundos, SD = 0,3 segundos. Esto significa que la mayoría de las páginas cargan entre 1,8 y 2,4 segundos (media ± 1 SD). Es un sitio consistente. Si la SD fuera 3,5 segundos, algunas páginas cargarían casi instantáneamente y otras tardarían una eternidad — mismo promedio, experiencia de usuario totalmente distinta.

### La regla empírica (para distribuciones aproximadamente normales)

Para datos que siguen una forma de campana (distribución normal, que veremos en detalle en el Módulo 6), vale esta regla:

| Rango alrededor de la media | % aproximado de datos dentro del rango |
|---|---|
| media ± 1 SD | ~68 % |
| media ± 2 SD | ~95 % |
| media ± 3 SD | ~99,7 % |

> **Ejemplo:** la altura media de mujeres adultas en cierto país es 162 cm, con SD de 6 cm.
> - ~68 % mide entre 156 cm y 168 cm.
> - ~95 % mide entre 150 cm y 174 cm.
> - Si alguien mide 180 cm, está a 3 SD de la media. Es poco frecuente pero no imposible (~0,3 % de la población).

> **Ejemplo de negocio:** tu call center tiene un tiempo promedio de espera de 4 minutos con SD de 1,5 minutos. Aproximadamente el 68 % de las llamadas son atendidas en menos de 5,5 minutos. Pero el 16 % espera más de 5,5 minutos, y un 2,5 % espera más de 7 minutos. Con SD = 8 minutos y misma media, tendrías un call center caótico donde algunos atienden en segundos y otros esperan media hora.

---

## Desviación estándar vs. Error estándar: no son lo mismo

Este es uno de los conceptos que más se confunden en estadística, incluso entre profesionales. Son dos cosas completamente distintas, aunque emparentadas:

| | Desviación estándar (SD) | Error estándar (SE) |
|---|---|---|
| **¿Qué mide?** | Cuánto varían los datos individuales alrededor de la media de la muestra | Cuán precisa es la media muestral como estimación de la media poblacional verdadera |
| **Fórmula** | SD = √(Σ(xᵢ − x̄)² / (n − 1)) | SE = SD / √n |
| **¿Qué pasa si n crece?** | SD se **estabiliza** (la población no cambia su variabilidad) | SE **disminuye** (con más datos, estimás mejor la media) |
| **¿Para qué sirve?** | Describir la dispersión de los datos | Cuantificar la incertidumbre de tu estimación |
| **Unidad** | La misma que los datos originales | La misma que los datos originales |

> **Ejemplo concreto e intuitivo:** medís la altura de 100 personas al azar.
> - Media muestral: 170 cm
> - SD: 10 cm → "las personas en esta muestra varían típicamente ±10 cm de la media"
> - SE: 10 / √100 = **1 cm** → "si tomara otra muestra de 100 personas, la media probablemente estaría a no más de 1 cm de 170"
>
> Si en vez de 100 medís 10,000 personas:
> - SD: sigue siendo ~10 cm (la población no cambia)
> - SE: 10 / √10000 = **0,1 cm** (tu estimación es mucho más precisa)
>
> **La intuición clave:** SD describe la población; SE describe tu estimación. La población no se vuelve más homogénea porque midas más gente. Pero tu estimación de la media se vuelve más precisa cuantos más datos tenés.

**Regla para reportar:**
- En **estadística descriptiva** (este módulo), reportá SD. Estás describiendo tus datos, no haciendo inferencia.
- En **estadística inferencial** (Módulos 6 y 7), reportá SE o intervalos de confianza. Ahí estás haciendo afirmaciones sobre la población a partir de tu muestra.

---

## Coeficiente de variación (CV): comparar dispersiones entre variables distintas

¿Son los salarios más dispersos que los años de antigüedad en tu empresa? No podés comparar directamente una SD en dólares con una SD en años. El coeficiente de variación resuelve esto: expresa la dispersión como proporción de la media, eliminando las unidades.

```
CV = SD / media
```

Se interpreta como proporción (0,35) o como porcentaje (35 %). No tiene unidades.

> **Ejemplo:** comparás la dispersión relativa de dos productos con precios muy distintos:
> - Producto económico: media = $8, SD = $6 → CV = 6/8 = **0,75 (75 %)**
> - Producto premium: media = $500, SD = $50 → CV = 50/500 = **0,10 (10 %)**
>
> Aunque el producto premium tiene una SD en dólares mucho mayor ($50 vs $6), su dispersión relativa es mucho menor. El producto económico es muchísimo más variable en relación a su precio. El CV te permite esta comparación porque elimina la escala.

> **Ejemplo de negocio:** querés saber qué métrica de tu operación es más estable mes a mes:
> - Ventas mensuales: media = $200,000, SD = $45,000 → CV = 0,225 (22,5 %)
> - Tickets de soporte: media = 320, SD = 28 → CV = 0,0875 (8,75 %)
> - Devoluciones: media = 15, SD = 6 → CV = 0,40 (40 %)
>
> Las devoluciones son la métrica más volátil en términos relativos, aunque en números absolutos sean pequeñas. Los tickets de soporte son sorprendentemente estables. Esto sin CV no lo ves.

**Precaución:** el CV no funciona cuando la media está cerca de cero (el cociente explota) o cuando los datos pueden tomar valores negativos y positivos (la media puede ser cercana a cero por cancelación).

> **Contraejemplo — cuando el CV se rompe:** querés comparar la variabilidad de la temperatura en dos ciudades usando grados Celsius. Ciudad X: media = 2 °C, SD = 4 °C → CV = 4/2 = 2,0 (200 %). Ciudad Y: media = 20 °C, SD = 4 °C → CV = 4/20 = 0,20 (20 %). Misma desviación estándar exacta (4 °C), pero el CV dice que Ciudad X es diez veces más "variable". Es un artefacto matemático: la escala Celsius tiene un cero arbitrario (0 °C no significa "ausencia de temperatura", es solo el punto de congelamiento del agua), así que dividir por la media no tiene sentido físico. Si la media de Ciudad X hubiera sido -1 °C en vez de 2 °C, el CV daría negativo, algo absurdo para una medida de dispersión. **La lección:** el CV solo tiene sentido en variables con un cero verdadero (ingresos, ventas, tiempos, cantidades — donde 0 significa "nada"). Para temperaturas, alturas relativas o cualquier escala con cero arbitrario, compará directamente la desviación estándar en las unidades originales.

---

## Resumen ejecutivo: qué medida de dispersión usar

| Querés saber… | Usá… | Porque… |
|---|---|---|
| ¿Qué tan dispersos están los datos individuales? | **Desviación estándar (SD)** | Es la medida clásica, expresada en las unidades originales |
| ¿Cuál es la dispersión del 50 % central, ignorando extremos? | **IQR** | Robusto a outliers, ideal para datos asimétricos |
| ¿Hay valores sospechosamente lejanos? | **Rango** | Detecta errores de datos y valores imposibles |
| ¿Qué tan precisa es mi estimación de la media? | **Error estándar (SE)** | Para inferencia; disminuye con el tamaño de muestra |
| ¿Cómo comparo dispersión entre variables con unidades o escalas distintas? | **Coeficiente de variación (CV)** | Elimina las unidades; expresa dispersión relativa |
| ¿Cuál es el rango típico para la mayoría de los datos? | **SD** con regla empírica (±2 SD cubre ~95 %) | Fácil de comunicar a no-técnicos |

---

> **En criollo:** nunca reportes una media sin su medida de dispersión. "El tiempo promedio de entrega es 3 días" no dice nada. ¿Es 3 ± 0,5 días (servicio predecible, podés hacer promesas a clientes) o 3 ± 8 días (un caos, algunos esperan medio mes)? La diferencia entre esos dos escenarios es la diferencia entre un negocio que funciona y uno que no. Y solo la medida de dispersión te la muestra.

---
⬅ [Anterior: 2.2 Medidas de posición central](02-medidas-de-posicion-central.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.4 Explorar la distribución de los datos](04-explorar-la-distribucion-de-los-datos.md)

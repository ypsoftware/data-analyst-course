# 2.2: Medidas de posición central

Cuando tenés cientos o miles de datos, necesitás una forma de resumirlos en **un solo número** que represente "el centro" de la distribución. Ese número es lo que la gente normalmente llama "el promedio". Pero hay más de un promedio, y cada uno cuenta una historia distinta. Elegir el correcto — o el incorrecto — puede cambiar completamente lo que tus datos dicen.

> ⬅ [Anterior: 2.1 Tipos de datos y datos estructurados](01-tipos-de-datos-y-datos-estructurados.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.3 Medidas de dispersión](03-medidas-de-dispersion.md)

---

## Media aritmética: el promedio de toda la vida

La media es la suma de todos los valores dividida por la cantidad de observaciones. Es lo primero que se nos viene a la cabeza cuando escuchamos "promedio".

```
media = (x₁ + x₂ + … + xₙ) / n
```

Donde n es el número total de observaciones y xᵢ es cada valor individual.

> **Ejemplo sencillo:** las edades de 5 personas: 22, 25, 30, 35, 38
>
> Media = (22 + 25 + 30 + 35 + 38) / 5 = 150 / 5 = **30 años**
>
> Treinta años describe razonablemente bien al grupo. Todos rondan esa edad.

Hasta acá, todo bien. El problema aparece cuando los datos tienen valores extremos.

### El talón de Aquiles de la media: sensibilidad a valores extremos

La media se deja arrastrar por los outliers. Un solo valor extremo infla (o hunde) la media y la aleja de lo que realmente es "típico" en el grupo.

> **Ejemplo clave:** los ingresos mensuales (en USD) de 5 personas:
> 600, 700, 800, 900, 12000
>
> Media = (600 + 700 + 800 + 900 + 12000) / 5 = 15000 / 5 = **3000 USD**
>
> ¿El ingreso "típico" de este grupo es 3000 USD? Cuatro de las cinco personas ganan menos de 1000. Esa media de 3000 no representa a nadie. Es un número matemáticamente correcto y humanamente engañoso.

Este ejemplo no es artificial. Es exactamente lo que pasa con los ingresos en cualquier país: unas pocas personas con ingresos altísimos inflan la media y la alejan de lo que gana la persona típica.

> **La analogía del bar:** Wheelan propone imaginar diez personas en un bar, cada una ganando $35,000 al año. La media es $35,000. Entra Bill Gates, con un ingreso anual de mil millones de dólares. Ahora hay once personas y la media es de aproximadamente **91 millones de dólares**. ¿Se volvieron ricos los diez que ya estaban? No. La media miente — o mejor dicho, la media es técnicamente correcta pero describe mal la realidad del grupo.

**Regla de oro:** si los datos tienen valores extremos, nunca uses solo la media. Acompañala siempre con la mediana. Si media y mediana son muy distintas, los datos tienen una distribución asimétrica y la media está siendo arrastrada por la cola.

---

## Mediana: el valor del medio

La mediana es el valor que divide los datos en dos mitades iguales: el 50 % de los datos está por debajo y el 50 % está por encima. Es **resistente a outliers**: no le importa qué tan extremos sean los valores de las puntas, solo le importa su posición en la lista ordenada.

**Cómo se calcula:**

1. Ordenás todos los valores de menor a mayor.
2. Si la cantidad de datos (n) es impar, la mediana es el valor que ocupa la posición central.
3. Si n es par, la mediana es el promedio de los dos valores centrales.

> **Ejemplo con los mismos ingresos** (ordenados):
> 600, 700, 800, 900, 12000
>
> n = 5 (impar). Posición central = (5 + 1) / 2 = 3. El tercer valor es **800 USD**.
>
> Compará: media = 3000, mediana = 800. La mediana describe muchísimo mejor el ingreso típico de este grupo. Cuatro de cinco personas ganan alrededor de 800; una gana mucho más. La mediana refleja eso; la media, no.

> **Ejemplo con n par:**
> Ingresos: 600, 700, 800, 900, 12000, 13000
>
> n = 6 (par). Los dos valores centrales son la posición 3 (800) y la 4 (900).
> Mediana = (800 + 900) / 2 = **850 USD**.

### Por qué la mediana es "robusta"

Un estimador es **robusto** (o resistente) cuando no cambia drásticamente al agregar o modificar valores extremos. La mediana es el ejemplo perfecto:

> **Ejemplo:** al grupo de 5 ingresos, agreguemos un nuevo dato de 50,000 USD:
>
> - Nueva media: (600 + 700 + 800 + 900 + 12000 + 50000) / 6 = 65000 / 6 = **10,833 USD**
> - Nueva mediana: (800 + 900) / 2 = **850 USD**
>
> La media saltó de 3,000 a 10,833 con un solo dato nuevo — se triplicó. La mediana apenas se movió de 800 a 850. Eso es robustez.

En la práctica, la mediana es la medida de centro por defecto para cualquier variable donde sospechás que hay valores extremos: ingresos, precios de propiedades, tiempos de carga de un sitio web, duración de llamadas a un call center.

---

## Moda: el valor más frecuente

La moda es el valor que **más se repite** en los datos. Es la única medida de centro que funciona para variables categóricas. No podés calcular la media ni la mediana de colores o tipos de cliente, pero sí podés decir cuál es el más común.

> **Ejemplo:** colores de auto más vendidos en un mes:
> rojo, azul, blanco, blanco, azul, blanco, negro, blanco, rojo
>
> Moda = **blanco** (aparece 4 veces). Simple y claro.

> **Ejemplo de negocio:** en una tienda online, los métodos de pago usados en el último mes fueron:
> Tarjeta de crédito: 450 compras
> Transferencia: 120 compras
> Billetera digital: 230 compras
> Efectivo contra entrega: 80 compras
>
> La moda es "tarjeta de crédito". No necesitás más que contar.

### Distribuciones según su cantidad de modas

La cantidad de modas de una distribución te dice mucho sobre la estructura de los datos:

| Tipo | Descripción | Ejemplo |
|---|---|---|
| **Unimodal** | Un solo valor o pico domina la distribución | Alturas de mujeres adultas (pico ~1,60-1,65 m) |
| **Bimodal** | Dos picos distintos; sugiere **dos subgrupos** mezclados | Alturas de una población con hombres y mujeres juntos (pico en ~1,65 m y pico en ~1,78 m) |
| **Multimodal** | Tres o más picos | Horarios de llegada a un edificio de oficinas (picos a las 8:00, 9:00 y 10:00 — distintos horarios de entrada) |

> **Ejemplo concreto — bimodalidad que esconde información:** medís los tiempos de carga de tu sitio web durante un mes. El histograma muestra dos picos claros: uno alrededor de 0,8 segundos y otro alrededor de 4,5 segundos. La media te dice 2,1 segundos — "nada mal". Pero investigando descubrís que el pico rápido corresponde a usuarios de Norteamérica (servidor cercano) y el pico lento a usuarios de Asia (servidor lejano). Tus datos escondían dos poblaciones distintas. Si solo mirás la media, no ves el problema.

> **Regla práctica:** si detectás una distribución bimodal, no calcules una sola media para todo. Separá los datos en los subgrupos que generan cada moda y analizalos por separado. La media de dos grupos mezclados no describe a ninguno de los dos.

---

## Media recortada (trimmed mean): el compromiso

La media recortada es un punto intermedio entre la media (que usa todos los datos pero es sensible a extremos) y la mediana (que es robusta pero ignora la magnitud de los valores). Funciona así: descartás un porcentaje fijo de los valores más bajos y más altos, y calculás la media del resto.

> **Ejemplo:** con los 5 ingresos originales (600, 700, 800, 900, 12000), calculamos la media recortada al 20 %.
>
> 20 % de 5 datos = 1 dato de cada extremo.
> Descartamos el más bajo (600) y el más alto (12000).
> Media de lo que queda: (700 + 800 + 900) / 3 = **800 USD**.
>
> En este caso coincide con la mediana, pero en datasets más grandes la media recortada y la mediana pueden diferir. La media recortada usa más información que la mediana (considera los valores, no solo su posición) pero menos que la media (ignora los extremos).

En Python:
```python
from scipy.stats import trim_mean
trim_mean(datos, proportiontocut=0.1)  # Recorta 10% de cada extremo
```

**¿Cuándo usarla?** Cuando tenés muchos datos, sospechás que hay algunos valores extremos pero no querés descartarlos por completo, y necesitás un estimador que use más información que la mediana. Es muy usada en estadísticas deportivas (puntajes de jueces, donde se descarta la nota más alta y la más baja) y en indicadores económicos.

---

## Media ponderada (weighted mean)

A veces no todos los datos tienen la misma importancia. La media ponderada asigna un **peso** distinto a cada valor, reflejando su relevancia relativa.

```
media ponderada = Σ (xᵢ × wᵢ) / Σ wᵢ
```

Donde wᵢ es el peso de cada observación.

> **Ejemplo:** calculás la nota final de un curso donde el examen vale 60 %, el trabajo práctico 30 % y la participación 10 %.
>
> Nota examen: 85, peso: 0,60
> Nota TP: 70, peso: 0,30
> Nota participación: 90, peso: 0,10
>
> Media simple (sin pesos): (85 + 70 + 90) / 3 = 81,7
> Media ponderada: (85×0,60 + 70×0,30 + 90×0,10) / (0,60+0,30+0,10) = (51 + 21 + 9) / 1 = **81,0**
>
> La media ponderada es más baja porque el examen (la nota más alta) tiene más peso, pero el trabajo práctico (la nota más baja) también pesa bastante. En este caso la diferencia es pequeña, pero en contextos donde los pesos son muy desiguales, la diferencia puede ser enorme.

> **Ejemplo de negocio:** una cadena de tiendas quiere calcular el precio promedio de un producto. No es lo mismo promediar los precios de cada tienda (todas pesan igual) que ponderar por la cantidad de unidades vendidas en cada una. Si la tienda más grande vende el 70 % de las unidades a $10 y dos tiendas chicas venden a $15, la media simple es (10+15+15)/3 = $13,33, pero la media ponderada por ventas es mucho más cercana a $10, que es lo que paga la mayoría de los clientes.

---

## Cuándo usar cada medida: guía práctica

| Situación | Usá… | Porque… |
|---|---|---|
| Datos simétricos, sin outliers | **Media** | Coincide aproximadamente con la mediana y usa toda la información disponible |
| Datos asimétricos o con outliers | **Mediana** | No se deja arrastrar por los extremos. Es la opción correcta para ingresos, precios, tiempos de espera |
| Variables categóricas nominales | **Moda** | Es la única que tiene sentido. No podés calcular media ni mediana de "color favorito" |
| Variables ordinales | **Mediana** | Respeta el orden sin asumir distancias iguales entre categorías. "La satisfacción mediana es 4" tiene sentido; "la satisfacción media es 3,7" es dudoso |
| Querés un compromiso entre media y mediana | **Media recortada** | Descarta los extremos pero usa la magnitud del resto. Útil cuando tenés muchos datos y pocos outliers |
| Los datos tienen pesos distintos | **Media ponderada** | Cuando ciertas observaciones importan más que otras por su frecuencia, volumen o relevancia |

---

## El signo de alerta: cuando media y mediana no coinciden

La comparación entre media y mediana es una de las herramientas de diagnóstico más rápidas y poderosas de la estadística descriptiva. Con solo mirar cuál de las dos es mayor, ya sabés hacia dónde se inclina la distribución:

| Relación | Qué significa | Ejemplos típicos |
|---|---|---|
| **Media > Mediana** | Cola a la derecha (asimetría positiva). Hay valores muy altos que estiran la media hacia arriba | Ingresos, precios de propiedades, duración de llamadas, tiempo en un sitio web |
| **Media < Mediana** | Cola a la izquierda (asimetría negativa). Hay valores muy bajos que estiran la media hacia abajo | Edad de fallecimiento (la mayoría muere a edades avanzadas), notas de un examen fácil |
| **Media ≈ Mediana** | Distribución aproximadamente simétrica | Alturas, pesos, errores de medición, temperaturas diarias |

> **Ejemplo concreto de detección:** cargás un dataset de ventas mensuales de 200 sucursales. La media de ventas es $85,000, la mediana es $42,000. La media casi duplica a la mediana. Conclusión inmediata: hay unas pocas sucursales que venden muchísimo (probablemente las de zonas comerciales premium) y la mayoría vende bastante menos. Cualquier informe que hable de la "venta promedio" sin mencionar la mediana está ocultando que la mayoría de las sucursales vende menos de la mitad del "promedio".

Este simple chequeo —media vs. mediana— deberías hacerlo con cada variable numérica de tu dataset antes de sacar conclusiones. Es gratis, es instantáneo y te puede salvar de contar una historia equivocada.

---

> **En criollo:** cuando alguien te diga "el promedio es X", tu primera pregunta mental debe ser: ¿media o mediana? Y la segunda: ¿hay valores extremos en estos datos? Si la respuesta a la segunda es "sí" y solo te dieron la media, desconfiá. Si la distribución es asimétrica —y en el mundo real, muchísimas variables de negocio lo son— la media y la mediana cuentan historias distintas. Un buen analista reporta ambas.

---
⬅ [Anterior: 2.1 Tipos de datos y datos estructurados](01-tipos-de-datos-y-datos-estructurados.md) &nbsp; | &nbsp; ▶ [Siguiente: 2.3 Medidas de dispersión](03-medidas-de-dispersion.md)

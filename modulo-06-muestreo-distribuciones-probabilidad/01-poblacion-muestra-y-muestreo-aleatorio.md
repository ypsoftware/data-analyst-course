# 6.1: Población, muestra y muestreo aleatorio

Hasta ahora trabajamos con datasets que teníamos completos: una tabla con todas las ventas del año, todos los clientes registrados, todas las transacciones del día. Pero en el mundo real **casi nunca tenés todos los datos**. No podés encuestar a todos los votantes de un país ni medir la altura de todos los habitantes de una ciudad. Lo que hacés es tomar una **muestra** y, a partir de ella, inferir algo sobre la **población** completa.

> ▶ [Siguiente: 6.2 Sesgo de selección y calidad de los datos](02-sesgo-de-seleccion-y-calidad-de-los-datos.md)

---

## Población vs. muestra: la distinción fundamental

| Concepto | Definición | Ejemplo |
|---|---|---|
| **Población (N)** | El conjunto completo de elementos que te interesa estudiar | Todos los clientes activos de tu empresa (120 000) |
| **Muestra (n)** | Un subconjunto de la población que efectivamente observás y medís | 500 clientes seleccionados para una encuesta de satisfacción |
| **Parámetro** | Una característica numérica de la **población** (generalmente desconocida) | La media real de gasto mensual de todos los clientes (μ) |
| **Estadístico** | Una característica numérica de la **muestra** (la calculás con tus datos) | La media de gasto mensual de los 500 encuestados (x̄) |

La diferencia entre parámetro y estadístico es sutil pero crucial. Fijate en la notación:

- **μ** (mu, letra griega) = media de la **población** (parámetro, casi siempre desconocido).
- **x̄** (x-barra) = media de la **muestra** (estadístico, lo calculás vos).

> **Ejemplo concreto:** querés saber el ingreso promedio de todos los adultos en Paraguay. La población N son ~5 millones de adultos. No podés preguntarles a todos. Tomas una muestra de n = 2000 personas. La media de esa muestra (x̄ = Gs. 3 200 000) es tu **estimación** del parámetro poblacional μ. Pero μ podría ser Gs. 3 100 000 o Gs. 3 350 000. **Nunca lo sabrás con certeza**, solo podés estimarlo con un margen de error.

---

## Muestreo aleatorio simple

El muestreo aleatorio simple (MAS) es el estándar de oro: **cada elemento de la población tiene exactamente la misma probabilidad de ser seleccionado**. Es como meter la mano en una urna con bolitas numeradas y sacar una sin mirar.

El MAS se puede hacer de dos formas:

| Tipo | Cómo funciona | Cuándo usarlo |
|---|---|---|
| **Con reemplazo** | Después de sacar un elemento, lo "devolvés" a la población. Puede salir sorteado otra vez. | Cuando la población es enorme y la probabilidad de repetir es insignificante; o en bootstrap (sección 6.5). |
| **Sin reemplazo** | Una vez seleccionado, el elemento ya no vuelve a participar. | La mayoría de las encuestas y estudios del mundo real. |

> **Ejemplo:** si tenés una base de 100 000 clientes y querés una muestra de 1000, en Python harías:
> ```python
> import pandas as pd
> muestra = df.sample(n=1000, random_state=42)
> ```
> `random_state` fija la semilla para que el resultado sea reproducible. Sin esto, cada vez que corras el código obtendrías una muestra distinta.

### ¿Por qué aleatorio?

Porque el azar es la única garantía de que tu muestra **no tenga sesgo sistemático**. Si elegís "los primeros 100 que aparecen en la lista" o "los que responden un formulario online", estás introduciendo un sesgo — y ningún tamaño de muestra lo corrige.

---

## Sesgo de muestra: cuando la muestra no representa

El sesgo de muestra ocurre cuando la muestra difiere de la población de forma **sistemática** (no aleatoria), y esa diferencia distorsiona tus conclusiones.

### El caso clásico: la encuesta del Literary Digest (1936)

La revista *Literary Digest* encuestó a **10 millones de personas** para predecir las elecciones presidenciales de EE.UU. entre Alf Landon y Franklin D. Roosevelt. Predijo una victoria aplastante de Landon. Perdió estrepitosamente: Roosevelt ganó con el 60 % del voto popular.

¿Qué falló? La muestra era enorme, pero **sesgada**: encuestaron a suscriptores de la revista (gente de clase media-alta) y a dueños de teléfonos y automóviles (artículos de lujo en 1936). Esa gente votaba republicano. Los pobres —que votaban demócrata— no aparecían en la muestra.

Mientras tanto, George Gallup encuestó solo a **2000 personas** pero con una muestra representativa, y acertó.

> **Moraleja:** una muestra chica pero representativa le gana a una muestra enorme pero sesgada. El tamaño no cura el sesgo.

### Sesgo de autoselección

Ocurre cuando los elementos **deciden por sí mismos** si participan o no. Los que deciden participar suelen ser diferentes de los que no.

> **Ejemplo:** las reseñas de restaurantes en internet. La gente que escribe reseñas no es una muestra aleatoria de todos los comensales. Escribe el que tuvo una experiencia excelente (para presumir) o pésima (para desquitarse). El 90 % que tuvo una experiencia "normal" probablemente no escribe nada. Por eso el promedio de estrellas puede no reflejar la experiencia típica.

---

## Muestreo estratificado

A veces un muestreo aleatorio simple no alcanza porque ciertos subgrupos de la población son muy chicos y podrían no aparecer en la muestra, o aparecer en proporción insuficiente.

El **muestreo estratificado** divide la población en **estratos** (grupos homogéneos) y toma una muestra aleatoria **dentro de cada estrato**.

> **Ejemplo:** querés estudiar hábitos de compra en tres segmentos de clientes: "Premium" (5 % de la base), "Regular" (35 %) y "Básico" (60 %). Con MAS, en una muestra de 200 clientes esperarías solo ~10 Premium. Con muestreo estratificado podés tomar 50 de cada segmento a propósito, para tener suficiente poder estadístico en todos los grupos.

---

## Regresión a la media

Este es uno de los conceptos más engañosos —y más importantes— de la estadística. La **regresión a la media** dice que si medís algo dos veces, los valores extremos en la primera medición tienden a estar más cerca del promedio en la segunda.

No es una ley física ni una fuerza misteriosa. Es simplemente que **los valores extremos suelen ser una combinación de habilidad real + suerte**, y la suerte no se repite.

### El sophomore slump (la maldición del novato)

En los deportes profesionales, el "novato del año" casi siempre rinde menos en su segunda temporada. ¿Se volvió peor? No. Es que para ser el mejor novato necesitás talento **y** una dosis inusual de buena suerte. Al año siguiente el talento sigue ahí, pero la suerte vuelve a su nivel normal. El rendimiento "regresa" a la media.

> **Ejemplo de negocio:** una sucursal tiene ventas récord un mes. El gerente regional la pone como ejemplo y exige a las demás que copien "lo que sea que esté haciendo". Al mes siguiente, las ventas de esa sucursal bajan. ¿Dejó de funcionar la estrategia? Probablemente no: el mes récord fue en parte mérito y en parte factores aleatorios favorables. La regresión a la media hizo el resto.

### Cuidado: no confundir con causalidad

Si implementás un castigo a los empleados con peor rendimiento y al mes siguiente "mejoran", no asumas que el castigo funcionó. Si justo los castigaste cuando estaban en su peor momento (por mala suerte), la mejora puede ser simplemente regresión a la media. Para evaluar si una intervención funciona, **necesitás un grupo de control** (Módulo 7).

> **Dato histórico:** Francis Galton descubrió este fenómeno en 1886 estudiando la altura de padres e hijos. Los padres muy altos tenían hijos altos, pero no tanto como ellos. Los padres muy bajos tenían hijos bajos, pero no tanto como ellos. De ahí viene la palabra "regresión" — que décadas después se usaría para nombrar una técnica estadística completamente distinta (regresión lineal, Módulo 8).

---

## Conceptos clave de esta sección

| Idea | En criollo |
|---|---|
| Población = todos los que te interesan | "La torta entera" |
| Muestra = los que efectivamente mediste | "La porción que probaste" |
| MAS = cada elemento igual probabilidad | "Sortear sin hacer trampa" |
| Sesgo de muestra = la muestra no se parece a la población | "Medir la opinión política en la puerta de un country club" |
| Regresión a la media = lo extremo tiende a normalizarse | "El mes récord de ventas probablemente fue en parte suerte" |

---
▶ [Siguiente: 6.2 Sesgo de selección y calidad de los datos](02-sesgo-de-seleccion-y-calidad-de-los-datos.md)


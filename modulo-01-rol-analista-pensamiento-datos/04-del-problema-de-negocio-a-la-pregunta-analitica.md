# 1.4: Del problema de negocio a la pregunta analítica

**Concepto:** aprender a convertir un problema de negocio difuso ("estamos perdiendo clientes") en una pregunta analítica concreta que se puede responder con datos, y a organizar ese proceso en un ciclo de trabajo ordenado y repetible.

> ⬅ [Anterior: 1.3 La analítica como ventaja competitiva](03-la-analitica-como-ventaja-competitiva.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## La trampa de empezar por el código

La mayoría de la gente que se inicia en datos comete el mismo error: abre Python o SQL antes de haber entendido qué problema está tratando de resolver. Escribe `import pandas as pd`, lee un CSV, calcula medias, saca histogramas... y termina con un montón de números y gráficos que no responden ninguna pregunta de negocio porque nunca hubo una pregunta.

Provost & Fawcett dedican el capítulo 2 de su libro a establecer que **data mining — y por extensión cualquier proyecto analítico — es un proceso con etapas bien definidas.** No es un acto heroico de inspiración individual. Es una disciplina. Y como toda disciplina, tiene método.

El método se llama **CRISP-DM** (Cross-Industry Standard Process for Data Mining), y aunque fue propuesto en el año 2000, sigue siendo el marco de referencia para estructurar proyectos de datos. No importa si usás Python, R, SQL o Excel: el proceso mental es el mismo.

La idea central es simple y poderosa: **descomponer un problema de negocio en subtareas, resolver cada subtarea, y recomponer las soluciones para resolver el problema original.**

---

## El ciclo de vida de un proyecto analítico

El ciclo tiene seis etapas. No son rígidas ni lineales — en la práctica vas a ir y venir entre ellas constantemente. Pero sirven como mapa mental de dónde estás parado y qué te falta.

```
  ┌──────────────────────────────────────┐
  │                                      │
  ▼                                      │
┌─────────────────┐                      │
│  1. Entender    │                      │
│   el negocio    │                      │
└────────┬────────┘                      │
         ▼                               │
┌─────────────────┐                      │
│  2. Entender    │                      │
│   los datos     │                      │
└────────┬────────┘                      │
         ▼                               │
┌─────────────────┐                      │
│  3. Preparar    │ ← Acá se pasa más    │
│   los datos     │   tiempo del que     │
└────────┬────────┘   parece             │
         ▼                               │
┌─────────────────┐                      │
│  4. Analizar /   │                      │
│   Modelar        │                      │
└────────┬────────┘                      │
         ▼                               │
┌─────────────────┐                      │
│  5. Evaluar     │──────────────────────┘
└────────┬────────┘   (volvés a etapas
         ▼             anteriores si algo
┌─────────────────┐    no cierra)
│  6. Comunicar /  │
│   Desplegar      │
└─────────────────┘
```

Las flechas curvas no son decoración: son la parte más importante del diagrama. En todo proyecto real, vas a descubrir en la etapa 3 que los datos que necesitás no existen, y vas a volver a la etapa 2 para buscar una fuente alternativa. Vas a estar en la etapa 4 y darte cuenta de que tu análisis no responde la pregunta que formulaste en la etapa 1, y vas a reformular la pregunta. Vas a evaluar tus resultados en la etapa 5 y encontrar algo raro que te obligue a volver a preparar los datos. Esto no es un fracaso del proceso — **es el proceso.**

Veamos cada etapa en detalle.

---

### Etapa 1: Entender el negocio

Esta es la etapa más importante de todo el ciclo. También es la que más se saltea. El error clásico es recibir un pedido — "necesito un reporte de ventas" — y salir corriendo a armarlo sin preguntar nada más. Pero el pedido no es el problema. El pedido es la solución que tu interlocutor **cree** que necesita. Tu trabajo es excavar hasta encontrar el problema real.

Provost & Fawcett insisten en que los proyectos de datos requieren una interacción estrecha entre quien analiza y quien decide. No son dos roles separados que se pasan una especificación por mail. Son dos personas que conversan, iteran y refinan juntas la pregunta hasta que está lo suficientemente clara como para responderla con datos.

**Las cuatro preguntas que deberías hacer siempre:**

1. **¿Cuál es la decisión que querés tomar?** No "¿qué reporte querés?". No "¿qué métrica te interesa?". La decisión. Si no hay una decisión esperando del otro lado, estás a punto de producir información decorativa.

2. **¿Qué harías distinto si los datos confirman tu hipótesis? ¿Y si la contradicen?** Esta es la pregunta más reveladora. Si la persona no puede responderla, o su respuesta es la misma para ambos escenarios ("de cualquier manera vamos a hacer X"), entonces los datos son irrelevantes para esta decisión y el proyecto no debería existir.

3. **¿Cuándo necesitás la respuesta?** El plazo determina la profundidad del análisis. No es lo mismo "necesito una respuesta para la reunión de directorio del lunes" que "quiero entender esto para la planificación estratégica del próximo trimestre".

4. **¿Qué margen de error tolera esta decisión?** No es lo mismo decidir si cambiar el color de un botón en la app (error bajo: si no funciona, lo cambiás de vuelta) que decidir el presupuesto anual de marketing (error alto: si te equivocás, perdiste millones).

**Ejemplo: la gerenta de marketing pide un dashboard**

**La gerenta:** *"Necesito un dashboard de tráfico del sitio web para la reunión del viernes."*

**Analista (respuesta superficial):** *"Ok. ¿Querés que incluya visitas por página, tasa de rebote y tiempo en sitio? Te lo tengo para el jueves."*
→ Produce exactamente lo que le pidieron. El dashboard se presenta. La gerenta dice "gracias, muy lindo". Nadie toma ninguna decisión. El dashboard muere en una carpeta de favoritos que nadie vuelve a abrir.

**Analista (respuesta curiosa):** *"Antes de armarlo, ¿qué decisión querés tomar con ese dashboard?"*

**La gerenta:** *"Quiero saber si la inversión en anuncios de Instagram está generando visitas que valgan la pena."*

**Analista:** *"Entiendo. Y si los datos muestran que Instagram trae muchas visitas pero con alta tasa de rebote y bajo tiempo en el sitio, ¿qué harías?"*

**La gerenta:** *"Recortaría el presupuesto de Instagram y lo movería a Google, que siempre me dio mejor calidad de tráfico."*

Ahora el analista sabe tres cosas que antes no sabía:
1. **No necesita un "dashboard de tráfico" genérico.** Necesita un análisis comparativo de tráfico por fuente, con foco en Instagram vs. Google.
2. **Las métricas clave no son solo volumen de visitas.** Son también calidad: tasa de rebote, tiempo en sitio, páginas por sesión. Porque la decisión depende de calidad, no solo de cantidad.
3. **Hay una decisión concreta y binaria esperando:** mantener o recortar presupuesto de Instagram. El análisis tiene un propósito claro y un dueño que va a actuar.

> **Regla de oro:** si la persona que te pide el análisis no puede articular qué decisión va a tomar con el resultado, el 40% de probabilidad de que el proyecto fracase no es por mala técnica — es porque nunca hubo un problema real que resolver.

---

### Etapa 2: Entender los datos

Una vez que sabés qué pregunta querés responder, hacés el inventario de los datos disponibles. Esta etapa responde: **¿tenemos lo que necesitamos? ¿en qué estado está? ¿qué nos falta?**

**Preguntas clave:**
- ¿De dónde vienen los datos? (base SQL, CSV exportado de un sistema legacy, API de Google Analytics, planilla de Excel que mantiene Juan a mano, datos de un proveedor externo...)
- ¿Qué significa cada columna? ¿Hay un diccionario de datos? Si la columna se llama `status` y tiene valores `A`, `B`, `C`, ¿qué significan? Si no hay documentación, ¿a quién le pregunto?
- ¿Cada cuánto se actualizan? (tiempo real, diario, semanal, manual cuando alguien se acuerda...)
- ¿Qué calidad tienen? ¿Hay nulos? ¿Hay duplicados? ¿Hay valores inconsistentes? (ej. fechas en formato DD/MM/YYYY en algunas filas y MM/DD/YYYY en otras)
- ¿Cuál es la granularidad? (una fila por transacción, por cliente, por día, por producto...)
- ¿Hay datos que necesito y no existen? ¿Puedo conseguirlos? ¿A qué costo?

**Ejemplo: etapa 2 para el análisis de tráfico**

Para responder la pregunta de la gerenta de marketing, necesitás datos de tráfico del sitio web por fuente. Hacés tu inventario:

| Fuente de datos | Qué contiene | Cobertura temporal | Calidad | Limitaciones |
|---|---|---|---|---|
| Google Analytics | Tráfico por fuente, página visitada, tiempo en sitio, tasa de rebote | 24 meses | Buena | No está implementado el tracking de conversiones (no puedo cruzar visita con compra) |
| Meta Ads (Instagram) | Inversión publicitaria, impresiones, clics | 8 meses | Regular | Antes de 8 meses usaban otra herramienta. Los registros históricos de inversión están en una planilla de Excel sin formato consistente |
| CRM | Ventas, clientes | 36 meses | Buena | No se puede cruzar cliente con fuente de tráfico porque no hay tracking de conversiones |

**Hallazgos críticos de esta etapa:**
- Podés medir visitas y calidad de visita (tasa de rebote, tiempo, páginas por sesión), pero **no podés medir ventas atribuibles a cada fuente**. Esto es una limitación importante que vas a tener que comunicar explícitamente.
- Los datos de inversión publicitaria son inconsistentes antes de los últimos 8 meses. Tu análisis va a estar limitado a ese período.

Estos hallazgos no son malas noticias — son **información honesta que define los límites de lo que podés afirmar.** Es mejor decir "no tengo datos de conversiones, así que este análisis mide calidad de tráfico pero no ventas" en la etapa 2, que dejar que la gerenta asuma que Medís ventas y descubrirlo en la reunión del viernes.

> **Principio fundamental:** el 60-80% de tu tiempo en un proyecto de datos va a estar en las etapas 2 y 3 (entender y preparar datos). No es una anomalía ni una señal de que algo está mal. Es la naturaleza del oficio. Mike Driscoll lo resume con humor ácido: *"the first 90% of the work is data preparation — the other 90% is explaining why the data don't support your hypothesis."*

---

### Etapa 3: Preparar los datos

También conocida como *data wrangling*, *data munging* o simplemente "limpieza". Es la etapa donde convertís datos crudos y sucios en un conjunto de datos limpio y estructurado sobre el cual podés hacer análisis confiable.

Incluye:
- **Unir fuentes.** Juntar los datos de Google Analytics con los datos de inversión de Meta Ads en una sola tabla analizable.
- **Eliminar duplicados.** Una misma visita registrada dos veces por un bug de tracking.
- **Tratar valores nulos.** ¿Falta el tiempo en sitio para el 15% de las sesiones? Decidir si las descartás, las imputás con la mediana, o las analizás por separado para ver si el patrón de faltantes es informativo.
- **Corregir tipos de datos.** Fechas almacenadas como texto → convertirlas a `datetime`. Números almacenados como texto con signos de moneda → limpiarlos y convertirlos a `float`.
- **Crear columnas derivadas.** Día de la semana, mes, trimestre, franja horaria, categoría de dispositivo (móvil vs. escritorio).
- **Filtrar outliers obvios.** Sesiones con duración de 0 segundos o 8 horas (probablemente bots o pestañas abandonadas).

**Ejemplo concreto de preparación:**

Tenés dos fuentes:
1. Google Analytics: una fila por sesión, con columnas `fecha`, `fuente`, `sesiones`, `tasa_rebote`, `tiempo_promedio`.
2. Meta Ads: un Excel con columnas `mes`, `inversion_instagram`, `clics_instagram`.

Para unirlas, necesitás que ambas tengan la misma granularidad temporal. Agrupás los datos de Google Analytics por mes (no por día). Convertís el Excel de Meta Ads a un formato consistente (los meses en algunas filas son "Enero", en otras "enero", en otras "01"). Creás una tabla consolidada:

```
mes       | fuente     | sesiones | tasa_rebote | tiempo_promedio | inversion
----------|------------|----------|-------------|-----------------|----------
2025-01   | Instagram  | 45000    | 0.82        | 28              | 8500
2025-01   | Google     | 120000   | 0.44        | 210             | 12000
2025-02   | Instagram  | 52000    | 0.85        | 22              | 9200
2025-02   | Google     | 115000   | 0.45        | 195             | 12000
```

Ahora podés calcular métricas como costo por sesión, sesiones por peso invertido, y comparar tendencias mes a mes.

> La preparación de datos no es "trabajo sucio" ni una pérdida de tiempo. Es la etapa donde **entendés de verdad la forma, los límites y las peculiaridades de tus datos.** No hay atajos: el analista que se saltea la preparación entrega rápido y entrega mal. El que prepara con cuidado entrega más lento pero entrega confianza.

---

### Etapa 4: Analizar (o modelar)

Acá aplicás técnica. Dependiendo de la pregunta, usás:
- **Estadística descriptiva** para resumir y comparar (medias, medianas, distribuciones, percentiles).
- **Visualización** para detectar patrones, outliers y relaciones.
- **Segmentación** para desglosar métricas por categorías relevantes (por fuente de tráfico, por dispositivo, por región, por mes).
- **Correlación básica** para identificar relaciones entre variables.
- **Modelado simple** (regresión, series temporales) si la pregunta es predictiva.

Lo crucial en esta etapa es la **disciplina de iterar.** No hacés un análisis, lo guardás y lo presentás. Hacés un análisis, lo mirás, te hacés preguntas nuevas, volvés a los datos, refinás. El primer resultado rara vez es el definitivo.

**Ejemplo: etapa 4 para el análisis de tráfico**

Tu primera mirada a los datos limpios revela:

- Sesiones desde Instagram: crecieron 42% entre enero y agosto (de 45.000 a 64.000).
- Sesiones desde Google: estables, alrededor de 120.000 por mes.

A simple vista, Instagram parece un éxito. Pero aplicás la curiosidad y segmentás por calidad:

- **Tasa de rebote** de Instagram: 85%. De Google: 45%.
- **Tiempo promedio en sitio** desde Instagram: 22 segundos. Desde Google: 3 minutos y medio.
- **Páginas por sesión** desde Instagram: 1.2. Desde Google: 4.8.

Ahora el panorama cambió completamente. Instagram trae **mucho volumen y poca calidad.** Google trae **volumen estable y calidad alta.**

Pero no te quedás ahí. Profundizás:

- **Dispositivo:** el 92% de las sesiones de Instagram vienen de celular. De Google, solo el 48%.
- **Velocidad de carga:** el sitio en celular tarda en promedio 6.2 segundos en cargar. En escritorio, 1.8 segundos.
- **Hipótesis alternativa:** ¿la tasa de rebote alta de Instagram se debe a que la audiencia no tiene interés... o a que el sitio es lentísimo en celular y la gente se va antes de que cargue?

Esta hipótesis cambia la recomendación. Ya no es "Instagram es mala inversión". Es "antes de juzgar a Instagram, optimicemos la velocidad del sitio en celular y veamos si la métrica de calidad mejora."

> **El valor del analista no está en aplicar técnicas complejas.** Está en hacerse las preguntas correctas sobre los resultados que obtiene. Un analista junior para en la primera conclusión ("Instagram creció 42%"). Un analista senior excava hasta encontrar la historia real ("Instagram creció en volumen pero la calidad es mala, y puede haber una causa técnica que lo explique").

---

### Etapa 5: Evaluar

Antes de presentar conclusiones, revisás tu propio trabajo con ojo crítico. Buscás activamente formas en las que tu análisis podría estar equivocado. Esta es la etapa que separa al analista confiable del que entrega rápido.

**Checklist de evaluación:**

- **¿Las conclusiones se sostienen si cambiás la granularidad?** Si analizaste por mes, ¿se mantiene la conclusión si mirás por semana? ¿O hay un mes atípico que sesgó todo el período?

- **¿Hay explicaciones alternativas para lo que viste?** Si las sesiones de Instagram tienen alta tasa de rebote, ¿es porque la audiencia de Instagram es "de baja calidad" o porque el sitio es lento en celular? ¿O porque la página de destino está mal diseñada para tráfico social? ¿O porque los anuncios de Instagram prometen algo que la página de destino no cumple?

- **¿Qué supuestos hiciste y qué tan sólidos son?** Asumiste que los datos de Google Analytics son completos y precisos. ¿Tenés forma de verificarlo? Asumiste que todas las sesiones de Instagram vienen de los anuncios pagos. ¿Podría haber tráfico orgánico de Instagram mezclado?

- **¿Qué no sabés y qué impacto tendría saberlo en tu recomendación?** No sabés si las visitas de Instagram convierten en ventas (no hay tracking). ¿Qué pasa si Instagram tiene tasa de rebote alta pero los pocos que se quedan compran el triple que los de Google?

- **¿La magnitud del efecto justifica la acción?** Encontraste que el tiempo de carga en celular es 3.4 veces más lento que en escritorio. ¿Una mejora de velocidad de 6.2 a 4 segundos movería la aguja de la tasa de rebote? ¿O necesitás bajar de 2 segundos como recomienda Google?

**Ejemplo de evaluación en acción:**

Tu análisis inicial sugiere que Instagram tiene ROI bajo. Pero en la etapa de evaluación, detectás:

- **Las sesiones de Instagram crecieron 42%... pero el 70% de ese crecimiento ocurrió entre enero y marzo.** De abril a agosto, el crecimiento fue solo del 8%. La tendencia se está aplanando. Si mirás solo el acumulado de 8 meses, la conclusión es engañosa.

- **El tiempo de carga en celular empeoró en mayo** (pasó de 4.1 a 6.2 segundos) por un cambio en el CDN. La tasa de rebote de Instagram en celular antes de mayo era 72% — todavía más alta que Google, pero no 85%. El problema se agravó por un factor técnico ajeno a la calidad del tráfico.

Con estos hallazgos, tu recomendación ya no puede ser "cortar Instagram". Tiene que ser: "corregir el problema técnico del CDN, esperar 30 días, y reevaluar las métricas de calidad del tráfico de Instagram antes de tomar una decisión de presupuesto."

---

### Etapa 6: Comunicar (o desplegar)

El producto final de un proyecto analítico no es un gráfico, una tabla ni un notebook de Jupyter. Es **una recomendación clara, respaldada por evidencia, comunicada de forma que la audiencia entienda y actúe.**

Provost & Fawcett enfatizan que la evaluación y la comunicación no son formalidades al final del proceso — son partes integrales del pensamiento data-analítico. Si tu análisis es técnicamente impecable pero fallás en comunicarlo, el proyecto fracasó.

**Estructura recomendada para presentar hallazgos:**

```
1. Esto es lo que miramos      → Contexto breve (1-2 frases)
2. Esto es lo que encontramos   → No más de 3 hallazgos principales
3. Esto es lo que significa     → Interpretación en lenguaje de negocio
4. Esto es lo que sugiero hacer → Recomendación concreta y accionable
5. Esto es lo que no sabemos    → Limitaciones honestas
```

**Ejemplo: presentación final a la gerenta de marketing**

> *"Miráramos el tráfico de los últimos 8 meses desde Instagram y Google para evaluar si la inversión en Instagram está generando resultados de calidad. Tres hallazgos:*
>
> *1. Instagram creció 42% en volumen de sesiones, pero la calidad es consistentemente inferior a Google: 85% de tasa de rebote vs. 45%, y 22 segundos de tiempo promedio vs. 3.5 minutos.*
>
> *2. Sin embargo, detectamos que parte del problema puede ser técnico y no de audiencia. El 92% de las sesiones de Instagram vienen de celular, y en mayo la velocidad de carga en celular se duplicó por un cambio en el CDN. Antes de ese cambio, la tasa de rebote en celular era del 72%, no del 85%.*
>
> *3. El crecimiento de Instagram se está desacelerando: el 70% del aumento de sesiones ocurrió en los primeros 3 meses del período.*
>
> *Mi recomendación:*
> - *Primero, corregir el problema del CDN y optimizar la velocidad del sitio en celular (target: menos de 3 segundos de carga).*
> - *Esperar 30 días post-corrección y medir nuevamente las métricas de calidad del tráfico de Instagram.*
> - *Si después de la optimización técnica la tasa de rebote sigue por encima del 75%, recién entonces recortar presupuesto de Instagram y redirigirlo a Google.*
>
> *Lo que no sabemos: no tenemos tracking de conversiones, así que este análisis mide visitas y engagement, no ventas directas atribuibles a cada fuente. Recomiendo implementar el tracking de conversiones como prioridad para la próxima iteración de este análisis."*

Notá la estructura:
- **No empieza con metodología** ("apliqué un análisis de varianza..."). Empieza con contexto de negocio.
- **No lista 15 hallazgos.** Elige tres. El cerebro humano retiene tres cosas. Si tenés más de tres hallazgos, priorizá.
- **La recomendación es específica y tiene un criterio de éxito.** No es "mejoremos el sitio". Es "bajemos el tiempo de carga a menos de 3 segundos, midamos 30 días, y si la tasa de rebote no baja del 75%, movemos presupuesto".
- **Las limitaciones son explícitas.** No oculta lo que no sabe. Lo pone sobre la mesa para que la gerenta decida con información completa.

---

## Descomponer problemas: la habilidad más subestimada

Provost & Fawcett dedican buena parte del capítulo 2 a establecer que **una habilidad crítica en data science es la capacidad de descomponer un problema de negocio en subtareas que correspondan a tareas analíticas conocidas.** Esto aplica igual para el analista de datos.

Cuando alguien te dice "queremos reducir la cancelación de clientes", eso no es una tarea analítica — es un problema de negocio. Tu trabajo es descomponerlo en piezas abordables:

**Problema de negocio:** Reducir la cancelación de clientes (churn).

**Descomposición en subtareas analíticas:**
1. **Describir** la situación actual: ¿cuál es la tasa de cancelación mensual? ¿cómo evolucionó en los últimos 12 meses? (→ estadística descriptiva, series temporales)
2. **Segmentar** la cancelación: ¿varía por tipo de plan, antigüedad del cliente, canal de adquisición, región? (→ SQL con GROUP BY, tablas dinámicas)
3. **Identificar señales** de riesgo: ¿qué comportamientos diferencian a los clientes que cancelan de los que se quedan? (→ comparación de medias, visualización)
4. **Cuantificar el impacto:** ¿cuánto vale en ingresos perdidos cada punto porcentual de cancelación? (→ cálculo simple de LTV)
5. **Priorizar intervenciones:** ¿sobre qué segmento de clientes el retorno de una acción de retención es mayor? (→ matriz de valor vs. riesgo)

Cada subtarea es abordable con herramientas que conocés (o vas a conocer en este curso). El problema gigante e informe se vuelve una secuencia de preguntas concretas que podés responder.

---

## Tres tipos de preguntas analíticas

No todas las preguntas de negocio se responden con la misma herramienta mental. Conviene clasificarlas desde el principio para elegir bien el enfoque y no prometer más de lo que los datos pueden dar.

| Tipo | Pregunta que responde | Técnicas principales | Ejemplo de negocio |
|---|---|---|---|
| **Descriptiva** | ¿Qué pasó? | Estadística descriptiva, dashboards, visualización, agregaciones SQL | ¿Cuántas órdenes se cancelaron el mes pasado? ¿En qué categorías? ¿En qué regiones? ¿Cuál fue el ticket promedio? |
| **Diagnóstica** | ¿Por qué pasó? | Segmentación, cruce de variables, comparación de grupos, correlación, drill-down | ¿La cancelación de órdenes está relacionada con el tiempo de entrega, la categoría del producto, o la región del cliente? |
| **Predictiva** | ¿Qué va a pasar? | Regresión, series temporales, pronóstico simple, modelos de propensión | Si mantenemos la tendencia actual, ¿cuántas órdenes cancelaremos el próximo trimestre? ¿Qué clientes tienen mayor probabilidad de cancelar? |

Algunas precisiones importantes:

- **Descriptiva y diagnóstica no son secuenciales sino iterativas.** Empezás describiendo ("las cancelaciones subieron 3 puntos"), eso te lleva a diagnosticar ("¿por qué?"), el diagnóstico te hace describir algo más fino ("¿en qué segmentos?"), y así sucesivamente.

- **No necesitás machine learning para diagnóstico.** Segmentar por categoría, comparar tasas entre grupos, calcular correlaciones simples — todo eso es diagnóstico con herramientas de analista, no de científico de datos.

- **La mayoría de las decisiones de negocio se toman con descriptiva + diagnóstica.** "¿Por qué los clientes se van?" es más importante y más accionable que "¿cuántos clientes se van a ir el mes que viene?" Si respondés bien la primera, la segunda pierde relevancia.

- **Este curso se enfoca en preguntas descriptivas** (Módulos 2, 3, 5, 11) **y diagnósticas** (Módulos 4, 6, 7, 8). Las predictivas se tocan en el Módulo 9 (series temporales y pronóstico simple), siempre sin machine learning complejo.

---

## El producto de un proyecto analítico

El resultado de tu trabajo puede tomar distintas formas. Cuanto más cerca esté de una decisión concreta, más valor generaste.

| Producto | Audiencia típica | Cuándo se usa | Ejemplo |
|---|---|---|---|
| **Reporte** | Gerencia, stakeholders | Monitoreo periódico de métricas | Reporte mensual de ventas por región y categoría |
| **Dashboard** | Operaciones, gerencia | Monitoreo frecuente o en tiempo real | Dashboard de KPIs de marketing actualizado diariamente |
| **Análisis ad hoc** | Decisor específico | Pregunta puntual que requiere respuesta una sola vez | "¿Por qué cayó la retención en Q2?" → análisis único con recomendación |
| **Recomendación** | Decisor con autoridad | Cuando hay una decisión importante que tomar | "Basado en el análisis de rentabilidad por segmento, recomiendo enfocar la fuerza de ventas en clientes del segmento A" |
| **Decisión automática** | Sistema / proceso | Cuando la misma decisión se toma repetidamente a escala | Modelo de scoring que asigna automáticamente leads a vendedores según probabilidad de cierre |

No todos los proyectos terminan en una decisión. Pero todos deberían apuntar lo más cerca posible. Si cada uno de tus proyectos termina en un PDF que nadie leyó, el problema puede ser el formato... o puede ser que nunca hubo una pregunta real detrás del pedido.

> **La diferencia entre un analista junior y uno senior no es el dominio técnico.** Es la capacidad de transformar "me pidieron un reporte de X" en "necesitan decidir Y, y yo voy a darles la evidencia para que decidan bien."

---

## Resumen

- El **ciclo de vida** de un proyecto analítico tiene seis etapas: entender el negocio, entender los datos, prepararlos, analizar/modelar, evaluar y comunicar. No es lineal — vas a ir y volver constantemente entre etapas, y eso es normal y esperable.
- La etapa de **entender el negocio** (Etapa 1) es la más importante y la que más se saltea. Sin una decisión esperando del otro lado, el análisis es decoración. Las cuatro preguntas clave — cuál es la decisión, qué harías si los datos confirman o contradicen tu hipótesis, cuándo necesitás la respuesta, qué margen de error tolerás — separan un pedido vago de un proyecto bien definido.
- La **preparación de datos** (Etapa 3) consume típicamente entre el 60% y el 80% del tiempo total. No es una anomalía: es la naturaleza del oficio.
- **Evaluar** (Etapa 5) es buscar activamente formas en que tu análisis podría estar equivocado antes de presentarlo. Buscar explicaciones alternativas, testear la robustez de las conclusiones cambiando la granularidad, explicitar lo que no sabés.
- **Comunicar** (Etapa 6) con estructura clara: contexto → hallazgos → interpretación → recomendación → limitaciones. La audiencia no quiere saber cómo llegaste al resultado — quiere saber qué significa y qué debería hacer al respecto.
- Las preguntas analíticas son **descriptivas** (¿qué pasó?), **diagnósticas** (¿por qué pasó?) y **predictivas** (¿qué va a pasar?). El curso se enfoca en las dos primeras, que cubren la gran mayoría de necesidades de negocio.
- **Descomponer** un problema grande en subtareas abordables es la habilidad más subestimada y más valiosa del analista.
- El **producto** de tu trabajo puede ser un reporte, un dashboard, un análisis ad hoc, una recomendación o una decisión automática. Cuanto más cerca de la decisión, más valor generaste.

---

Con esto terminamos el Módulo 1. Pasaste de "¿qué hace un analista?" a "¿cómo piensa un analista?". En el Módulo 2 vas a poner manos a la obra con estadística descriptiva: cómo resumir un dataset con números y gráficos para empezar a responder esas preguntas de negocio que aprendiste a formular.

Ahora, a resolver el test de autoevaluación para verificar que los conceptos quedaron firmes.

---

⬅ [Anterior: 1.3 La analítica como ventaja competitiva](03-la-analitica-como-ventaja-competitiva.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

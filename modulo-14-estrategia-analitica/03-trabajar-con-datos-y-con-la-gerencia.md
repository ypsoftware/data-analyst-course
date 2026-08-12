# 14.3: Trabajar con datos y con la gerencia

Saber estadística, SQL y visualización es necesario. Pero no alcanza. La mitad del trabajo del analista es **técnico**; la otra mitad es **humano**. Si producís el mejor análisis del mundo y nadie lo lee, o lo leen pero no lo entienden, o lo entienden pero no actúan, tu trabajo fue en vano.

Esta sección trata sobre esa mitad humana: cómo colaborar con el negocio, cómo presentar hallazgos a la gerencia, cómo generar confianza y cómo crear una cultura donde los datos efectivamente impulsen decisiones.

> ⬅ [Anterior: 14.2 Etapas de madurez analítica](02-etapas-de-madurez-analitica.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.4 Arquitectura de datos y big data (panorama)](04-arquitectura-de-datos-y-big-data-panorama.md)

---

## Los tres grupos humanos que importan

Davenport identifica tres grupos de personas cuyo perfil analítico determina el éxito o fracaso de cualquier iniciativa:

| Grupo | Quiénes son | Qué necesitan |
|---|---|---|
| **Alta dirección** | CEO, VP, directores | Entender el *valor* de la analítica, no los detalles técnicos. Pedir evidencia, no opiniones. |
| **Profesionales analíticos** | Analistas, data scientists | Habilidades cuantitativas sólidas + capacidad de comunicar al negocio. |
| **Analistas aficionados** (*amateurs*) | Gerentes de línea, supervisores, personal operativo | Saber interpretar resultados, hacer preguntas, tomar decisiones basadas en datos. |

El analista que sos (o estás formándote para ser) está en el grupo del medio. Tu trabajo no es solo producir números: es hacer de **traductor** entre los datos y los que deciden.

> **Ejemplo concreto:** En un banco grande de Nueva York, un equipo de analistas hizo un estudio impecable de rentabilidad de sucursales: identificaron costos basados en actividad, asignaron gastos generales, proyectaron tendencias. Produjeron una lista ordenada de todas las sucursales, con una línea roja nítida que separaba las rentables de las que debían cerrar. ¿El resultado? **Cero sucursales cerradas.** El ejecutivo de banca retail que había pedido el estudio solo "tenía curiosidad" por el tema de rentabilidad. Apenas conocía a los analistas. Sabía que cerrar la sucursal de Brooklyn donde creció el presidente del condado era políticamente inviable. La relación de confianza entre analista y tomador de decisiones simplemente no existía. Los analistas no preguntaron lo correcto, y el ejecutivo no les dio el contexto necesario.

## La cultura de experimentación e hipótesis

Pensá en la diferencia entre estas dos formas de trabajar:

**Forma A (sin cultura analítica):**
> Gerente: "Necesito un reporte de ventas del último trimestre."
> Analista: *Genera el reporte.*
> Gerente: "Gracias." *Lo guarda en una carpeta. Nunca se discute.*

**Forma B (con cultura analítica):**
> Gerente: "Tengo la hipótesis de que los clientes del segmento PYME están comprando menos porque nuestro tiempo de entrega aumentó. ¿Podés chequear si hay correlación entre tiempo de entrega y tasa de recompra en ese segmento?"
> Analista: *Analiza los datos, encuentra que la correlación existe pero solo en la zona metropolitana, no en el interior. Lo presenta.*
> Gerente: "Interesante. Entonces el problema no es logístico en general, es específico de los centros de distribución urbanos. Vamos a hacer un piloto con entregas exprés en capital y medimos."

La diferencia es abismal. En la forma B, el gerente **formula una hipótesis antes de pedir datos**. El analista **no solo responde, sino que refina la pregunta**. Y el resultado **provoca una decisión y una acción**.

> **Ejemplo concreto de cultura de hipótesis:** Gary Loveman en Caesars institucionalizó esto. Cada iniciativa de marketing —un descuento en habitaciones, una oferta de buffet gratis, una invitación a un torneo de póker— se probaba contra un grupo de control. Los empleados sabían que si proponían algo sin datos que lo respaldaran, Loveman preguntaría: "¿Pensamos o sabemos?" (*Do we think, or do we know?*). Llegó a decir que en Caesars te podían despedir por tres cosas: acoso, robo... y no tener grupo de control en tus experimentos.

La cultura de hipótesis no requiere un PhD en estadística. Requiere un hábito mental: antes de correr una consulta SQL o abrir un Jupyter Notebook, preguntate **"¿qué espero encontrar y por qué?"**. Escribí la hipótesis. Después dejá que los datos la confirmen o la refuten. Eso es pensar analíticamente.

## Traducción: el analista como puente

El analista no trabaja aislado en una torre de marfil. Su valor está en traducir entre dos mundos que hablan idiomas distintos:

| El mundo de los datos | El mundo del negocio |
|---|---|
| "El p-valor de la prueba t bilateral fue 0.03" | "Hay 97% de probabilidad de que el cambio no sea por azar" |
| "El RMSE del modelo es 12.4" | "Nuestro pronóstico de ventas mensuales se equivoca en promedio por $12,400" |
| "El coeficiente de correlación de Pearson es -0.67" | "Cuando X sube, Y tiende a bajar. La relación es fuerte." |

El buen analista no solo sabe calcular el p-valor; sabe explicarle a un gerente **qué significa para su decisión**.

Provost y Fawcett lo dicen claro: "Los gerentes no necesitan ser data scientists. Pero necesitan entender los principios fundamentales lo suficiente para imaginar oportunidades, asignar recursos y hacer preguntas que mantengan al equipo en el camino correcto." La contraparte es igual de cierta: los data scientists necesitan entender el negocio lo suficiente para no perderse en detalles técnicos que a nadie le importan.

> **Ejemplo concreto:** En una aseguradora grande, el CFO tomó la responsabilidad de analítica de control de costos, pero también monitoreaba iniciativas en reclamos, actuaría y marketing. Su rol no era hacer los modelos él mismo, sino asegurarse de que el balance entre pensamiento intuitivo y analítico fuera el correcto. Cuando un equipo de marketing proponía una campaña "porque sí", él preguntaba: "¿Qué datos tenemos de campañas similares? ¿Qué segmento respondió mejor? ¿Cuál fue el ROI?". No era el analista; era el traductor que forzaba a todos a pensar con datos.

## Cómo presentar hallazgos a la gerencia

Este es probablemente el skill más subestimado del analista. Podés tener el modelo más sofisticado del mundo; si no sabés presentarlo, no existe.

### Lo que la gerencia pregunta (explícita o implícitamente)

Cuando presentás un análisis a un director o VP, estas son las preguntas que tienen en la cabeza, aunque no las digan en voz alta:

1. **"¿Y esto qué significa para mí?"** — No les importa tu metodología. Quieren saber qué decisión deberían tomar distinta a partir de hoy.
2. **"¿Qué tan seguro estás?"** — No necesitan intervalos de confianza al 99%. Pero sí necesitan saber si tu hallazgo es sólido o especulativo.
3. **"¿Cuánto nos cuesta ignorar esto?"** — Traducí el hallazgo a plata. Si detectaste que el churn rate subió 2 puntos, calculá cuánto ingreso futuro se pierde si no se actúa.
4. **"¿Qué hacemos ahora?"** — Nunca termines una presentación sin una recomendación accionable. "Los datos muestran X, por lo tanto recomiendo Y."

### Lo que la gerencia teme

- **Ser enterrada en datos:** Si tu presentación tiene 45 slides con tablas de 12 columnas, perdiste a tu audiencia en el slide 3.
- **Perder el control:** Si tu análisis dice algo que contradice la intuición del gerente, él siente que pierde autoridad. Tu trabajo es mostrar que los datos *complementan* su intuición, no la reemplazan.
- **Quedar expuesto:** Si tus números van a circular hacia arriba (al CEO, al directorio), el gerente necesita estar seguro de que son defendibles. Anticipá las preguntas difíciles y prepará las respuestas juntos.

### La regla de los 3 minutos

Knaflic (que vas a ver en detalle en los módulos de visualización) propone una disciplina brutal: **si no podés resumir tu hallazgo en 3 minutos, no lo entendiste lo suficiente**. Antes de preparar cualquier presentación, escribí en una frase cuál es tu "big idea":

- Mal: "Análisis de ventas Q3 2025" (título descriptivo, no declarativo).
- Bien: "Las ventas cayeron en Q3 porque perdimos dos clientes grandes. Si no los reemplazamos, el año cierra 8% abajo del objetivo."

La big idea va al principio, no al final. La audiencia ejecutiva no tiene paciencia para el suspenso narrativo.

### El framework de la recomendación

Provost y Fawcett proponen estructurar cada hallazgo con el **marco de valor esperado** (*expected value framework*):

1. **Problema de negocio:** ¿Qué decisión hay que tomar?
2. **Alternativas:** ¿Cuáles son las opciones? (incluyendo "no hacer nada").
3. **Costos y beneficios de cada alternativa:** Traducidos a plata o a la métrica que le importe al negocio.
4. **Incertidumbre:** ¿Qué tan seguros estamos de estos números? ¿Qué podría salir mal?
5. **Recomendación:** Dados los datos disponibles, ¿qué curso de acción maximiza el valor esperado?

> **Ejemplo concreto:** Un analista de una empresa de telecomunicaciones detectó que los clientes que llamaban al call center más de 3 veces en un mes tenían 40% de probabilidad de darse de baja en los siguientes 60 días. En lugar de decir "el modelo de churn tiene un AUC de 0.82", presentó:
>
> 1. **Problema:** 15% de nuestros clientes se dan de baja cada año. Eso son $45M en ingresos perdidos.
> 2. **Alternativa A (no hacer nada):** $45M de pérdida anual.
> 3. **Alternativa B (programa de retención proactiva):** Si llamamos a los clientes que el modelo marca como "en riesgo" (umbral: 3+ llamadas al call center en un mes) y les ofrecemos un descuento del 10% por 6 meses, estimamos retener al 30% de ellos.
>    - Costo del programa: $2M en llamadas + $5M en descuentos = $7M.
>    - Beneficio: $45M × 30% = $13.5M retenidos.
>    - **Beneficio neto estimado: $6.5M.**
> 4. **Incertidumbre:** El modelo se entrenó con datos de 2023-2024. Si el comportamiento de los clientes cambió post-pandemia, la tasa de retención real podría ser menor.
> 5. **Recomendación:** Implementar un piloto de 3 meses con 5,000 clientes del segmento residencial. Si la tasa de retención real supera el 20%, expandir al resto.

Notá la diferencia: no se habló de algoritmos, hiperparámetros ni curvas ROC. Se habló de plata, riesgo y decisión.

## La confianza entre analista y decisor

El jefe de un grupo de analítica lo resumió así: **"Nosotros no vendemos analítica; vendemos confianza."**

La confianza no se construye con un solo proyecto impecable. Se construye con consistencia:

- **Entregar a tiempo.** Si prometiste el análisis para el jueves, entregalo el miércoles.
- **Ser transparente sobre las limitaciones.** Si los datos tienen problemas de calidad, decilo. Si el modelo asume linealidad y eso es debatible, mencioná las alternativas. Un analista que esconde las debilidades de su análisis pierde credibilidad para siempre apenas lo descubren.
- **Empezar con preguntas, no con respuestas.** Antes de correr una regresión, sentate con el gerente y preguntale: "¿Qué decisión estás tratando de tomar? ¿Qué datos ya miraste? ¿Qué te gustaría que fuera verdad pero no sabés si lo es?".
- **Hablar el idioma del otro.** Si estás con el equipo de marketing, usá términos como "tasa de conversión", "CAC", "ROAS". Si estás con finanzas, usá "margen", "EBITDA", "ROI". No es condescendencia: es comunicación efectiva.

## Cuando la gerencia no quiere saber nada con datos

A veces hacés todo bien —el análisis es sólido, la presentación es clara, la recomendación es accionable— y aún así no pasa nada. La gerencia ignora los datos y decide por intuición. ¿Qué hacés?

Davenport ofrece tres estrategias para estimular la demanda de analítica en entornos hostiles:

1. **Empezá por donde hay dolor.** Buscá un gerente que esté perdiendo plata, clientes o tiempo, y que esté frustrado con su situación actual. Ofrecele datos para resolver *ese* problema específico. No intentes vender "cultura analítica" como concepto abstracto; vendé soluciones a dolores concretos.

2. **Hacé que los datos sean inevitables.** En Verizon, el CIO puso métricas de desempeño en las pantallas de todas las PCs de la empresa, rotando cada 15 segundos. Nadie te preguntaba si querías ver datos; los datos estaban ahí. En una escala más modesta, si cada reunión semanal empieza con un dashboard de 3 KPIs proyectado en la pared, la gente se acostumbra a mirar números antes de opinar.

3. **Celebrá las victorias chicas.** Cuando un proyecto de etapa 2 (recordá la sección anterior) produce un resultado medible —aunque sea chico—, documentalo y compartilo. "El equipo de marketing ahorró $50,000 redirigiendo la pauta al canal que el análisis mostró que tenía mejor ROAS." Las victorias chicas construyen el caso para victorias más grandes.

> **Ejemplo concreto:** En una farmacéutica, los ejecutivos de IT notaron que un gerente de marketing se había entusiasmado con una herramienta que mostraba datos de ventas en un mapa interactivo. La herramienta era técnicamente simple —lo interesante era que el gerente *la usaba* y tomaba decisiones basado en ella. IT decidió no empujar una plataforma corporativa gigante; en cambio, empezó a ofrecerle más capacidades similares a ese gerente específico, cultivando su interés. La demanda orgánica de un usuario real vale más que cualquier decreto de arriba.

## Resumen: el perfil del analista que la gerencia valora

Para cerrar, el analista ideal desde la perspectiva de la gerencia:

1. **Entiende el negocio** tanto como entiende los datos.
2. **Hace preguntas** antes de correr análisis.
3. **Traduce estadística a decisiones**: cada hallazgo viene con una recomendación.
4. **Habla en plata**: traduce sus hallazgos a impacto financiero.
5. **Es transparente** sobre lo que los datos pueden y no pueden decir.
6. **Cumple sus plazos** y no promete lo que no puede entregar.
7. **No se enamora de sus modelos**: si los datos contradicen su hipótesis, la cambia sin drama.

Si cultivás estas siete habilidades, no solo vas a ser un buen analista técnico. Vas a ser el analista al que los gerentes invitan a la reunión importante, no el que se queda en su escritorio esperando que le pidan un reporte. Y esa es, en definitiva, la diferencia entre hacer análisis y tener impacto.

---

⬅ [Anterior: 14.2 Etapas de madurez analítica](02-etapas-de-madurez-analitica.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.4 Arquitectura de datos y big data (panorama)](04-arquitectura-de-datos-y-big-data-panorama.md)

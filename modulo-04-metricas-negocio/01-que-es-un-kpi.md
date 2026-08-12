# 4.1: Qué es un KPI

Hasta ahora aprendiste a describir datos con estadística (Módulo 2) y a detectar cuándo una estadística te está mintiendo (Módulo 3). Pero hay una pregunta que todavía no respondimos: **¿qué datos deberías estar mirando?**

Podés calcular la media, la mediana y la desviación estándar de cualquier columna de un dataset. Pero si elegiste la columna equivocada, tu análisis impecable no le sirve a nadie. Este módulo existe para que eso no te pase.

> ▶ [Siguiente: 4.2 Métricas por área funcional](02-metricas-por-area-funcional.md)

---

## El problema de medir sin criterio

Imaginá que trabajás en una empresa de software. El gerente te pide "un análisis de los datos". Abrís la base de datos, calculás promedios de todo y preparás un informe de 40 páginas.

Una semana después, el gerente te pregunta: "¿y esto qué significa para el negocio?". Silencio.

El error no fue técnico — fue de **foco**. Mediste lo que tenías disponible, no lo que importaba. Como dice Davenport, las empresas que compiten con analítica no miden "todo lo que se puede medir": miden lo que está directamente conectado con su **capacidad distintiva**, aquello que las diferencia de sus competidores.

> **Ejemplo:** Capital One no mide "cantidad de clientes nuevos" como métrica estrella. Mide la **rentabilidad esperada de cada cliente individual**, porque su ventaja competitiva es saber exactamente cuánto vale cada persona para el negocio y tratarla de forma distinta según ese valor. Si Capital One midiera solo "clientes nuevos", estaría optimizando volumen sin controlar calidad — y en crédito, volumen sin control de riesgo es una receta para la quiebra.

---

## KPI: la métrica que importa

Un **KPI** (*Key Performance Indicator*, o indicador clave de desempeño) es una métrica que mide qué tan bien estás logrando un objetivo de negocio. La palabra clave es **key**: no toda métrica es un KPI. El KPI es la métrica por la que apostás.

| Concepto | Definición | Ejemplo |
|---|---|---|
| **Métrica** | Cualquier número que podés medir | Visitas al sitio web, seguidores en Instagram, cantidad de empleados |
| **KPI** | Una métrica directamente atada a un objetivo estratégico | Tasa de conversión de visitante a cliente, ingreso recurrente mensual (MRR), tasa de retención de clientes |

> **Ejemplo concreto:** supongamos que manejás un e-commerce. "Cantidad de me gusta en Facebook" es una métrica. "Porcentaje de visitantes que completan una compra" es un KPI. Si los me gusta suben pero las ventas no, ¿de qué te sirvieron los me gusta? El KPI te ancla a lo que realmente importa: el resultado de negocio.

### ¿Por qué necesitás KPIs?

Sin KPIs, navegás sin brújula. Cada área de la empresa puede tener sus propias métricas, y sin una prioridad clara se genera ruido. Los KPIs te permiten:

1. **Alinear al equipo** alrededor de lo que importa. Si todos saben que el KPI principal es "tasa de retención mensual", marketing no va a gastar todo el presupuesto en adquirir clientes que se van al mes siguiente.
2. **Detectar problemas temprano.** Si el KPI de "tasa de defectos en producción" sube de 0,5 % a 1,2 %, hay que actuar antes de que los clientes reclamen.
3. **Evaluar si una iniciativa funcionó.** Lanzaste un nuevo plan de fidelización. ¿Subió el KPI de retención? Si no, el plan no funcionó. Simple.
4. **Tomar decisiones con evidencia, no con intuición.** Como vimos en Provost capítulo 1, las empresas que basan sus decisiones en datos (data-driven decision-making) son sistemáticamente más productivas que las que deciden por instinto.

---

## Criterios SMART para un buen KPI

No cualquier número merece ser KPI. Un KPI mal definido es peor que no tener ninguno, porque te da la ilusión de que estás midiendo algo útil. Los buenos KPIs cumplen cinco criterios, resumidos en la sigla **SMART**:

| Letra | Significado | Qué implica | Mal ejemplo | Buen ejemplo |
|---|---|---|---|---|
| **S** | Específico (*Specific*) | Concreto, sin ambigüedad. Todos entienden lo mismo. | "Mejorar la satisfacción del cliente" | "Aumentar el Net Promoter Score (NPS) de 35 a 50" |
| **M** | Medible (*Measurable*) | Cuantificable con datos reales, no con percepciones. | "Ser más innovadores" | "Lanzar 4 funcionalidades nuevas por trimestre" |
| **A** | Alcanzable (*Achievable*) | Ambicioso pero posible con los recursos disponibles. | "Cero quejas de clientes" (imposible) | "Reducir quejas en un 20 % respecto al trimestre anterior" |
| **R** | Relevante (*Relevant*) | Conectado con un objetivo estratégico del negocio. | "Aumentar seguidores en TikTok" en una empresa que vende a otras empresas (B2B) | "Aumentar la tasa de conversión de leads calificados" |
| **T** | Con plazo (*Time-bound*) | Tiene una fecha límite. Sin plazo, no hay urgencia ni accountability. | "Aumentar las ventas" | "Aumentar las ventas un 15 % para el cierre del Q4" |

> **Ejemplo completo:** un KPI SMART para un equipo de atención al cliente podría ser: *"Reducir el tiempo promedio de resolución de tickets de 4,2 horas a 3 horas para el 31 de diciembre de este año."* Es específico (tiempo de resolución), medible (el sistema de tickets lo registra), alcanzable (una mejora de 1,2 horas con mejor capacitación es realista), relevante (clientes más contentos = menos churn), y con plazo (31 de diciembre).

---

## KPIs adelantados vs. rezagados (*leading* vs. *lagging*)

No todos los KPIs miran en la misma dirección temporal. Esta distinción es fundamental para entender cómo actuar:

| Tipo | Mira hacia... | Pregunta que responde | Ejemplos |
|---|---|---|---|
| **Lagging** (rezagado) | El pasado | ¿Qué pasó? | Ingresos del trimestre, cantidad de clientes perdidos, ganancia neta |
| **Leading** (adelantado) | El futuro | ¿Qué va a pasar? | Horas de capacitación por empleado, cantidad de reuniones con clientes nuevos, bugs reportados en testing |

Los KPIs lagging son los que todo el mundo mira: el resultado final. Son importantes, pero cuando los ves, **ya es tarde para cambiar el resultado de ese período**. Si en enero ves que los ingresos de diciembre cayeron, no podés viajar al pasado a arreglarlo.

Los KPIs leading son más difíciles de definir, pero mucho más útiles para la acción diaria. Te permiten corregir el rumbo antes de que el resultado final se vea afectado.

> **Ejemplo concreto — panadería:** tu KPI lagging es "ganancia mensual". Tus KPIs leading podrían ser "clientes que entran al local por día", "ticket promedio por compra" y "porcentaje de productos que se vencen sin vender". Si ves que esta semana entran menos clientes que la semana pasada (leading), podés reaccionar con una promoción. Si esperás a fin de mes a ver la ganancia (lagging), ya perdiste tres semanas de ventas.

> **Ejemplo concreto — equipo de desarrollo de software:** tu KPI lagging es "funcionalidades entregadas en el trimestre". Un KPI leading sería "horas dedicadas a escribir tests automatizados esta semana". Si esta semana los tests bajan, es probable que en unas semanas aparezcan bugs, que van a retrasar las funcionalidades. Actuás sobre el leading para proteger el lagging.

### La relación entre ambos

La lógica es: **los KPIs leading predicen los KPIs lagging**. Si identificás bien la cadena causal, podés gestionar proactivamente. Pero ojo: correlación no es causalidad. El hecho de que dos métricas se muevan juntas no significa que una cause la otra (esto lo profundizamos en el Módulo 8 sobre correlación y regresión).

> **Contraejemplo — el leading que no predecía nada:** una inmobiliaria empezó a medir "cantidad de publicaciones nuevas en el sitio por semana" como KPI leading de "cierres de venta del mes" (su lagging). Durante seis meses, ambas métricas subían juntas, así que el equipo asumió que publicar más generaba más cierres y presionó a los agentes para subir el doble de propiedades. Los cierres no se movieron. ¿Qué pasó? Las dos métricas subían juntas porque ambas dependían de una tercera variable: la temporada alta del mercado inmobiliario (marzo–junio). Publicar más no causaba nada; solo reflejaba que había más actividad general. Un leading mal elegido —que solo correlaciona por una causa común— te hace optimizar la palanca equivocada.

---

## Métricas de vanidad vs. métricas accionables

Esta es probablemente la distinción más importante de toda la sección, y una de las trampas más comunes incluso entre analistas con experiencia.

| Tipo | Definición | Característica principal | Ejemplos típicos |
|---|---|---|---|
| **Métrica de vanidad** | Crece todo el tiempo pero no te ayuda a tomar ninguna decisión | Te hace sentir bien pero no te dice qué hacer distinto mañana | Páginas vistas, seguidores, descargas, "usuarios registrados", tiempo en sitio |
| **Métrica accionable** | Su movimiento te indica una acción concreta que tomar | Cambia tu comportamiento. Si sube, hacés A. Si baja, hacés B. | Tasa de conversión, tasa de abandono de carrito, churn rate, costo por lead calificado |

### Anatomía de una métrica de vanidad

Una métrica de vanidad típicamente cumple tres condiciones:

1. **Siempre sube** (o casi siempre), porque el denominador es acumulativo. "Usuarios registrados totales" nunca baja — incluso si todos los usuarios activos se fueron, los registrados totales siguen siendo los mismos.
2. **No está atada a un resultado de negocio.** "Páginas vistas" — ¿y eso qué significa para los ingresos? Nada, por sí solo.
3. **No sugiere una acción.** Si las páginas vistas bajan un 10 %, ¿qué hacés? ¿Publicás más contenido? ¿Cambiás el diseño? No hay una respuesta clara.

> **Ejemplo:** un community manager reporta: "¡Este mes llegamos a 50.000 seguidores en Instagram!". Gran número. Pero preguntale: ¿cuántos de esos seguidores compraron algo? ¿Cuántos entraron al sitio? ¿Aumentaron las ventas desde que empezó la campaña? Si no hay vínculo entre seguidores y negocio, es una métrica de vanidad.

### Cómo convertir una métrica de vanidad en accionable

La clave es **atarla a una decisión y medirla como tasa, no como total acumulado**:

| Métrica de vanidad | Versión accionable | Por qué cambia |
|---|---|---|
| Usuarios registrados | Usuarios activos semanales / usuarios registrados totales | Una tasa que puede subir o bajar. Si baja, tu producto no retiene. |
| Descargas de la app | Usuarios que abren la app al menos 3 veces en la primera semana | Mide compromiso real, no solo instalación. |
| Páginas vistas | Páginas vistas por sesión en usuarios que no compraron | Segmentás el tráfico que importa. Si baja, tal vez los que no compran están encontrando lo que buscan. |
| Seguidores en redes | Tráfico al sitio desde redes sociales / total de seguidores | Mide si tu audiencia realmente actúa, no solo te sigue. |

> **Ejemplo concreto — app de delivery:** el CEO pide un dashboard con "cantidad de descargas totales". Como analista, vos sabés que ese número solo sube, nunca baja, y no te dice nada sobre la salud del negocio. Proponés reemplazarlo por tres métricas: (a) **tasa de activación** (usuarios que hicieron al menos un pedido en los primeros 7 días / descargas nuevas del mes), (b) **tasa de retención a 30 días** (usuarios que volvieron a pedir dentro de los 30 días siguientes a su primer pedido), y (c) **valor promedio por pedido**. Ahora sí: si alguna de estas métricas se mueve, sabés exactamente qué investigar.

---

## El marco DELTA: más allá del KPI individual

Davenport y Harris introdujeron el modelo DELTA para evaluar la capacidad analítica completa de una organización. No basta con tener buenos KPIs: necesitás un ecosistema que los sostenga. Esta es una introducción compacta; el modelo se desarrolla en profundidad con casos reales en la [sección 14.1 (El modelo DELTA)](../modulo-14-estrategia-analitica/01-el-modelo-delta.md).

| Letra | Componente | Qué significa |
|---|---|---|
| **D** | *Data* (datos) | Datos integrados, de alta calidad y de fácil acceso. Sin datos limpios, los KPIs son basura refinada. |
| **E** | *Enterprise* (empresa) | Gestión coordinada de los recursos analíticos en toda la organización, no en silos aislados. La misma métrica de "cliente activo" debe significar lo mismo en marketing, ventas y finanzas. |
| **L** | *Leadership* (liderazgo) | Compromiso fuerte y visible de los líderes con el uso de datos para decidir. Si el CEO toma decisiones por instinto, los KPIs son decoración. |
| **T** | *Targets* (objetivos) | Foco: no podés ser igual de analítico en todas las áreas. Elegí las capacidades distintivas que van a recibir el mayor esfuerzo analítico. |
| **A** | *Analysts* (analistas) | Talento analítico de calidad. Sin gente que sepa interpretar los KPIs, los números no se traducen en acción. |

> **Ejemplo:** Caesars Entertainment (antes Harrah's) construyó su ventaja competitiva alrededor de la lealtad del cliente. Invirtió en datos integrados de todas sus propiedades (D), gestionó la analítica de forma centralizada (E), tuvo un CEO —Gary Loveman— que preguntaba en cada reunión "¿eso lo pensamos o lo sabemos?" (L), enfocó sus recursos analíticos en servicio y lealtad (T), y contrató analistas de primer nivel (A). El resultado: entre 1998 y 2004 su participación de mercado pasó del 36 % al 43 %, con crecimiento en 23 de 24 trimestres. Cada componente del DELTA fue necesario; si faltaba uno solo, el castillo se caía.

---

## Las etapas de madurez analítica

No todas las empresas están en el mismo punto del camino. Davenport identifica cinco etapas (que se detallan con ejemplos completos en la [sección 14.2](../modulo-14-estrategia-analitica/02-etapas-de-madurez-analitica.md)):

| Etapa | Nombre | Descripción |
|---|---|---|
| 1 | **Analíticamente deteriorada** | Sin datos integrados, sin skills analíticos, sin interés ejecutivo. Las decisiones se toman por instinto. |
| 2 | **Analítica localizada** | Hay bolsones de análisis (marketing hace sus modelos, finanzas sus reportes), pero cada área usa sus propias métricas y definiciones. No hay "una sola versión de la verdad". |
| 3 | **Aspiracional** | El liderazgo ya entendió que la analítica importa y la apoya verbalmente, pero todavía no hay inversión real ni infraestructura integrada. |
| 4 | **Empresa analítica** | Datos integrados, talento analítico presente, métricas definidas a nivel empresa. Le falta el último empujón para ser un diferenciador competitivo. |
| 5 | **Competidor analítico** | La analítica es el centro de la estrategia. Los competidores intentan copiarla pero no pueden, porque no es solo tecnología — es cultura, datos acumulados por años y talento difícil de replicar. |

Como analista, tu trabajo no es llevar a la empresa de etapa 1 a etapa 5 de un día para otro. Pero sí podés identificar en qué etapa está tu organización y empujar hacia la siguiente: proponer una métrica unificada donde había tres definiciones distintas (etapa 2 → 3), mostrar con datos el impacto de una decisión analítica (etapa 3 → 4), o diseñar un experimento que mida causalidad real (etapa 4 → 5).

---

## Resumen de la sección

- Un **KPI** es una métrica atada a un objetivo estratégico. No todo lo que podés medir merece ser KPI.
- Un buen KPI es **SMART**: específico, medible, alcanzable, relevante y con plazo.
- Distinguí **KPIs leading** (predicen, permiten actuar) de **KPIs lagging** (miden el resultado, ya es tarde).
- Una **métrica de vanidad** sube siempre y no te dice qué hacer. Una **métrica accionable** cambia tu comportamiento.
- El marco **DELTA** (datos, empresa, liderazgo, objetivos, analistas) describe lo que una organización necesita para que sus KPIs no sean adornos.
- Las organizaciones pasan por **cinco etapas de madurez analítica**. Saber en cuál estás te ayuda a enfocar tu energía donde más impacto tiene.

---

En la próxima sección, vamos a recorrer área por área del negocio para ver qué métricas importan en cada una y por qué.

---
▶ [Siguiente: 4.2 Métricas por área funcional](02-metricas-por-area-funcional.md)

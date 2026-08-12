# 1.2: Decisiones basadas en datos

**Concepto:** entender qué significa realmente tomar decisiones basadas en evidencia medida — y por qué no alcanza con "tener los datos" para que las decisiones mejoren.

> ⬅ [Anterior: 1.1 El analista en el ecosistema de datos](01-el-analista-en-el-ecosistema-de-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 1.3 La analítica como ventaja competitiva](03-la-analitica-como-ventaja-competitiva.md)

---

## ¿Qué es data-driven decision making?

*Data-driven decision making* (DDDM, o "toma de decisiones basada en datos") significa usar evidencia medida — no corazonadas, no "siempre lo hicimos así", no lo que dice el que grita más fuerte en la reunión — para elegir un curso de acción.

Provost & Fawcett lo definen como la práctica de basar decisiones en el análisis de datos en lugar de basarlas puramente en la intuición. Y remarcan algo importante: **no es una práctica de todo o nada**. Una empresa puede ser más o menos data-driven en distintas áreas. Marketing puede decidir sus campañas con datos mientras RRHH sigue contratando "a ojo". La pregunta no es binaria (¿somos data-driven o no?) sino de grado (¿cuánto? ¿en qué procesos? ¿con qué profundidad?).

### La evidencia es contundente

El economista Erik Brynjolfsson y sus colegas del MIT y Wharton realizaron un estudio sobre cómo el DDDM afecta el rendimiento de las empresas. Crearon una medida que califica a las firmas según cuánto usan datos para tomar decisiones en toda la organización. Los resultados son notables y fueron publicados en 2011:

- Las empresas más data-driven son **estadísticamente más productivas**, incluso después de controlar por una amplia gama de factores que podrían confundir la relación.
- Una desviación estándar más alta en la escala de DDDM se asocia con un **aumento del 4% al 6% en productividad**.
- El DDDM también está correlacionado con mayor retorno sobre activos, retorno sobre capital, utilización de activos y valor de mercado.
- La relación parece ser **causal**, no meramente una correlación: ser más data-driven causa mejor rendimiento, no solo lo acompaña.

Traducido a términos concretos: dos empresas idénticas en todo menos en su uso de datos para decidir — la que usa más datos produce entre 4% y 6% más con los mismos recursos. En una empresa que factura 100 millones, eso son 4 a 6 millones adicionales sin contratar a nadie más ni abrir nuevas sucursales.

> DDDM no significa "los datos deciden". Significa "los datos informan la decisión". La decisión final la toma una persona — o, cada vez más frecuentemente, un sistema automatizado que ejecuta reglas basadas en datos. Pero incluso en sistemas automáticos, un humano diseñó las reglas, eligió las variables y decidió los umbrales. Los datos son el combustible; el criterio humano sigue siendo el motor.

### Ejemplo: expansión de horario en supermercados

Una cadena de supermercados quiere decidir si extender el horario de atención hasta las 23:00 en sucursales seleccionadas.

| Enfoque | Proceso |
|---|---|
| **Intuición pura** | "La sucursal del centro tiene mucho movimiento a la noche, yo pasé el otro día y estaba lleno. Abrámosla hasta las 23." |
| **Data-driven** | Se analizan los tickets de caja por hora de los últimos 6 meses para cada sucursal. Se calcula el porcentaje de facturación que ocurre en la última hora de operación actual (20:00 a 21:00). Resultado: en la sucursal Centro, el 15% de la facturación diaria se concentra en esa última hora, con ticket promedio un 22% mayor al del resto del día. En la sucursal Norte, solo el 3%. Se aprueba una prueba piloto de 3 meses en la sucursal Centro con métricas de éxito definidas (facturación incremental, costo de personal adicional, margen neto). Se mide semanalmente. |

El segundo enfoque no eliminó la incertidumbre — todavía no sabemos si la extensión horaria va a funcionar. Pero:
- Redujo el riesgo de aplicar el cambio donde no hacía falta (sucursal Norte).
- Estableció criterios objetivos para medir el éxito o fracaso en 3 meses.
- Usó datos que ya existían (tickets de caja) y no requirió inversión adicional en infraestructura.

---

## Por qué "los datos hablan por sí solos" es falso — y peligroso

Hay una frase que se repite en conferencias, presentaciones y artículos de LinkedIn: *"los datos hablan por sí solos"*. Es una idea seductora pero profundamente incorrecta. Y para un analista, creerla es un error profesional.

Los datos **no hablan**. Los datos son números, fechas, textos, coordenadas, booleanos. No tienen boca, no tienen opinión, no tienen contexto, no saben qué pregunta estás tratando de responder. Los datos necesitan tres cosas que solo un ser humano — con criterio, experiencia y curiosidad — puede aportar:

### 1. Una pregunta

Sin pregunta, no sabés ni qué datos mirar. Abrir una base de datos y "ver qué aparece" es como entrar a una biblioteca de un millón de libros sin catálogo, sin saber qué buscás, y ponerte a leer volúmenes al azar esperando encontrar algo útil.

Si la pregunta es *"¿por qué se fueron más clientes este trimestre?"*, tu consulta SQL va a cruzar la tabla de cancelaciones con uso del producto, tickets de soporte, cambios de precio, antigüedad del cliente. Si la pregunta es *"¿en qué regiones conviene abrir nuevas sucursales?"*, tu análisis va a incluir densidad poblacional, ingresos medios, cercanía a competidores, costos de alquiler. Distintas preguntas, distintos datos, distintas técnicas.

La pregunta define todo lo que sigue. Sin pregunta, los datos son una masa informe.

### 2. Contexto

Un número suelto no significa absolutamente nada. "Las ventas fueron $150.000" puede ser motivo de festejo o de pánico, dependiendo del contexto:

- ¿$150.000 es más o menos que el mes pasado? ¿Y que el mismo mes del año pasado?
- ¿La meta del trimestre era $120.000 o $200.000?
- ¿Febrero tuvo 28 días y el mes anterior 31? Si ajustamos por día hábil, ¿el número cambia?
- ¿Hubo un feriado que afectó la operación? ¿Un competidor bajó los precios?
- ¿Ese número incluye devoluciones o es facturación bruta?
- ¿El ticket promedio subió, bajó o se mantuvo? Si subió, ¿es porque los clientes compran más caro o porque hay menos clientes comprando más?

Cada una de estas preguntas de contexto puede cambiar completamente la interpretación del mismo número. Sin contexto, un dato es un dígito. Con contexto, es información que empieza a significar algo.

### 3. Análisis

Dos analistas pueden mirar exactamente los mismos datos y llegar a conclusiones opuestas. ¿Por qué? Porque los datos no contienen la respuesta — contienen la evidencia. La respuesta la construye el analista al interpretar esa evidencia con criterio, aplicando técnicas adecuadas y reconociendo los límites de lo que los datos pueden decir.

> El gráfico no habla. La tabla no habla. El dashboard no habla. El que habla sos vos. Tu trabajo es hacer que los datos digan algo verdadero, relevante y accionable. O mejor: tu trabajo es usar los datos para construir un argumento sólido que lleve a una mejor decisión.

### Ejemplo detallado: dos analistas, mismos datos, conclusiones opuestas

Dos analistas reciben el mismo dataset de una app de delivery de comida:

```
Pedidos totales enero:  10.200
Pedidos totales febrero: 9.800
```

**Analista A** mira los totales y concluye:

> *"Los pedidos bajaron un 4%. Estamos perdiendo tracción. Hay que invertir urgente en publicidad para recuperar volumen. Propongo aumentar 30% el presupuesto de Instagram y Google Ads."*

Suena razonable. Pero miremos lo que hace el **Analista B**:

> *"Febrero tuvo 28 días. Enero tuvo 31. Si ajustamos por día, los pedidos diarios promedio fueron: enero 329, febrero 350. Eso es un aumento del 6.4%, no una baja.*
>
> *Además, el ticket promedio pasó de $850 a $920 por pedido. La facturación total de febrero ($9.016.000) superó a la de enero ($8.670.000) en un 4%. Ganamos más plata con menos pedidos totales pero más pedidos por día y más caros.*
>
> *Ahora, segmentemos. Pedidos de clientes nuevos: bajaron 18%. Pedidos de clientes recurrentes: subieron 9%. La baja en el total bruto la explican casi enteramente los clientes nuevos.*
>
> *Hipótesis: ¿cambió algo en el onboarding? Reviso: en enero lanzamos una nueva versión de la app. El flujo de registro pasó de 3 pasos a 5. La tasa de abandono del registro subió de 22% a 41%. Eso explicaría menos clientes nuevos entrando.*
>
> *Recomendación: no aumentar presupuesto de publicidad. Primero simplificar el flujo de registro, medir la tasa de abandono y confirmar que los nuevos vuelven a entrar al ritmo anterior. Si con el registro simplificado el volumen de nuevos sigue bajo, ahí evaluamos publicidad."*

Mismos datos. Distinto análisis. Distinta decisión. Y distinto costo: la recomendación del Analista A implicaba gastar más en publicidad sin resolver el problema real (la gente que llegaba por los anuncios se caía en el registro). La del Analista B no gasta un peso extra hasta verificar la causa raíz.

---

## Las decisiones automáticas: cuando los datos sí deciden

Hasta acá hablamos de decisiones humanas informadas por datos. Pero existe otra categoría que crece rápidamente: **las decisiones automáticas**. Provost & Fawcett señalan que cada vez más decisiones de negocio son tomadas por sistemas informáticos sin intervención humana directa. No es que "los datos deciden" en el sentido de que se gobiernan solos: un equipo humano diseñó el sistema, eligió las variables, definió los umbrales y monitorea los resultados. Pero la ejecución es automática.

Ejemplos cotidianos de decisiones automáticas:

| Industria | Decisión automática | Datos que la alimentan |
|---|---|---|
| Banca | Aprobar o rechazar una tarjeta de crédito en segundos | Historial crediticio, ingresos declarados, comportamiento en otros productos del banco |
| Retail / e-commerce | Recomendar productos ("los clientes que compraron esto también compraron...") | Historial de compras, productos vistos, compras de clientes similares |
| Publicidad digital | Qué anuncio mostrarle a este usuario en este momento | Historial de navegación, intereses inferidos, comportamiento en el sitio, hora del día, dispositivo |
| Streaming | Qué serie o película sugerir en la pantalla de inicio | Historial de visualización, ratings, similitud con otros usuarios, hora del día, dispositivo |
| Logística | Asignar un pedido a un centro de distribución específico | Inventario en cada centro, distancia al cliente, costo de envío, tiempo prometido |

En todos estos casos, un modelo analítico — construido, validado y mantenido por personas — toma la decisión final. Es DDDM llevado a su máxima expresión: la decisión está tan integrada en el proceso que ocurre en milisegundos, millones de veces por día.

¿Por qué importa esto para un analista? Porque esos sistemas automáticos producen datos que después hay que monitorear y evaluar. Si el motor de recomendaciones de tu empresa sugiere productos, vas a necesitar medir si esas recomendaciones generan ventas incrementales o solo redistribuyen compras que igual iban a ocurrir. Si el sistema de crédito rechaza solicitudes automáticamente, vas a necesitar analizar si está rechazando clientes que habrían sido rentables. Las decisiones automáticas necesitan auditoría humana, y ahí entra el analista.

---

## Niveles de madurez analítica en una decisión

No todas las decisiones basadas en datos tienen el mismo nivel de sofisticación. Provost & Fawcett plantean un espectro, y Davenport & Harris lo refinan en su marco de analítica descriptiva → predictiva → prescriptiva. Acá lo adaptamos a cinco niveles que un analista puede encontrar en cualquier empresa hoy:

| Nivel | Nombre | Pregunta que responde | Descripción | Ejemplo |
|---|---|---|---|---|
| **0** | Sin datos | — | Decido por instinto, tradición o inercia. No sé qué pasó ni me importa saberlo. | "Siempre mandamos el catálogo impreso en marzo porque siempre lo hicimos así." |
| **1** | Descriptivo | ¿Qué pasó? | Miro reportes de lo ocurrido. Tengo dashboards con métricas históricas. | "El catálogo de marzo 2025 generó un 3% de tasa de respuesta. En 2024 fue 4%." |
| **2** | Diagnóstico | ¿Por qué pasó? | Segmento, cruzo variables, busco causas. Entiendo los factores que explican lo observado. | "La baja del 3% al 4% se concentra en destinatarios menores de 30 años. Ese segmento no responde al catálogo impreso — lo abre pero compra online." |
| **3** | Predictivo | ¿Qué va a pasar? | Uso modelos estadísticos o reglas de negocio para estimar resultados futuros. | "Si eliminamos el envío impreso a menores de 35, proyectamos un ahorro de $40.000 en impresión y envío, sin pérdida de ventas atribuible a ese segmento." |
| **4** | Prescriptivo | ¿Qué debería hacer? | El sistema recomienda o ejecuta la mejor acción automáticamente, basado en optimización. | "El motor de campañas asigna a cada cliente el canal (email, push, catálogo, SMS) donde tiene mayor probabilidad de respuesta, actualizando la asignación en tiempo real según comportamiento." |

Algunas aclaraciones importantes sobre esta tabla:

- **La mayoría de las empresas opera entre los niveles 1 y 2.** Tener dashboards no te hace nivel 2 — el nivel 2 requiere que uses esos dashboards para diagnosticar causas, no solo para monitorear.

- **Saltar del nivel 1 al 3 sin pasar por el 2 es un error común — y caro.** Si predecís que las ventas van a bajar pero no entendés por qué bajaron en primer lugar, tu predicción está construida sobre arena. El diagnóstico es el cimiento de la predicción.

- **Un analista que logra mover a su equipo del nivel 1 al 2 ya genera un impacto enorme.** Pasás de "sé que pasó" a "entiendo por qué pasó". Eso es suficiente para mejorar la mayoría de las decisiones de negocio. No necesitás machine learning para diagnosticar.

- **El nivel 4 no es aspiracional para todos.** La prescripción automática requiere inversión en infraestructura, datos de calidad y mantenimiento continuo. Para muchas decisiones, el nivel 2 con una buena recomendación humana es más efectivo y más barato que un sistema automático que nadie entiende ni monitorea.

> Este curso se enfoca en llevarte sólidamente del nivel 0 al 2, con fundamentos del 3 (regresión y pronóstico simple en los módulos 8 y 9). El nivel 4 es terreno del data scientist y del ingeniero de machine learning.

---

## La intuición y los datos no son enemigos

Hay una falsa dicotomía que circula en el mundo de datos: "o sos data-driven o sos intuitivo". Como si fueran polos opuestos de un mismo espectro y hubiera que elegir uno. En la práctica, los mejores decisores y los mejores analistas usan ambas cosas, pero en el orden correcto.

El problema no es tener intuición. El problema es confundirla con evidencia.

### El ciclo virtuoso: intuición → hipótesis → datos → conclusión

```mermaid
flowchart LR
    A["🧠 Intuición<br/>'Creo que los clientes<br/>jóvenes compran más<br/>los fines de semana'"] --> B["📝 Hipótesis<br/>formulada de manera<br/>precisa y testeable"]
    B --> C["📊 Datos<br/>validan o refutan<br/>la hipótesis"]
    C --> D{"¿Resultado?"}
    D -->|"✅ Confirmada"| E["🎯 Decisión informada<br/>actuar sobre la evidencia"]
    D -->|"❌ Refutada"| F["📚 Aprendizaje<br/>refinar hipótesis<br/>y volver a probar"]
    F --> B
```

1. **La intuición genera hipótesis.** Un gerente con 20 años en la industria nota que "los clientes que llaman a soporte en su primera semana después cancelan más". No tiene datos para probarlo — es una corazonada basada en experiencia.

2. **Los datos ponen a prueba la hipótesis.** El analista formula la hipótesis de manera precisa: "los clientes que contactan a soporte dentro de los primeros 7 días desde el alta tienen una tasa de cancelación en los primeros 90 días significativamente mayor que los que no contactan a soporte". Luego la prueba: cruza fecha de primera llamada con fecha de cancelación, calcula tasas, verifica si la diferencia es estadísticamente relevante.

3. **Los datos confirman... o refutan.** Resultado: los que llaman en la primera semana cancelan al triple de tasa que los que no (24% vs. 8%). Hipótesis confirmada. El hallazgo ahora es útil: podemos identificar clientes en riesgo en su primera semana y actuar antes de que cancelen.

Si la hipótesis se refuta — la tasa es la misma — también ganamos: evitamos invertir en una iniciativa que no iba a funcionar, y aprendimos que la intuición inicial necesitaba refinamiento.

### Ejemplo: un gerente trae una intuición, un analista la convierte en decisión

**Gerente de producto:** *"Me parece que los clientes del plan premium están insatisfechos. Veo muchos comentarios negativos en redes."*

**Analista (respuesta incorrecta A):** *"Ok, cambiemos el plan premium, agreguemos más beneficios."*
→ Actúa sin evidencia. Puede gastar recursos en resolver un problema que no existe, o en resolverlo de una forma que no ataca la causa real.

**Analista (respuesta incorrecta B):** *"Eso es anecdótico. Hasta que no tengamos datos duros no hacemos nada."*
→ Desperdicia la experiencia del gerente. La intuición puede ser incorrecta, pero también puede ser la punta de un iceberg.

**Analista (respuesta correcta):** *"Buena hipótesis. Voy a medir tres cosas: (1) NPS del plan premium vs. el plan básico en los últimos 6 meses, (2) tasa de cancelación de cada plan, segmentada por antigüedad del cliente, (3) motivos de baja declarados por los que cancelaron el plan premium. También voy a revisar los tickets de soporte específicos de clientes premium. En tres días te traigo resultados."*

Esta respuesta convierte una intuición en un plan de análisis concreto, con métricas definidas y un plazo. Si los datos confirman la insatisfacción, la decisión será informada. Si la refutan, el gerente aprendió que su percepción de redes sociales no es representativa del total de clientes — y eso también es valioso.

### Cuándo la intuición es necesaria (y cuándo no)

Hay situaciones donde los datos no alcanzan — o no existen — y no queda otra que decidir con intuición:

- **Decisiones sin precedentes.** Si nunca hiciste algo parecido, no tenés datos históricos. Jeff Bezos, CEO de Amazon, es conocido por preferir tests controlados antes de lanzar features. Pero cuando Amazon desarrolló la función "buscar dentro del libro", era imposible testearla sin aplicarla a una masa crítica de libros. Bezos confió en su instinto, la lanzó, y fue un éxito.

- **Decisiones en tiempo real con datos incompletos.** Un bombero entrando a un edificio en llamas no puede correr un análisis de regresión. Evalúa la situación con la información disponible y actúa. Lo mismo aplica a ciertas decisiones de negocios en crisis: cuando el contexto cambió tan rápido que los datos históricos dejaron de ser relevantes, la intuición entrenada es lo único que queda.

- **Cuando las condiciones que generaron los datos ya no aplican.** Capital One y otros bancos construyen modelos de riesgo basados en datos de épocas de estabilidad económica. Si la economía entra en una crisis profunda y repentina, esos modelos pueden fallar sistemáticamente. Los buenos analistas reconocen cuándo sus modelos dejaron de ser válidos y usan el juicio para ajustar. Muchos bancos que no actualizaron sus modelos de riesgo hipotecario en 2008 simplemente dejaron de existir.

La clave no es elegir entre intuición y datos. Es saber cuándo usar cada uno, y — sobre todo — saber que la intuición sin verificación es una apuesta, no una decisión.

---

## El error de buscar datos que confirmen lo que ya creemos

Un vicio sutil del DDDM mal entendido es el **sesgo de confirmación**: usar datos no para informar la decisión, sino para justificar la decisión que ya estaba tomada.

Suena así:
- *"Necesito datos que demuestren que la campaña de TV fue un éxito."* (No: "necesito entender el impacto de la campaña de TV.")
- *"Buscame números que apoyen la apertura de la sucursal en Palermo."* (No: "analicemos qué ubicación maximiza el retorno de la inversión.")
- *"El dashboard tiene que mostrar que las ventas están creciendo."* (No: "el dashboard tiene que mostrar la realidad, crezcan o no las ventas.")

Cuando los datos se usan como munición para defender una decisión preexistente, no hay DDDM: hay teatro analítico. El analista que acepta este rol deja de ser analista y se convierte en un proveedor de excusas numéricas.

La defensa del analista contra esto es simple: **hacer las preguntas antes de ver los datos.** Si definís las métricas de éxito, los criterios de evaluación y las hipótesis antes de correr el análisis, es más difícil (aunque no imposible) torcer los números para que digan lo que querés.

---

## Resumen

- **Data-driven decision making** es usar evidencia medida para informar decisiones. No reemplaza el juicio humano: lo fortalece. La evidencia de Brynjolfsson muestra que las empresas más data-driven son entre 4% y 6% más productivas.
- **Los datos no hablan solos.** Necesitan una pregunta que guíe la búsqueda, contexto que les dé significado y análisis humano que los interprete. Sin esos tres elementos, los datos son dígitos inertes.
- **Las decisiones automáticas** (recomendaciones de productos, scoring de crédito, publicidad programática) son DDDM llevado a escala, pero necesitan monitoreo y auditoría humana — ahí entra el analista.
- **Los niveles de madurez analítica** van de 0 (sin datos) a 4 (prescripción automática). La mayoría de las empresas opera en los niveles 1 y 2. Un analista que logra mover a su equipo del nivel 1 al 2 ya genera impacto enorme.
- **Intuición y datos** no compiten: la intuición propone hipótesis, los datos las validan o refutan. El error es tratar la intuición como conclusión, o descartarla como irrelevante.
- **El sesgo de confirmación** — buscar datos que apoyen lo que ya decidiste — es la antítesis del DDDM. Definí métricas e hipótesis antes de mirar los datos.

En la próxima sección subimos un nivel: ya no miramos cómo decide una persona o un equipo, sino cómo compite una empresa entera cuando pone la analítica en el centro de su estrategia.

---

⬅ [Anterior: 1.1 El analista en el ecosistema de datos](01-el-analista-en-el-ecosistema-de-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 1.3 La analítica como ventaja competitiva](03-la-analitica-como-ventaja-competitiva.md)

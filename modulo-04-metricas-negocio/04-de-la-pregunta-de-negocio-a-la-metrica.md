# 4.4: De la pregunta de negocio a la métrica

En las secciones anteriores acumulaste vocabulario: sabés qué es un KPI, qué métricas usa cada área, y cómo diseñar una métrica robusta. Pero hay una pregunta anterior a todo eso: **¿cómo pasás de un objetivo vago que te da un gerente a un conjunto de métricas que realmente midan lo que importa?**

Esa traducción —de negocio a números— es probablemente la habilidad más valiosa del analista. Esta sección te da un método.

> ⬅ [Anterior: 4.3 Diseñar y segmentar una métrica](03-disenar-y-segmentar-una-metrica.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.5 Práctica — elegir y calcular métricas](05-practica-elegir-y-calcular-metricas.md)

---

## El problema: los objetivos de negocio son ambiguos

Un gerente rara vez te dice: "necesito que calcules el churn rate mensual segmentado por cohorte con un intervalo de confianza del 95 %". Lo que te dice es:

- "Tenemos que crecer."
- "Los clientes se están yendo."
- "Queremos ser más eficientes."
- "El nuevo producto no está funcionando."

Tu trabajo como analista es tomar esa frase ambigua, hacer las preguntas correctas, y traducirla a métricas que tengan dueño, dirección y forma de medición. Provost lo dice en las primeras páginas de su libro: **los problemas de negocio rara vez vienen empaquetados como problemas de datos claros**. Reformular el problema es un proceso iterativo — y donde está la creatividad del analista.

---

## El método: cinco preguntas para traducir objetivo → métrica

Cada vez que recibas un objetivo de negocio difuso, hacé estas cinco preguntas en orden. Para cuando termines, vas a tener una o más métricas bien definidas.

```mermaid
flowchart TD
    IN["❓ Objetivo de negocio vago<br/>'los clientes se están yendo'"] --> P1["P1: ¿Qué significa exactamente?<br/>→ Definir 'cliente activo':<br/>¿compra en 30, 60 o 90 días?"]
    P1 --> P2["P2: ¿Cómo sabríamos que lo logramos?<br/>→ Métricas lagging:<br/>tasa de retención, churn rate"]
    P2 --> P3["P3: ¿Qué actividades influyen?<br/>→ Métricas leading:<br/>NPS, reclamos, tiempo de respuesta"]
    P3 --> P4["P4: ¿Qué trade-offs aceptamos?<br/>→ Métricas de control:<br/>costo de retención vs. LTV"]
    P4 --> P5["P5: ¿Quién es el dueño?<br/>→ Responsable claro<br/>de cada métrica"]
    P5 --> OUT["🎯 Sistema de métricas<br/>con dueño y plan de acción"]
```

### Pregunta 1: ¿Qué significa exactamente [verbo vago]?

Los verbos de negocio son peligrosamente polisémicos. "Crecer", "mejorar", "retener", "ser más eficiente" — todos suenan bien y ninguno significa algo concreto hasta que lo definís.

| El gerente dice... | Posibles significados | Preguntá... |
|---|---|---|
| "Crecer" | ¿Más clientes, más ingresos, más mercados, más productos por cliente? | "¿Crecer en qué dimensión? ¿Ingresos totales, cantidad de clientes, o ticket promedio?" |
| "Mejorar la experiencia" | ¿Más rápida, más fácil, más barata, más personalizada? | "¿Qué aspecto de la experiencia queremos mejorar primero? ¿Cómo sabríamos que mejoró?" |
| "Retener clientes" | ¿Que no cancelen, que compren más seguido, que no se vayan a la competencia? | "¿Retener significa que sigan pagando, o que sigan usando el producto activamente?" |
| "Ser más eficientes" | ¿Menos costo, menos tiempo, menos gente, menos errores? | "¿Eficiencia en qué proceso específico? ¿Cuál es el costo o tiempo actual?" |
| "El producto no funciona" | ¿Tiene bugs, es difícil de usar, no resuelve el problema, o nadie lo conoce? | "¿'No funciona' para quién? ¿Usuarios nuevos, usuarios avanzados, o todos?" |

> **Ejemplo — "crecer":** el CEO dice "tenemos que crecer este año". Preguntás: ¿crecer en ingresos, en clientes, o en ambos? Responde: "en ingresos, pero sin perder rentabilidad". Ahora ya tenés dos dimensiones: ingresos y margen. Traducís: "aumentar ingresos un 20 % año contra año manteniendo el margen bruto por encima del 55 %". Eso ya es medible.

### Pregunta 2: ¿Cómo sabríamos que lo logramos?

Esta pregunta fuerza a definir el criterio de éxito. Si no podés responderla, el objetivo no está listo para ser medido.

> **Ejemplo — servicio al cliente:** el objetivo es "mejorar la atención al cliente". Preguntás: "¿cómo sabríamos que mejoró?" El gerente dice: "que los clientes estén más contentos." Seguís: "¿Cómo medimos 'contentos'?" Respuesta posible: "que bajen las quejas, que suba el NPS, o que los tickets se resuelvan más rápido." Ahora tenés tres métricas candidatas: volumen de quejas, NPS, tiempo de resolución de tickets.

La respuesta a esta pregunta te da las **métricas de resultado** (lagging). Son las que te dicen si la iniciativa funcionó. Pero todavía necesitás las métricas que te digan si vas por buen camino antes de llegar al resultado final.

### Pregunta 3: ¿Qué actividades o procesos influyen en ese resultado?

Acá pasás del "qué queremos lograr" al "qué tenemos que hacer para lograrlo". Identificás las palancas que, según tu conocimiento del negocio, mueven la métrica de resultado. Esto te da las **métricas de proceso** (leading).

> **Ejemplo — continuando con atención al cliente:**
>
> Métrica de resultado: NPS.
>
> ¿Qué influye en el NPS?
> - Tiempo de espera hasta ser atendido (¿influye? probablemente).
> - Tiempo de resolución del problema (¿influye? casi seguro).
> - Cantidad de contactos necesarios para resolver un mismo problema (¿influye? seguro que sí).
> - Amabilidad del agente (¿influye? sí, pero es más difícil de medir objetivamente).
>
> Métricas leading candidatas:
> 1. Tiempo promedio de espera en cola (minutos).
> 2. Tiempo promedio de resolución de ticket (horas).
> 3. Porcentaje de tickets resueltos en el primer contacto (First Contact Resolution, FCR).
>
> Ahora tenés un sistema: si FCR baja, NPS probablemente va a bajar en el futuro. Podés actuar sobre FCR (mejor capacitación, mejor base de conocimiento) antes de que el NPS caiga.

### Pregunta 4: ¿Qué trade-offs estoy aceptando?

Toda métrica que optimizás genera un costo en otra parte. Ignorar los trade-offs es la receta para "optimizar" una métrica y destruir el negocio en el proceso.

> **Ejemplo clásico — velocidad vs. calidad en soporte:**
>
> Medís a tu equipo de soporte por "tiempo promedio de resolución de ticket". El equipo aprende rápido: para bajar el tiempo, empiezan a cerrar tickets sin resolverlos realmente, o dan respuestas genéricas que no solucionan el problema. El tiempo de resolución baja (¡éxito!), pero los clientes vuelven a llamar furiosos, el NPS se desploma, y el churn sube.
>
> La métrica estaba bien definida. Lo que faltó fue acompañarla de una métrica de control que detectara el efecto secundario: porcentaje de tickets reabiertos, o NPS post-resolución.

**Regla práctica:** para cada métrica que elijas optimizar, elegí al menos una métrica de "contrapeso" que mida el posible daño colateral.

| Si optimizás... | ...controlá también |
|---|---|
| Velocidad de entrega | Tasa de defectos, quejas por producto dañado |
| Cantidad de clientes nuevos | CAC, calidad del cliente (LTV de cohortes nuevas vs. viejas) |
| Ingresos por cliente | Tasa de cancelación, reclamos por sobrefacturación |
| Tiempo de desarrollo (features por mes) | Bugs en producción, satisfacción de desarrolladores |
| Reducción de costos | Rotación de personal, satisfacción de empleados |
| Tasa de conversión de una landing page | Tasa de devolución de producto (si la página promete de más) |

### Pregunta 5: ¿Quién es el dueño de esta métrica?

Una métrica sin dueño es huérfana. Si nadie es responsable de que ese número se mueva en la dirección correcta, la métrica es solo decoración del dashboard.

El dueño debe ser alguien que:
1. **Entiende** qué significa la métrica.
2. **Puede influir** en el resultado (tiene autoridad o recursos para actuar).
3. **Rinde cuentas** por ese número (aparece en sus objetivos, su bono, o su evaluación de desempeño).

> **Ejemplo — dueños:** el CAC es del VP de Marketing, porque controla el presupuesto de adquisición. El churn rate es del VP de Producto, porque controla la experiencia que hace que los clientes se queden o se vayan. La tasa de defectos es del gerente de Producción. Si ponés el churn rate en los objetivos del equipo de ventas, no van a poder hacer nada al respecto — y se va a ignorar.

---

## Aplicando el método: dos casos completos

### Caso 1: "Los clientes se están yendo"

Una empresa SaaS con 5.000 clientes activos nota que los ingresos recurrentes dejaron de crecer al ritmo de antes. El CEO dice: "los clientes se están yendo, tenemos que arreglarlo."

**Pregunta 1 — ¿Qué significa "se están yendo"?**

Averiguás que hay dos fenómenos distintos: clientes que cancelan activamente su suscripción (churn voluntario), y clientes cuya tarjeta de crédito falla y no actualizan el pago (churn involuntario). Son problemas diferentes que requieren soluciones diferentes. Decidís medirlos por separado.

**Pregunta 2 — ¿Cómo sabríamos que lo arreglamos?**

El CEO quiere reducir la pérdida de ingresos por cancelaciones a la mitad en 6 meses. Métrica lagging: MRR perdido por churn por mes.

**Pregunta 3 — ¿Qué actividades influyen en el churn?**

Para churn voluntario:
- Clientes que no usaron el producto en los últimos 30 días (se olvidaron de que existe).
- Clientes que enviaron múltiples tickets de soporte sin resolver (frustración).
- Clientes en el plan básico que churnan al triple de tasa que los del plan enterprise (quizás el plan básico no les da suficiente valor).

Métricas leading:
- Porcentaje de clientes inactivos (sin login en 30 días).
- Tickets reabiertos por cliente (indicador de insatisfacción).
- Tasa de adopción de funcionalidades clave (¿están usando lo que hace valioso al producto?).

Para churn involuntario:
- Tasa de fallo de pagos recurrentes.
- Porcentaje de clientes con método de pago a punto de vencer.

**Pregunta 4 — ¿Qué trade-offs hay?**

Si para reducir el churn voluntario enviás 5 emails por semana a clientes inactivos pidiéndoles que vuelvan, podés generar molestia y aumentar el churn en vez de reducirlo. Métrica de control: tasa de unsubscribe del email de reactivación. Si sube del 1 % al 8 %, estás quemando el canal.

Si para reducir el churn involuntario implementás reintentos automáticos de cobro, cuidado con los chargebacks: si un cliente ya canceló y le cobrás igual, vas a tener un problema legal y reputacional. Métrica de control: tasa de chargebacks.

**Pregunta 5 — ¿Quién es el dueño?**

- Churn voluntario → VP de Producto (porque depende del valor que el producto entrega).
- Churn involuntario → VP de Finanzas / Operaciones de pagos.

**Resultado final:** un sistema de 7 métricas con dueños claros:

| Métrica | Tipo | Dueño |
|---|---|---|
| MRR perdido por churn voluntario | Lagging | VP Producto |
| % clientes inactivos (sin login 30d) | Leading | VP Producto |
| % adopción de feature clave | Leading | VP Producto |
| Tasa de unsubscribe emails reactivación | Control | VP Producto |
| MRR perdido por churn involuntario | Lagging | VP Finanzas |
| % fallos de pago recurrente | Leading | VP Finanzas |
| Tasa de chargebacks | Control | VP Finanzas |

---

### Caso 2: "El nuevo producto no está funcionando"

Una cadena de cafeterías lanzó una app de pedidos anticipados para evitar filas. Lleva 3 meses y sienten que "no está funcionando". Te piden que analices.

**Pregunta 1 — ¿Qué significa "no está funcionando"?**

Averiguás que hay tres narrativas compitiendo dentro de la empresa:
- Marketing dice: "la gente no sabe que existe" (problema de awareness).
- Operaciones dice: "los que la usan igual hacen fila porque los pedidos no están listos a tiempo" (problema de ejecución).
- Finanzas dice: "la gente pide lo mismo que siempre, no está aumentando el ticket promedio" (problema de upsell).

Cada narrativa sugiere métricas distintas. No descartás ninguna: las investigás todas.

**Pregunta 2 — ¿Cómo sabríamos que funciona?**

El objetivo original de la app era triple:
1. Reducir el tiempo de espera del cliente en tienda.
2. Aumentar la frecuencia de visita de los usuarios de la app.
3. Aumentar el ticket promedio (la app sugiere combos que el mostrador no).

Métricas lagging para cada objetivo:
1. Tiempo promedio desde que el cliente entra hasta que sale, comparado entre usuarios de app y no usuarios.
2. Visitas por mes de usuarios de app vs. antes de adoptar la app.
3. Ticket promedio de pedidos por app vs. pedidos en mostrador.

**Pregunta 3 — ¿Qué actividades influyen?**

Para awareness (Marketing):
- Descargas de la app por semana.
- Tasa de conversión de descarga a primer pedido (activación).

Para ejecución (Operaciones):
- Tiempo promedio desde que el pedido entra hasta que está listo.
- Porcentaje de pedidos listos después de la hora prometida.

Para upsell (Finanzas/Producto):
- Porcentaje de pedidos que incluyen un combo sugerido por la app.
- Tasa de clic en sugerencias de combo.

**Pregunta 4 — ¿Qué trade-offs hay?**

Si presionás a Operaciones para que los pedidos estén listos más rápido, podés sacrificar calidad (café mal preparado, pedidos incompletos). Métrica de control: quejas por pedido o tasa de devolución.

Si la app sugiere combos muy agresivamente, la experiencia se vuelve molesta y el cliente deja de usarla. Métrica de control: tasa de abandono de la app a mitad de un pedido.

**Pregunta 5 — ¿Quién es el dueño?**

- Awareness → Gerente de Marketing Digital.
- Tiempo de preparación → Gerente de Operaciones de tienda.
- Ticket promedio → Product Manager de la app.

**Resultado final:**

| Objetivo | Métrica lagging | Métrica leading | Dueño |
|---|---|---|---|
| Reducir espera | Tiempo en tienda (app vs. no app) | % pedidos listos a tiempo | Gerente de Operaciones |
| Aumentar frecuencia | Visitas/mes por usuario de app | Tasa de activación (descarga → primer pedido) | Gerente de Marketing Digital |
| Aumentar ticket | Ticket promedio (app vs. mostrador) | % pedidos con combo sugerido | Product Manager |

---

## La cadena lógica: objetivo → métrica → decisión

Toda métrica que diseñes debería completar esta frase:

> **"Si esta métrica [sube/baja], entonces vamos a [tomar esta acción concreta]."**

Si no podés completarla, la métrica no cumple su propósito.

> **Ejemplo:**
> - "Si el porcentaje de clientes inactivos sube del 15 % al 25 %, entonces vamos a lanzar una campaña de reactivación por email a esos clientes." → ✅ Métrica accionable.
> - "Si el NPS baja 5 puntos, entonces vamos a..." → si no sabés qué vas a hacer, el NPS es informativo pero no accionable. Necesitás métricas más granulares que te digan **por qué** bajó.

---

## Métricas que compiten: el arte de balancear

En la práctica, las métricas no viven aisladas. Forman un ecosistema donde mejorar una puede empeorar otra. El analista tiene que hacer visible ese balance.

> **Ejemplo — velocidad de entrega vs. costo de envío en e-commerce:**
>
> | Escenario | Velocidad de entrega prometida | Costo de envío por pedido | Satisfacción del cliente |
> |---|---|---|---|
> | A | 24 horas | $15 | 4,5/5 |
> | B | 3-5 días | $5 | 4,0/5 |
> | C | Gratis (7-10 días) | $0 | 3,8/5 |
>
> Ninguna opción es "la mejor". Depende de la estrategia: si competís por velocidad (como Amazon Prime), aceptás el costo alto. Si competís por precio, aceptás la espera. Pero no podés maximizar las tres al mismo tiempo. Como analista, tu rol es **mostrar el menú de opciones con números**, no elegir — la decisión es del negocio.

---

## El pensamiento data-analítico aplicado a métricas

Provost describe el pensamiento data-analítico como la capacidad de ver un problema de negocio y reconocer qué partes se pueden abordar con datos. Aplicado a métricas, esto significa:

1. **No empezar por los datos**, empezar por el problema. La pregunta "¿qué métricas puedo calcular con estos datos?" es la pregunta equivocada. La correcta es "¿qué métricas necesitaría para responder esta pregunta de negocio, y qué datos necesito para calcularlas?"

2. **Aceptar que los datos perfectos no existen.** Como viste en el caso de Signet Bank (Provost capítulo 1), a veces tenés que generar los datos que necesitás, incluso a un costo. Si la métrica que necesitás no se puede calcular con los datos actuales, proponé un plan para recolectarlos.

3. **Iterar.** La primera versión de tus métricas probablemente sea incompleta. Medilas durante un tiempo, mostráselas a los dueños de negocio, escuchá sus objeciones, refiná. El proceso de CRISP-DM que introduce Provost (ciclo de entendimiento del negocio → entendimiento de datos → preparación → modelado → evaluación → despliegue) aplica tanto a modelos predictivos como a métricas.

---

## Resumen de la sección

- Traducir un objetivo de negocio vago a métricas concretas es una habilidad central del analista. Se aprende con práctica, pero las cinco preguntas te dan estructura.
- **Pregunta 1:** definí el verbo. ¿Qué significa exactamente "crecer", "mejorar", "funcionar"?
- **Pregunta 2:** definí el éxito. ¿Cómo sabrías que lo lograste? Esto te da las métricas lagging.
- **Pregunta 3:** identificá las palancas. ¿Qué actividades o procesos influyen en el resultado? Esto te da las métricas leading.
- **Pregunta 4:** reconocé los trade-offs. Toda optimización tiene un costo. Medilo también.
- **Pregunta 5:** asigná dueño. Sin responsable, la métrica es un número muerto.
- La cadena lógica "si esta métrica se mueve → tomamos esta acción" es la prueba de fuego de una métrica accionable.
- Las métricas no se optimizan de a una. Mostrá los trade-offs entre métricas que compiten.

---

En la próxima sección vas a poner todo esto en práctica con un caso de negocio, SQL y pandas.

---
⬅ [Anterior: 4.3 Diseñar y segmentar una métrica](03-disenar-y-segmentar-una-metrica.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.5 Práctica — elegir y calcular métricas](05-practica-elegir-y-calcular-metricas.md)

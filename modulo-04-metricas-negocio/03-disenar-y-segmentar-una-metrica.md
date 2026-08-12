# 4.3: Diseñar y segmentar una métrica

Ya tenés un catálogo de métricas por área. Pero saber el nombre de una métrica no alcanza. Una métrica mal diseñada —con el denominador equivocado, sin segmentación, o promediada sobre grupos desiguales— es una fábrica de decisiones incorrectas. Esta sección te enseña a construir métricas que resistan el escrutinio.

> ⬅ [Anterior: 4.2 Métricas por área funcional](02-metricas-por-area-funcional.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.4 De la pregunta de negocio a la métrica](04-de-la-pregunta-de-negocio-a-la-metrica.md)

---

## El denominador: la decisión más importante de una tasa

Casi todas las métricas de negocio son **tasas**: un numerador dividido por un denominador. El numerador suele ser obvio (clientes perdidos, ingresos, defectos). El denominador es donde se esconde el diablo.

### El error clásico: denominador demasiado grande

> **Ejemplo:** tu SaaS tiene 10.000 usuarios registrados. Este mes se dieron de baja 300. Calculás churn = 300 / 10.000 = 3 %. Pero de esos 10.000, solo 4.000 pagaban una suscripción activa. Los otros 6.000 son usuarios de prueba gratis que ya expiró hace meses y que nunca van a volver.

El churn real sobre tu base de clientes que pagan es 300 / 4.000 = **7,5 %**. Reportar 3 % te da una falsa tranquilidad y esconde que tus clientes de pago se están yendo al doble de velocidad de lo que creías.

**Regla:** el denominador debe ser la población **en riesgo** del evento que estás midiendo. Si medís churn, el denominador son los clientes que podían irse. Si medís conversión, el denominador son los que efectivamente vieron la oferta. Si medís tasa de defectos, el denominador son las unidades producidas (no las almacenadas).

### El error simétrico: denominador demasiado chico

> **Ejemplo:** querés medir la tasa de apertura de tu newsletter. Enviaste 50.000 correos. 40.000 llegaron a bandeja de entrada; 10.000 rebotaron o fueron a spam. De los que llegaron, 8.000 fueron abiertos. Tasa de apertura = 8.000 / 50.000 = 16 %? No: la tasa de apertura se calcula sobre los que **recibieron** el correo: 8.000 / 40.000 = 20 %. Reportar 16 % te castiga por algo que no controlás (la entregabilidad del proveedor de email).

**Regla:** definí el denominador **antes** de calcular, documentalo, y usá siempre el mismo criterio. Si cambiás la definición a mitad de camino, perdés la comparabilidad histórica.

### Elegir el denominador correcto: guía práctica

| Lo que querés medir | Numerador típico | Población en riesgo (denominador correcto) |
|---|---|---|
| Churn mensual | Clientes que cancelaron en el mes | Clientes con suscripción activa al inicio del mes |
| Tasa de conversión de landing page | Personas que completaron el formulario | Personas que visitaron la landing page (no la home page del sitio) |
| Tasa de defectos en producción | Unidades defectuosas | Unidades producidas (no vendidas ni almacenadas) |
| Tasa de accidentes laborales | Accidentes reportados en el mes | Total de horas-trabajador del mes |
| Tasa de respuesta a encuesta | Encuestas completadas | Encuestas enviadas que efectivamente llegaron al destinatario |
| Tasa de rebote en sitio web | Sesiones de una sola página | Total de sesiones |

> **Ejemplo real:** Progressive Insurance no mide "siniestros por cliente". Mide "siniestros por cliente asegurado **con determinadas características de manejo**". Al segmentar el denominador por comportamiento real (qué tan brusco frena, qué tan rápido maneja), su modelo de riesgo es mucho más preciso que el de una aseguradora que solo mira edad y género. Ese denominador bien elegido es literalmente su ventaja competitiva.

---

## Segmentación: no promedies lo que no es homogéneo

Una métrica global es como la temperatura promedio de un país: incluye el desierto y la montaña nevada en el mismo número. No te sirve para decidir qué ropa ponerte. Para que una métrica sea accionable, necesitás **segmentarla**: dividirla en grupos que compartan características relevantes.

### Tipos de segmentación

| Tipo de segmento | Qué agrupa | Ejemplos de segmentos | Cuándo usarlo |
|---|---|---|---|
| **Cohorte** | Usuarios que comparten un evento en el mismo período | Cohorte de registro (todos los que se registraron en enero 2024), cohorte de primera compra | Para medir retención y comportamiento a lo largo del tiempo |
| **Canal** | Usuarios que llegaron por la misma fuente | Tráfico orgánico, Google Ads, Facebook, referidos, email | Para comparar CAC y calidad de clientes por canal |
| **Región / Geografía** | Usuarios en la misma ubicación | País, ciudad, zona de venta | Para detectar diferencias regionales en adopción o satisfacción |
| **Segmento de cliente** | Usuarios con características compartidas | Plan básico / premium, industria (B2B), frecuencia de compra | Para personalizar estrategia por tipo de cliente |
| **Comportamiento** | Usuarios que realizaron (o no) ciertas acciones | Usuarios que usaron la función X, usuarios que abandonaron el carrito | Para identificar qué comportamientos predicen conversión o churn |

### Análisis de cohortes: la segmentación más poderosa

Un **análisis de cohortes** sigue a grupos de usuarios que comparten una fecha de inicio común (registro, primera compra, instalación) y mide cómo evoluciona su comportamiento mes a mes.

> **Ejemplo — retención por cohorte:** medís el porcentaje de usuarios que vuelven a usar tu app en los meses siguientes a su registro. Agrupás a los usuarios por mes de registro y seguís a cada cohorte por separado:

```
             Mes 0   Mes 1   Mes 2   Mes 3   Mes 4
Cohorte Ene   100%    45%     32%     28%     25%
Cohorte Feb   100%    43%     30%     26%     
Cohorte Mar   100%    48%     35%             
Cohorte Abr   100%    40%                    
```

Cada fila es una cohorte; cada columna, un mes desde el registro. ¿Qué ves acá? Que la retención al segundo mes (Mes 1) se mantiene estable alrededor del 43-48 %. Eso es buena noticia: el producto no está empeorando. Si la cohorte de abril tuviera 25 % en Mes 1 en vez de 40 %, algo grave pasó en ese mes — tal vez una mala actualización de la app, o un cambio en el proceso de onboarding.

> **Trampa:** si en vez de esto calcularas un promedio simple de retención de todos los usuarios activos este mes, mezclarías cohortes viejas (ya filtradas, solo quedan los más fieles) con cohortes nuevas. El número promedio subiría artificialmente y te daría una falsa sensación de salud. Solo el análisis de cohortes revela la verdad.

### Cuidado al promediar tasas de grupos desiguales

> **Ejemplo — tasas de conversión por canal:**
>
> | Canal | Visitantes | Conversiones | Tasa de conversión |
> |---|---|---|---|
> | Google Ads | 10.000 | 200 | 2,0 % |
> | Email | 500 | 50 | 10,0 % |
> | Facebook | 5.000 | 100 | 2,0 % |

La tasa de conversión **global** es (200 + 50 + 100) / (10.000 + 500 + 5.000) = 350 / 15.500 = **2,26 %**. Hasta ahí, correcto: estás sumando numeradores y denominadores.

Pero si calculás el promedio simple de las tasas: (2,0 + 10,0 + 2,0) / 3 = **4,67 %**, estás diciendo que Email pesa lo mismo que Google Ads en el promedio, cuando Google Ads tiene 20 veces más visitantes. Ese 4,67 % es un número **falso**.

La lección: **nunca promedies tasas directamente a menos que los grupos tengan exactamente el mismo denominador**. Siempre reconstruí numerador y denominador totales, o usá un promedio ponderado por el denominador.

---

## La paradoja de Simpson: cuando la segmentación invierte la conclusión

La paradoja de Simpson ocurre cuando una tendencia que aparece en varios grupos de datos desaparece o **se invierte** cuando los grupos se combinan. Es una de las trampas más peligrosas en análisis de negocio, porque podés tomar la decisión exactamente opuesta a la correcta.

> **Ejemplo clásico — admisiones universitarias:**
>
> Una universidad recibe postulaciones a dos carreras, Ingeniería y Letras. Miramos la tasa de admisión por género:
>
> **Datos globales (sin segmentar):**
> | Género | Postulantes | Admitidos | Tasa |
> |---|---|---|---|
> | Hombres | 2.000 | 900 | 45,0 % |
> | Mujeres | 1.500 | 450 | 30,0 % |
>
> Conclusión aparente: la universidad admite más hombres que mujeres (45 % vs 30 %). ¿Discriminación?
>
> **Datos segmentados por carrera:**
> | Carrera | Género | Postulantes | Admitidos | Tasa |
> |---|---|---|---|---|
> | Ingeniería | Hombres | 1.500 | 600 | 40 % |
> | Ingeniería | Mujeres | 200 | 90 | **45 %** |
> | Letras | Hombres | 500 | 300 | 60 % |
> | Letras | Mujeres | 1.300 | 360 | **28 %** |
>
> En **cada carrera por separado**, las mujeres tienen una tasa de admisión **superior o comparable** a la de los hombres: en Ingeniería 45 % vs 40 %, y en Letras la diferencia se explica porque las mujeres aplican masivamente a la carrera más competitiva (Letras tiene una tasa global baja del 28 % porque recibe muchísimas postulaciones para pocas vacantes). Los hombres aplican mayoritariamente a Ingeniería, que es menos competitiva.

La paradoja ocurre porque el tamaño de los grupos (hombres vs mujeres en cada carrera) es muy desigual, y la tasa de admisión de cada carrera es distinta. Al juntar todo, la composición desigual distorsiona el resultado global.

> **Ejemplo de negocio — retención de clientes:**
>
> Tu empresa lanzó un nuevo plan de fidelización. Comparás la retención de clientes antes y después del lanzamiento:
>
> | | Clientes totales | Retenidos | Retención |
> |---|---|---|---|
> | Antes del plan | 10.000 | 8.000 | 80 % |
> | Después del plan | 12.000 | 9.900 | 82,5 % |
>
> ¡Éxito! La retención subió 2,5 puntos. Pero segmentemos por antigüedad del cliente:
>
> | | Clientes nuevos (< 1 año) | Retenidos nuevos | Clientes antiguos (> 1 año) | Retenidos antiguos |
> |---|---|---|---|---|
> | Antes del plan | 2.000 | 1.200 (60 %) | 8.000 | 6.800 (85 %) |
> | Después del plan | 6.000 | 3.900 (65 %) | 6.000 | 5.100 (85 %) |
>
> La retención subió globalmente **no** porque el plan funcione mejor, sino porque después del lanzamiento tuviste una camada enorme de clientes nuevos (6.000), que tienen una retención naturalmente más baja (65 %) pero más alta que la camada anterior de nuevos (60 %). La retención de los clientes antiguos no cambió (85 % en ambos períodos). El plan no movió la aguja: la mejora aparente fue un efecto de composición.

### Cómo protegerte de la paradoja de Simpson

1. **Segmentá siempre.** Antes de aceptar una conclusión global, preguntá: ¿esto se mantiene si lo miro por cohorte, por canal, por región, por tipo de cliente?
2. **Identificá la variable oculta.** En los ejemplos, la variable que distorsiona es el tamaño desigual de los subgrupos combinado con tasas base distintas. Preguntate: ¿hay alguna variable que haga que los grupos no sean comparables?
3. **No te cases con el primer número.** Si una métrica global muestra un resultado sorprendente (muy bueno o muy malo), desconfiá. Desarmala en segmentos y volvé a calcular.

---

## Definiendo una métrica desde cero: checklist de diseño

Cuando necesites crear una métrica nueva para tu negocio, seguí esta lista. Cada paso te protege de una trampa distinta:

### 1. Definí el propósito

¿Qué decisión va a informar esta métrica? Si no podés responder esto en una oración, no crees la métrica — o corre el riesgo de ser de vanidad.

> **Bien:** "Esta métrica me va a decir si el nuevo proceso de onboarding está reduciendo el tiempo que tarda un cliente en hacer su primera compra."

> **Mal:** "Esta métrica mide cosas."

### 2. Especificá numerador y denominador con precisión quirúrgica

No alcanza con decir "churn rate". Tenés que definir:

- **Numerador:** ¿clientes que cancelaron, clientes que no renovaron, o clientes que no usaron el producto en 90 días?
- **Denominador:** ¿clientes al inicio del mes, promedio del mes, o clientes que estaban en riesgo de irse?
- **Período:** ¿mensual, trimestral, anual?
- **Condiciones de borde:** ¿un cliente que se da de baja y se vuelve a registrar en el mismo mes cuenta como churn? ¿Un cliente con suscripción pausada?

La regla de oro: **dos analistas distintos deberían llegar al mismo número aplicando tu definición al mismo dataset**. Si hay margen para interpretar, la métrica está mal definida.

### 3. Elegí la segmentación relevante

¿Por qué dimensiones vale la pena desglosar esta métrica? No segmentes por todo — segmentá por lo que podría cambiar la interpretación o la acción:

- Si medís ingresos, segmentá por línea de producto y por región.
- Si medís churn, segmentá por cohorte y por plan.
- Si medís conversión, segmentá por canal de adquisición y por dispositivo (mobile vs desktop).

### 4. Decidí la frecuencia de medición

¿Esta métrica se mide a diario, semanal, mensual? La frecuencia depende de cuán rápido podés actuar sobre ella:

- **Diario:** métricas operativas (ventas del día, uptime del servidor, tickets abiertos).
- **Semanal:** métricas tácticas (leads generados, tasa de respuesta de campañas).
- **Mensual:** métricas estratégicas (MRR, churn, NPS, margen neto).

### 5. Documentá la definición

Creá un diccionario de métricas. Sí, es aburrido. Sí, va a salvarte cuando dentro de seis meses alguien te pregunte "¿esto cómo lo calculamos?" y vos ya no te acuerdes.

| Campo | Ejemplo |
|---|---|
| Nombre | Monthly Churn Rate |
| Propósito | Medir el porcentaje de clientes de pago que cancelan su suscripción cada mes |
| Numerador | Clientes que cancelaron su suscripción en el mes calendario |
| Denominador | Clientes con suscripción activa el día 1 del mes a las 00:00 UTC |
| Excluye | Clientes en período de prueba gratuita, cuentas suspendidas, clientes que cancelaron y reactivaron en el mismo mes |
| Frecuencia | Mensual, calculado el día 2 de cada mes |
| Segmentaciones | Por plan (Básico/Pro/Enterprise), por cohorte de registro, por región |
| Dueño | Equipo de Data, consultas a análisis@empresa.com |

---

## El concepto de "deaveraging" (despromediar)

Capital One acuñó el término *deaveraging* para describir su estrategia analítica central. La idea es simple y poderosa: **no tomes decisiones sobre el cliente promedio, porque el cliente promedio no existe.** Desagregá cada métrica hasta el nivel más granular posible donde todavía puedas actuar.

> **Ejemplo — riesgo crediticio:** un banco tradicional mira el FICO score y dice: "clientes con score menor a 620 son de alto riesgo, no les prestamos". Capital One desagrega: dentro de los scores bajos, ¿hay subgrupos que pagan mejor que lo que su score sugiere? Tal vez clientes con score 600 pero que llevan 10 años en el mismo empleo y tienen poca deuda rotativa son buen riesgo. Al "despromediar" la categoría de "score bajo", Capital One encuentra clientes rentables que la competencia rechaza.

> **Ejemplo — marketing:** tu tasa de apertura de email es 22 %. "Despromediás" por tipo de cliente: clientes que compraron en los últimos 30 días tienen 38 % de apertura; los que no compraron hace más de 6 meses tienen 9 %. Conclusión: no mandes el mismo email a todos. A los recientes, mandales ofertas de cross-sell. A los inactivos, mandales una campaña de reactivación con un descuento agresivo — o no les mandes nada y ahorrate el costo.

---

## Resumen de la sección

- El **denominador** de una tasa debe ser la población en riesgo del evento que medís. Un denominador incorrecto produce métricas que mienten.
- **Segmentar** es obligatorio, no opcional. Las métricas globales esconden diferencias que importan.
- El **análisis de cohortes** es la herramienta más poderosa para entender retención y comportamiento en el tiempo.
- **Nunca promedies tasas** de grupos con distinto tamaño. Reconstruí numerador y denominador totales.
- La **paradoja de Simpson** puede hacer que una conclusión se invierta al segmentar. Siempre revisá métricas globales sospechosas desglosándolas.
- **Documentá** la definición exacta de cada métrica. Dos analistas con los mismos datos deben llegar al mismo número.
- **Despromediá** (*deaverage*): las decisiones sobre el "cliente promedio" son decisiones sobre nadie.

---

En la próxima sección vas a aprender a traducir un objetivo vago de negocio ("crecer", "mejorar", "retener") en métricas concretas, medibles y con dueño.

---
⬅ [Anterior: 4.2 Métricas por área funcional](02-metricas-por-area-funcional.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.4 De la pregunta de negocio a la métrica](04-de-la-pregunta-de-negocio-a-la-metrica.md)

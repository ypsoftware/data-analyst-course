# 4.2: Métricas por área funcional

Ahora que sabés qué es un KPI y cómo distinguirlo de una métrica decorativa, vamos a recorrer las cinco áreas funcionales principales de una empresa. En cada una vas a encontrar:

- Las **métricas clave** que usan los analistas de esa área.
- **Por qué se usan** (qué pregunta de negocio responden).
- **Ejemplos concretos** con números para que no quede abstracto.

El objetivo no es que te memorices 30 siglas. Es que cuando un gerente de marketing te diga "necesito bajar el CAC", sepas exactamente qué significa, cómo se calcula y por qué le importa.

> ⬅ [Anterior: 4.1 Qué es un KPI](01-que-es-un-kpi.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.3 Diseñar y segmentar una métrica](03-disenar-y-segmentar-una-metrica.md)

---

## Marketing — el costo de conseguir clientes

Marketing gasta plata para atraer personas. La pregunta fundamental es: **¿esa plata rinde?**

### CAC — Costo de Adquisición de Cliente

**Definición:** cuánto te cuesta en marketing y ventas conseguir un cliente nuevo.

```
CAC = Gasto total en marketing y ventas en un período / Clientes nuevos adquiridos en ese período
```

> **Ejemplo:** en marzo gastaste $50.000 entre anuncios, ferias y salarios del equipo comercial. Conseguiste 200 clientes nuevos. Tu CAC de marzo fue $50.000 / 200 = **$250 por cliente**.

¿Es bueno o malo? Depende. Si cada cliente te genera $300 de ganancia en su primer año, un CAC de $250 es aceptable. Si te genera $100, estás perdiendo plata con cada cliente que adquirís. Por eso el CAC nunca se analiza solo — siempre se compara contra el **LTV** (valor de vida del cliente, que vemos más abajo).

> **Regla general sana:** LTV debería ser al menos 3 veces el CAC. Si LTV / CAC = 1, estás empatando. Si LTV / CAC < 1, cada cliente nuevo te hunde más.

### ROAS — Retorno sobre Inversión Publicitaria

**Definición:** cuántos pesos de ingreso generaste por cada peso gastado en publicidad.

```
ROAS = Ingresos atribuibles a una campaña / Costo de esa campaña
```

> **Ejemplo:** pusiste $10.000 en Google Ads para una campaña. Los clientes que llegaron por esa campaña compraron $45.000 en productos. Tu ROAS es $45.000 / $10.000 = **4,5** (o 4,5x, o 450 %). Por cada peso que pusiste, recuperaste 4,5.

No confundas ROAS con ROI. El ROI considera la ganancia neta (ingresos menos costo de producto, envío, etc.). El ROAS solo mira ingresos brutos contra costo publicitario. Es más "superficial" pero más rápido de calcular.

### Tasa de conversión (CVR — Conversion Rate)

**Definición:** qué porcentaje de las personas que vieron tu oferta efectivamente hicieron lo que esperabas (comprar, registrarse, descargar).

```
Tasa de conversión = (Usuarios que completaron la acción deseada / Usuarios que vieron la oferta) × 100
```

> **Ejemplo:** 5.000 personas entraron a tu landing page esta semana. 150 completaron el formulario de registro. Tu tasa de conversión es (150 / 5.000) × 100 = **3 %**.

La tasa de conversión es el "termómetro" del marketing digital. Si cambia, algo pasó: el anuncio, la página, la oferta, el precio, o la competencia. Una caída del 3 % al 1,8 % en una semana merece investigación inmediata.

### CTR — Click-Through Rate

**Definición:** qué porcentaje de personas que vieron tu anuncio hicieron clic en él.

```
CTR = (Clics en el anuncio / Impresiones del anuncio) × 100
```

> **Ejemplo:** tu banner se mostró 100.000 veces (impresiones). Recibió 800 clics. CTR = (800 / 100.000) × 100 = **0,8 %**.

Un CTR bajo puede significar que el anuncio no es relevante para la audiencia, que el diseño no llama la atención, o que la plataforma está mal elegida.

### CPA — Costo por Adquisición (o Costo por Acción)

**Definición:** cuánto pagás por cada usuario que completa una acción específica (no necesariamente una compra — puede ser un registro, una descarga, un lead).

A veces se usa CPA como sinónimo de CAC, pero la distinción útil es: **CPA mide el costo de cualquier acción deseada; CAC mide específicamente el costo de un cliente nuevo que ya pagó.**

```
CPA = Costo de la campaña / Usuarios que completaron la acción
```

> **Ejemplo:** gastaste $5.000 en una campaña de Facebook Ads para conseguir registros en tu webinar. Se registraron 400 personas. CPA = $5.000 / 400 = **$12,50 por registro**. Ahora la pregunta es: de esos 400, ¿cuántos eventualmente compran? Si compran 40, tu CAC real es $5.000 / 40 = $125. El CPA de $12,50 fue un paso intermedio.

---

## Producto — ¿la gente usa y se queda?

Una vez que adquiriste un cliente, la pregunta cambia: **¿está usando el producto? ¿Va a seguir usándolo?**

### DAU, WAU, MAU — Usuarios Activos Diarios, Semanales, Mensuales

**Definición:** cantidad de usuarios únicos que realizaron una acción significativa en el producto en un día (DAU), una semana (WAU) o un mes (MAU).

Qué cuenta como "activo" depende del producto. En Spotify, es alguien que reprodujo al menos una canción. En una app de banca, es alguien que abrió la app y vio su saldo. En Slack, es alguien que mandó al menos un mensaje. Si no definís "activo" con precisión, el número no significa nada.

> **Ejemplo:** tu app de fitness tuvo 12.000 usuarios que registraron al menos un entrenamiento en enero (MAU). De esos, 4.000 lo hicieron en la última semana de enero (WAU). Y 800 lo hicieron ayer (DAU).

### Relación DAU/MAU — "Stickiness"

**Definición:** qué proporción de tus usuarios mensuales usan el producto a diario. Mide qué tan "pegajoso" o adictivo es tu producto.

```
Stickiness = DAU / MAU
```

> **Ejemplo:** tu app tiene 800 DAU y 12.000 MAU. Stickiness = 800 / 12.000 = **0,067** (6,7 %). Esto significa que el usuario promedio usa la app unos 2 días al mes (30 × 0,067 ≈ 2 días). ¿Es bueno? Depende de la categoría. Una app de citas con 6,7 % de stickiness está bien — la gente no busca pareja todos los días. Una app de mensajería con 6,7 % está muerta — WhatsApp tiene stickiness arriba del 50 %.

Valores de referencia aproximados (varían por industria):
- Redes sociales: 50 %+ (la gente las abre casi todos los días).
- Apps de productividad (email, calendario): 30-40 %.
- E-commerce: 5-10 % (la gente no compra todos los días).
- Banca: 20-30 %.

### Retención y Churn Rate

**Definición — Tasa de retención:** qué porcentaje de los clientes que tenías al inicio de un período siguen siéndolo al final.

```
Tasa de retención = (Clientes al final del período − Clientes nuevos en el período) / Clientes al inicio del período × 100
```

**Definición — Churn rate (tasa de abandono o fuga):** el complemento de la retención. Qué porcentaje de clientes se fueron.

```
Churn rate = 100 % − Tasa de retención
```

> **Ejemplo:** empezás enero con 1.000 clientes. En enero se fueron 50 y entraron 120 nuevos. Terminás enero con 1.070 clientes. Retención = (1.070 − 120) / 1.000 × 100 = 950 / 1.000 × 100 = **95 %**. Churn rate = **5 %** mensual.

Un churn del 5 % mensual no suena grave, pero anualizado es devastador: (1 − 0,05)^12 = 0,54. Al cabo de un año, sin clientes nuevos, te queda el **54 %** de tus clientes originales. Perdiste casi la mitad.

> **Regla:** medí el churn en la unidad de tiempo que sea relevante para tu negocio (mensual para suscripciones, semanal para juegos mobile, anual para seguros). Un churn "bajo" en una unidad chica puede ser catastrófico anualizado.

### NPS — Net Promoter Score

**Definición:** mide la probabilidad de que un cliente te recomiende. Se calcula con una sola pregunta: *"En una escala del 0 al 10, ¿qué tan probable es que recomiendes nuestro producto a un amigo o colega?"*

Los clientes se clasifican en tres grupos:
- **Promotores (9-10):** fans. Te recomiendan, vuelven a comprar.
- **Pasivos (7-8):** satisfechos pero sin entusiasmo. Se pueden ir si aparece algo mejor.
- **Detractores (0-6):** insatisfechos. Pueden dañar tu marca con boca a boca negativo.

```
NPS = % Promotores − % Detractores
```

> **Ejemplo:** encuestaste a 200 clientes. 110 te pusieron 9 o 10 (55 %), 50 te pusieron 7 u 8 (25 %), y 40 te pusieron 6 o menos (20 %). NPS = 55 % − 20 % = **35**.

El NPS va de −100 (todos detractores) a +100 (todos promotores). Se considera:
- Arriba de 50: excelente.
- Entre 30 y 50: bueno.
- Entre 0 y 30: aceptable.
- Negativo: tenés un problema serio.

> **Cuidado:** el NPS es una métrica emocional, no predictiva por sí sola. Un NPS alto no garantiza que los clientes no se vayan si aparece un competidor más barato. Complementalo con datos de comportamiento real (retención, frecuencia de uso) para tener la foto completa.

### Time-to-Value (TTV)

**Definición:** cuánto tiempo tarda un cliente nuevo desde que se registra hasta que experimenta el valor central del producto (el momento "ajá").

> **Ejemplo:** en una herramienta de análisis de datos, el valor central es "el usuario generó su primer dashboard con datos propios". Si un usuario se registra, conecta su base de datos, y en 8 minutos ya está viendo su primer gráfico, el TTV es bajo y eso es excelente. Si tarda 3 días en lograrlo, muchos usuarios van a abandonar antes de llegar.

TTV es un KPI leading para retención. Si el TTV baja, la retención tiende a subir, porque los usuarios "entienden el producto" más rápido y se quedan.

---

## Ventas — el pipeline de ingresos

El equipo de ventas convierte interesados en clientes que pagan. Sus métricas giran alrededor del **pipeline**: el flujo de oportunidades desde el primer contacto hasta la firma del contrato.

### Pipeline y Win Rate

El pipeline de ventas se visualiza como un embudo:

```mermaid
flowchart TD
    L["📥 Leads generados<br/>1.000"] -->|"40%"| LC["🔍 Leads calificados<br/>400"]
    LC -->|"37.5%"| OP["💬 Oportunidades<br/>150"]
    OP -->|"53%"| PR["📝 Propuestas enviadas<br/>80"]
    PR -->|"50%"| CE["✅ Cerradas<br/>40"]
    L -.->|"tasa global: 4%"| CE
```

En cada etapa, un porcentaje avanza a la siguiente. Ese porcentaje se llama **tasa de conversión de etapa**. El producto de todas las tasas de etapa te da la **tasa de conversión total**.

**Win rate** (tasa de cierre) es el porcentaje de oportunidades que terminan en venta:

```
Win rate = (Oportunidades cerradas como ganadas / Total de oportunidades trabajadas) × 100
```

> **Ejemplo:** este trimestre trabajaste 80 propuestas formales. Cerraste 40. Win rate = (40 / 80) × 100 = **50 %**.

### Ciclo de venta

**Definición:** tiempo promedio que tarda una oportunidad desde el primer contacto hasta el cierre (ganado o perdido).

> **Ejemplo:** si tus 40 ventas de este trimestre tardaron en promedio 45 días desde el primer contacto hasta la firma, tu ciclo de venta es de **45 días**.

Un ciclo de venta largo no es necesariamente malo (vender un avión tarda más que vender un café), pero si se está alargando trimestre a trimestre, es una señal de alerta: o tu proceso se burocratizó, o los clientes están más indecisos, o tu producto ya no resuelve un dolor tan urgente.

### ARR y MRR — Ingreso Recurrente Anual y Mensual

Estas son las métricas estrella de cualquier negocio por suscripción (SaaS, streaming, membresías).

- **MRR (Monthly Recurring Revenue):** ingreso predecible que entra cada mes por suscripciones.
- **ARR (Annual Recurring Revenue):** MRR × 12, o la suma de todos los contratos anuales.

> **Ejemplo:** tenés 200 clientes. 150 pagan $50/mes (MRR = $7.500). 50 pagan $500/año, que equivale a $500/12 = $41,67/mes (MRR = $2.083). MRR total = $9.583. ARR = $9.583 × 12 = **$114.996** (o también 150 × $50 × 12 + 50 × $500 = $90.000 + $25.000 = $115.000; la diferencia es redondeo).

### LTV — Valor de Vida del Cliente

**Definición:** cuánto ingreso (o ganancia) esperás que genere un cliente durante toda su relación con tu empresa.

```
LTV = Ingreso promedio por cliente por período × Vida promedio del cliente en períodos
```

La "vida promedio" se calcula como 1 / churn rate. Si tu churn mensual es 5 %, la vida promedio es 1 / 0,05 = 20 meses.

> **Ejemplo:** tu cliente promedio paga $100/mes. Tu churn mensual es 5 %. LTV = $100 × (1 / 0,05) = $100 × 20 = **$2.000**. Este cliente, en promedio, te va a dejar $2.000 antes de irse.

El LTV es la métrica más importante para decidir cuánto podés gastar en adquirir clientes. Si tu LTV es $2.000, podés permitirte un CAC de hasta ~$600 y todavía mantener la relación sana de 3:1. Si tu LTV es $200, un CAC de $250 te está matando.

---

## Finanzas — la salud del negocio

Finanzas mira el negocio como un todo. No le importa una campaña individual: le importa si la empresa es rentable, líquida y sostenible.

### Margen bruto y margen neto

**Margen bruto:** qué porcentaje de cada peso de venta queda después de pagar el costo directo de producir lo que vendiste.

```
Margen bruto = (Ingresos − Costo de bienes vendidos) / Ingresos × 100
```

**Margen neto:** qué porcentaje queda después de pagar **todos** los costos (directos + indirectos + impuestos + intereses).

```
Margen neto = Ganancia neta / Ingresos × 100
```

> **Ejemplo:** vendiste $1.000.000 en productos. Fabricarlos te costó $400.000 (materia prima, mano de obra directa). El margen bruto es ($1.000.000 − $400.000) / $1.000.000 × 100 = **60 %**. Pero además pagaste $300.000 en salarios administrativos, alquiler, marketing y otros gastos. Ganancia antes de impuestos: $300.000. Después de impuestos (digamos 30 %): $210.000. Margen neto: $210.000 / $1.000.000 × 100 = **21 %**.

### EBITDA

**Definición:** *Earnings Before Interest, Taxes, Depreciation, and Amortization*. En cristiano: ganancia operativa antes de restar lo que no depende de la operación del negocio en sí (intereses de deuda, impuestos, y la depreciación contable de activos).

El EBITDA se usa para comparar la rentabilidad operativa de empresas sin que las diferencias en estructura de financiamiento (deuda) o en regímenes impositivos distorsionen la comparación.

> **Ejemplo:** dos fábricas idénticas generan $500.000 de ganancia operativa. Pero una se financió con deuda y paga $100.000 de intereses al año; la otra se financió con capital propio y no paga intereses. La ganancia neta de la primera es menor, pero su operación es igual de rentable. El EBITDA ($500.000 en ambas) refleja eso.

### ROI — Retorno sobre la Inversión

**Definición:** cuánta ganancia generó una inversión respecto a cuánto costó.

```
ROI = (Ganancia de la inversión − Costo de la inversión) / Costo de la inversión × 100
```

> **Ejemplo:** invertiste $50.000 en mejorar el sistema de logística. En un año, los costos de envío bajaron $80.000. ROI = ($80.000 − $50.000) / $50.000 × 100 = **60 %**.

El ROI es transversal: aplica a marketing (¿rindió la campaña?), a tecnología (¿valió la pena el nuevo software?), a contrataciones (¿el nuevo vendedor generó más de lo que cuesta?). Es la métrica universal de "¿esto fue buen negocio?".

### Período de recuperación (payback period)

**Definición:** cuánto tiempo tarda una inversión en pagarse a sí misma con los flujos que genera.

```
Período de recuperación = Inversión inicial / Flujo de caja anual generado
```

> **Ejemplo:** compraste una máquina por $120.000 que te ahorra $40.000 al año en costos operativos. Período de recuperación = $120.000 / $40.000 = **3 años**. En 3 años la máquina se pagó sola; del cuarto año en adelante, todo es ganancia.

---

## Operaciones — eficiencia y calidad

Operaciones se enfoca en qué tan bien funcionan los procesos internos. Sus métricas tienen que ver con velocidad, volumen y errores.

### Throughput (rendimiento o tasa de producción)

**Definición:** cuántas unidades procesa el sistema por unidad de tiempo.

> **Ejemplo:** una fábrica produce 2.400 botellas en un turno de 8 horas. Throughput = 2.400 / 8 = **300 botellas por hora**.

### Lead time (tiempo de ciclo)

**Definición:** tiempo total desde que entra un pedido o tarea hasta que se entrega terminado.

> **Ejemplo:** un cliente hace un pedido el lunes a las 10:00. El pedido se entrega el viernes a las 15:00. Lead time = **4 días y 5 horas** (o 101 horas si medís en horas hábiles).

Lead time incluye tiempo de espera + tiempo de procesamiento. En muchos procesos, el tiempo de espera es el 80-90 % del lead time total. Reducir esperas suele ser más fácil y barato que acelerar el procesamiento en sí.

### Tasa de defectos

**Definición:** qué porcentaje de las unidades producidas tienen algún defecto.

```
Tasa de defectos = (Unidades defectuosas / Total de unidades producidas) × 100
```

> **Ejemplo:** produjiste 10.000 tornillos este mes. 150 no pasaron el control de calidad. Tasa de defectos = (150 / 10.000) × 100 = **1,5 %**.

En operaciones de alta precisión (farmacéutica, aeroespacial), esta métrica se mide en "defectos por millón de oportunidades" (DPMO) porque los porcentajes son demasiado chicos. En el contexto de Six Sigma, 3,4 DPMO es el estándar de excelencia.

### SLA — Service Level Agreement (Acuerdo de Nivel de Servicio)

**Definición:** porcentaje de veces que un servicio cumplió con el estándar acordado (tiempo de respuesta, disponibilidad, etc.).

```
Cumplimiento SLA = (Incidentes resueltos dentro del plazo acordado / Total de incidentes) × 100
```

> **Ejemplo:** tu centro de atención promete resolver el 90 % de las consultas en menos de 24 horas. Este mes tuviste 500 consultas; 460 se resolvieron en menos de 24 horas. Cumplimiento SLA = (460 / 500) × 100 = **92 %**. Vas bien. Si hubieras resuelto solo 430, sería 86 % — abajo de lo prometido, y eso es un problema.

---

## Tabla resumen: métricas por área

| Área | Métrica | Fórmula resumida | ¿Qué responde? |
|---|---|---|---|
| **Marketing** | CAC | Gasto marketing / Clientes nuevos | ¿Cuánto cuesta conseguir un cliente? |
| | ROAS | Ingreso campaña / Costo campaña | ¿Rindió la publicidad? |
| | CVR | Conversiones / Visitantes | ¿La oferta convence? |
| | CTR | Clics / Impresiones | ¿El anuncio llama la atención? |
| | CPA | Costo campaña / Acciones | ¿Cuánto pago por cada lead/registro? |
| **Producto** | DAU/MAU | DAU / MAU | ¿El producto es adictivo? |
| | Churn rate | Clientes perdidos / Clientes iniciales | ¿Cuántos se van? |
| | NPS | %Promotores − %Detractores | ¿Me recomendarían? |
| | TTV | Tiempo hasta primer valor | ¿El usuario entiende rápido el producto? |
| **Ventas** | Win rate | Cerradas / Oportunidades | ¿Cuántas propuestas convierto? |
| | Ciclo de venta | Tiempo promedio primer contacto → cierre | ¿Cuánto tardo en cerrar? |
| | MRR/ARR | Suma de suscripciones mensuales/anuales | ¿Cuánto ingreso recurrente tengo? |
| | LTV | Ingreso promedio × 1/churn | ¿Cuánto vale un cliente en total? |
| **Finanzas** | Margen bruto | (Ingresos − COGS) / Ingresos | ¿Qué tan rentable es lo que vendo? |
| | Margen neto | Ganancia neta / Ingresos | ¿Qué queda al final de todo? |
| | EBITDA | Ganancia operativa + Depr. + Amort. | ¿Qué tan rentable es la operación pura? |
| | ROI | (Ganancia − Inversión) / Inversión | ¿Valió la pena la inversión? |
| | Payback | Inversión / Flujo anual | ¿En cuánto tiempo recupero la plata? |
| **Operaciones** | Throughput | Unidades / Tiempo | ¿A qué velocidad produzco? |
| | Lead time | Tiempo entrada → salida | ¿Cuánto tarda un pedido de punta a punta? |
| | Tasa defectos | Defectuosos / Total | ¿Qué tan bien produzco? |
| | SLA | Cumplidos / Total × 100 | ¿Cumplo lo que prometo? |

---

## Un error frecuente: medir todo

Un gerente nuevo que acaba de descubrir la analítica quiere medir las 22 métricas de la tabla, más 15 más que encontró en internet. Esto es un error.

Davenport es claro: los competidores analíticos no miden "todo lo que se puede medir". Eligen una **capacidad distintiva** —aquello en lo que su estrategia dice que tienen que ser los mejores— y concentran sus métricas ahí.

- Si competís por precio bajo, tus métricas clave van a ser de operaciones y eficiencia (throughput, tasa de defectos, margen bruto).
- Si competís por experiencia de cliente, tus métricas clave van a ser de producto (NPS, retención, churn, TTV).
- Si competís por innovación, tus métricas clave van a medir velocidad de lanzamiento y adopción de nuevas funcionalidades.

Las otras áreas también se miden, pero con menos granularidad. No necesitás un dashboard de 40 gráficos. Necesitás 5 a 7 KPIs que realmente muevan la aguja de tu estrategia.

> **Ejemplo:** Marriott International compite en revenue management — optimizar el precio de cada habitación para maximizar ingreso sin dejar cuartos vacíos. Su métrica estrella es *revenue opportunity*: qué porcentaje del ingreso óptimo teórico está capturando. Pasó del 83 % al 91 % en dos años enfocándose obsesivamente en esa métrica. No mide 100 cosas: mide una cosa muy bien, y las demás son soporte.

---

En la próxima sección vas a aprender a diseñar métricas desde cero y a segmentarlas correctamente para no caer en promedios engañosos.

---
⬅ [Anterior: 4.1 Qué es un KPI](01-que-es-un-kpi.md) &nbsp; | &nbsp; ▶ [Siguiente: 4.3 Diseñar y segmentar una métrica](03-disenar-y-segmentar-una-metrica.md)

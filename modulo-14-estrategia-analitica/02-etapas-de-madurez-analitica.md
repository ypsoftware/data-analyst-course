# 14.2: Etapas de madurez analítica

En la sección anterior viste qué ingredientes necesita una empresa para competir con datos (DELTA). Ahora vamos a ver cómo se progresa de no tener nada a ser un competidor analítico. Porque nadie pasa de cero a Google en un año: es una evolución, no un salto.

Davenport y Harris identificaron **cinco etapas de madurez analítica**, que funcionan como un mapa de ruta. No son casilleros rígidos; son descripciones de comportamientos típicos. Una misma empresa puede estar en etapa 3 en marketing y en etapa 1 en recursos humanos. Pero el camino general es este.

> ⬅ [Anterior: 14.1 El modelo DELTA](01-el-modelo-delta.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.3 Trabajar con datos y con la gerencia](03-trabajar-con-datos-y-con-la-gerencia.md)

---

## El mapa de ruta completo

| Etapa | Nombre | Qué significa | Cuánto tarda |
|---|---|---|---|
| 1 | **Pre-requisitos** | Sin datos de calidad ni apoyo ejecutivo. Ni siquiera estás listo para arrancar. | Indefinido hasta resolver lo básico |
| 2 | **Desvío "probalo"** | Proyectos locales, chicos, para demostrar que la analítica sirve. | 1 a 3 años |
| 3 | **Aspiraciones analíticas** | Un ejecutivo sponsor compra la visión. Primer proyecto grande en la capacidad distintiva. | Pocos meses a 2 años |
| 4 | **Empresas analíticas** | Capacidad analítica de clase mundial a escala empresarial. Cultura de experimentación. | Varios años |
| 5 | **Competidores analíticos** | La analítica *es* la estrategia. Barrera competitiva difícil de copiar. | Estado continuo, siempre evolucionando |

```mermaid
flowchart TD
    subgraph PREGUNTAS["Niveles de preguntas que responde"]
        direction LR
        PRE["🔮 Prescriptiva<br/>¿Qué deberíamos hacer?"]
        PRED["🔭 Predictiva<br/>¿Qué va a pasar?"]
        DIAG["🔍 Diagnóstica<br/>¿Por qué pasó?"]
        DESC["📋 Descriptiva<br/>¿Qué pasó?"]
        PRE --- PRED --- DIAG --- DESC
    end
    subgraph ETAPAS["Etapas de madurez"]
        direction LR
        E5["5️⃣ Competidor<br/>analítico<br/>la analítica ES<br/>la estrategia"] -->|"evoluciona"| E4["4️⃣ Empresa<br/>analítica<br/>capacidad de<br/>clase mundial"] -->|"invierte"| E3["3️⃣ Aspiraciones<br/>analíticas<br/>sponsor +<br/>primer proyecto"] -->|"demuestra<br/>valor"| E2["2️⃣ Desvío<br/>probalo<br/>proyectos locales<br/>1 a 3 años"] -->|"resuelve<br/>lo básico"| E1["1️⃣ Pre-requisitos<br/>ni datos ni<br/>apoyo ejecutivo"]
    end
```

Veamos cada una en detalle.

## Etapa 1: Pre-requisitos — "ni siquiera empezamos"

En esta etapa, la empresa ni siquiera tiene las condiciones mínimas para hacer analítica. Los dos pre-requisitos básicos son:

1. **Datos transaccionales de calidad**: si tus sistemas no registran consistentemente lo que pasa en el negocio, no hay nada que analizar. Dow Chemical instaló uno de los primeros sistemas SAP en Estados Unidos a fines de los 80, pero no empezó iniciativas analíticas serias hasta años después, cuando había acumulado suficientes datos transaccionales limpios.

2. **Ejecutivos predispuestos a decidir con datos**: si el equipo directivo se enorgullece de decidir "por instinto" y desconfía de los números, cualquier iniciativa analítica será táctica, aislada y de impacto limitado.

> **Ejemplo concreto:** Una empresa del sector público que Davenport investigó tenía estas barreras típicas de etapa 1: datos de mala calidad, sistemas que no se hablaban entre sí, y cero interés de los directivos en la analítica. No tenía sentido hablar de machine learning cuando no podían ni responder "¿cuántos empleados tenemos?" con una cifra confiable.

**¿Cómo salir de etapa 1?** Primero arreglar los datos transaccionales. Después, encontrar aunque sea un ejecutivo que esté dispuesto a probar. Si no hay nadie en la cima, buscar un sponsor en un área funcional (marketing, finanzas, operaciones) que quiera mejorar sus decisiones con datos.

## La bifurcación: ¿a toda máquina o paso a paso?

Al salir de etapa 1, la empresa enfrenta una decisión crucial. Davenport la llama "el momento de la verdad". Hay dos caminos:

### Camino A: "A toda máquina" (*Full Steam Ahead*)

Si el CEO (o un ejecutivo del más alto nivel) está **apasionado y comprometido** con la analítica, la empresa puede tomar la vía rápida. Esto es lo que hicieron:
- **Amazon**: Jeff Bezos la fundó con analítica en el ADN, desde recomendaciones de productos hasta logística.
- **Capital One**: Rich Fairbank construyó el banco alrededor de "information-based strategy".
- **Caesars**: Gary Loveman transformó una cadena de casinos tradicional en un competidor analítico.

En este camino, la analítica se aplica directamente a la capacidad distintiva, con métricas de desempeño organizacional (crecimiento de ingresos, rentabilidad, valor para el accionista). Los recursos son empresariales desde el día uno.

> **Ejemplo concreto:** Cuando Loveman llegó a Caesars, no empezó con un proyectito piloto en un solo casino. Cambió la estructura de reporte para que todos los gerentes de propiedad le reportaran directamente a él, eliminó los feudos locales, e impuso que los programas de marketing y lealtad se implementaran de forma idéntica en todas las propiedades. Sin ese poder centralizado, la analítica de clientes multi-propiedad no habría funcionado.

El camino "a toda máquina" es más rápido, más barato a largo plazo y produce mayores beneficios. Pero Davenport encontró **pocas empresas dispuestas a tomarlo**. La mayoría carece del liderazgo necesario.

### Camino B: Desvío "probalo" (*Prove-It Detour*) — Etapa 2

Si no tenés un CEO apasionado por los datos, tu única opción es demostrar el valor de la analítica con proyectos chicos y locales. Es un camino más lento (agrega 1 a 3 años), pero tiene ventajas: acumulás evidencia empírica de que la analítica funciona en *tu* contexto específico.

Los pasos en etapa 2 son simples:
1. Encontrar un sponsor y un problema de negocio que se beneficie de analítica.
2. Implementar un proyecto chico, localizado, que produzca beneficios medibles.
3. Documentar los beneficios y compartirlos con gente clave.
4. Repetir hasta acumular experiencia y sponsors suficientes para dar el salto.

La diferencia con el camino rápido es de escala, alcance y patrocinio:

| Aspecto | A toda máquina | Probalo |
|---|---|---|
| Sponsor | CEO o alta dirección general | Gerente funcional (marketing, finanzas, etc.) |
| Alcance del problema | Estratégico / capacidad distintiva | Local, táctico, donde haya un sponsor |
| Métrica de éxito | Desempeño organizacional (ingresos, rentabilidad) | ROI del proyecto, ahorro de costos |
| Tecnología | Empresarial | Herramientas aisladas, problemas de integración |
| Personas | Centralizadas, élite, alta capacidad | Bolsones aislados de excelencia |
| Cultura | Cambio empresarial a gran escala | Departamental, adopción temprana |

> **Ejemplo concreto: PulpCo.** Una empresa de pulpa, papel y madera enfrentaba presión competitiva creciente. El CEO, a instancias de un miembro de la junta, contrató a un CFO externo (Azmil Yatim). Yatim encontró una cultura hostil a los datos: los gerentes decidían por intuición, las grandes inversiones se aprobaban sin análisis financiero serio, y la empresa ni siquiera sabía con precisión cuánto le costaba producir cada tipo de tablero o papel.
>
> Yatim intentó primero un plan de cambio radical. El COO (director de operaciones) lo rechazó: demasiado ambicioso. Entonces Yatim cambió de táctica: empezó chico. Creó un grupo reducido de analistas financieros, dio entrenamiento a los gerentes de planta en cómo interpretar datos, y empezó a producir reportes de rentabilidad por cliente.
>
> Los primeros hallazgos fueron reveladores: PulpCo perdía dinero en algunas de sus cuentas más grandes, mientras que cuentas consideradas "poco estratégicas" eran en realidad las más rentables. El momento de quiebre llegó cuando el análisis detallado mostró que una nueva planta, que ya estaba en construcción, iba a ser un error costosísimo: era más barato expandir dos plantas existentes. El proyecto se canceló. Los gerentes quedaron shockeados: "todo el mundo sabía" que la planta era necesaria.
>
> Un año después, PulpCo era otra empresa: las decisiones de inversión se basaban en datos, los pronósticos eran más precisos, la cultura ya no era hostil a los números. PulpCo no es un competidor analítico, y quizás nunca llegue a etapa 5. Pero salió de etapa 1 y está en etapa 2, con posibilidades de saltar a etapa 3.

## Etapa 3: Aspiraciones analíticas — "ya tenemos sponsor, ahora vamos en serio"

El disparador de la etapa 3 es simple: **un ejecutivo con poder real se convierte en sponsor de la analítica**. No hace falta que la empresa haya mejorado sus capacidades técnicas; el solo hecho de tener al sponsor correcto ya la sube de categoría.

En esta etapa:
- Se articula una **visión** de los beneficios esperados (más allá del ROI de proyectos individuales).
- Los beneficios se miden en términos de **desempeño del negocio**, no de ahorros puntuales.
- Se lanza el **primer proyecto grande** de analítica aplicada a la capacidad distintiva.
- Se crea un **hub analítico centralizado** para coordinar esfuerzos.
- IT desarrolla un **plan de arquitectura analítica** para soportar la demanda creciente.

> **Ejemplo concreto: BankCo.** Un banco con problemas en su división de administración de patrimonios (*wealth management*). Los activos bajo gestión habían caído 7% en dos años, a pesar de un mercado positivo. Los nuevos competidores digitales (robo-advisors como Betterment) ofrecían gestión automatizada de inversiones a menor costo.
>
> Tres vicepresidentes (marketing, estrategia y gestión de relaciones) recibieron el mandato de diseñar una respuesta. Su diagnóstico fue lapidario: cada departamento (banca retail, corretaje, fideicomisos) mantenía sus propios datos de clientes en silos. Nadie veía al cliente completo. Un cliente con $100 millones en fideicomiso recibía un cargo de $35 por un cheque rebotado y el agente de banca retail le decía que "su cuenta no justificaba condonar el cargo".
>
> La solución en etapa 3:
> - Nuevas métricas de desempeño **empresariales** (no departamentales).
> - Base de datos de clientes integrada (con límites legales).
> - Grupo de analítica de marketing centralizado para toda la empresa.
> - Campañas coordinadas de marketing entre banca retail, corretaje y fideicomisos.
> - Contratación de una firma externa para análisis avanzados (propensity models, redes neuronales).
>
> Al principio hubo tropiezos: cuando un competidor cambió su estructura de precios de corretaje, BankCo no se enteró hasta que varios clientes se fueron. Tuvieron que ajustar procesos para que los hallazgos analíticos se tradujeran en acción. Con el tiempo, los beneficios tangibles convencieron al CEO, que en su carta a los accionistas empezó a hablar de "superar en inteligencia a la competencia". Nombraron un Chief Data Officer. BankCo iba camino a etapa 4.

## Etapa 4: Empresas analíticas — "lo tenemos casi todo, pero falta el fuego sagrado"

En etapa 4, la empresa construyó capacidades analíticas de clase mundial a nivel empresarial: buenos datos, buena tecnología, buenos analistas, procesos integrados. La analítica es una prioridad corporativa importante. Pero **no es la prioridad número uno**, ni el centro de la estrategia competitiva.

El desafío principal en esta etapa no es técnico: es **cultural y organizacional**. Davenport lo llama "guerra cultural entre los quant jocks y la vieja guardia". Si solo uno o dos ejecutivos están comprometidos, el riesgo es altísimo: si se van o se jubilan, la iniciativa se desinfla.

> **Ejemplo concreto:** En una empresa de servicios financieros, el CEO veía la competencia analítica como su legado. Invirtió años en construir sistemas, datos y equipos. Pero cuando se retiró, sus sucesores no compartían su entusiasmo. Los sistemas analíticos que había construido cayeron en desuso. La lección: el patrocinio tiene que ser institucional, no personal.

Otro desafío: en esta etapa muchas empresas reorganizan a sus analistas. Los más avanzados se concentran en un grupo central para atacar los problemas más estratégicos. Esto les da masa crítica y desarrollo profesional, pero requiere balance: si los aislás demasiado del negocio, producen análisis que nadie usa.

> **Ejemplo concreto: ConsumerCo.** Una gran empresa de productos de consumo lo tenía todo: datos de altísima calidad sobre cada aspecto del negocio, un equipo de analistas comparable al de cualquier empresa del mundo, un departamento de IT competente. Los analistas habían generado cientos de millones de dólares en valor con sus proyectos. ¿El problema? El CEO creía en la innovación de producto, no en la analítica. El sponsor principal era el COO. La analítica no aparecía en los reportes anuales ni en las llamadas con analistas financieros. La empresa tenía todo para ser etapa 5... excepto "fuego en la panza" (*fire in the belly*) desde la cima.

## Etapa 5: Competidores analíticos — "los datos son la estrategia"

En etapa 5, la analítica dejó de ser "algo que hacemos bien" para convertirse en **el centro de la estrategia y la ventaja competitiva**. La diferencia con etapa 4 es sutil pero profunda: en etapa 4 la analítica *apoya* la estrategia; en etapa 5 la analítica *es* la estrategia.

Características de un competidor analítico en etapa 5:

- **Compromiso ejecutivo inquebrantable y generalizado**: no dependés de una sola persona. Toda la cima ejecutiva respira datos.
- **La analítica se menciona en reportes anuales y llamadas con inversores**: es parte de la narrativa pública de la empresa.
- **Métricas propietarias**: indicadores que solo esta empresa tiene, porque se basan en datos que solo esta empresa recolecta.
- **La analítica no solo optimiza procesos existentes, impulsa la innovación**: nuevos productos, nuevos servicios, nuevos modelos de negocio nacen de los datos.
- **Analítica predictiva y prescriptiva como parte creciente de la oferta de productos**: no solo analizan hacia adentro, venden analítica hacia afuera.
- **Barreras de entrada altísimas para competidores**: no es que no quieran copiarte; es que no pueden. No tienen tus datos históricos, tu talento, tu cultura.

> **Ejemplo concreto:** Google es probablemente la empresa más analítica del planeta hoy. Empezó con un algoritmo (PageRank) y publicidad dirigida. Pero no se detuvo ahí. Hoy usa analítica en:
> - Recursos humanos (People Analytics): predicen qué empleados tienen más riesgo de irse, qué características predicen alto desempeño, cómo armar equipos efectivos.
> - Vehículos autónomos (Waymo): analizan petabytes de datos de sensores para enseñarle a un auto a manejar.
> - Atribución de anuncios digitales: modelan con precisión qué impacto tiene cada impresión publicitaria en la decisión de compra.
> - YouTube: analizan qué contenido mantener en la plataforma, qué recomendar, cómo optimizar la experiencia de visualización.
>
> Lo notable es que, a pesar de que sus competidores también son altamente analíticos, Google no retrocede: invierte todavía más en inteligencia artificial, en datos de mapas propietarios, en análisis de videos de YouTube. La ventaja no está en una herramienta o un modelo puntual; está en el sistema entero.

Davenport estima que **no más del 5% de las grandes empresas están genuinamente en etapa 5**. La mayoría está en etapa 2 o 3. Las evaluaciones de madurez del International Institute for Analytics muestran que incluso las empresas que *creen* ser muy analíticas, cuando se miden objetivamente, rara vez llegan a nivel de competidor analítico. Solo las "nativas digitales" (Amazon, Google, Netflix) consistentemente alcanzan los puntajes más altos.

## Un caso latinoamericano: Mercado Libre

Los ejemplos hasta acá fueron mayormente de Estados Unidos, porque son los que están mejor documentados en la literatura sobre madurez analítica. Pero vale la pena mirar un caso de la región.

> **Ejemplo concreto:** Mercado Libre —la plataforma de e-commerce y fintech más grande de América Latina— creó un equipo interno dedicado exclusivamente a la "cultura de datos", con dos frentes de trabajo: capacitación (una plataforma propia de autoaprendizaje asincrónico, más instancias de formación presencial y virtual) y comunidad (espacios internos y externos para compartir prácticas analíticas entre equipos). Diseñaron un indicador propio, el "Data Driven Index", que mide —a partir de los logs de uso de sus propias herramientas de datos— cuán data-driven es la organización en la práctica, no solo en el discurso, y lo usan para guiar planes de acción concretos. Es un buen ejemplo de una empresa que ya superó la etapa 3 (tiene sponsors y un hub central) y está invirtiendo deliberadamente en la cultura de etapa 4: que la analítica no dependa de un puñado de expertos, sino que llegue a los más de 30.000 empleados de la compañía.

Vale una aclaración honesta: casos latinoamericanos con este nivel de documentación pública son escasos. Empresas como Nubank o Rappi tienen fama de ser "data-driven" y seguramente atravesaron etapas similares a las que viste en esta sección, pero no encontramos fuentes públicas suficientemente detalladas sobre *en qué etapa específica* están o estuvieron como para incluirlas acá sin especular. Preferimos dejarlas afuera antes que inventarles una etapa.

## Los cuatro niveles de preguntas que responde la analítica

Además de las etapas de madurez, hay otra forma de clasificar la sofisticación analítica: por el tipo de pregunta que responde.

| Nivel | Tipo | Pregunta que responde | Ejemplo |
|---|---|---|---|
| **Descriptiva** | ¿Qué pasó? | Reportes, dashboards, KPIs. | "Las ventas cayeron 8% en Q3." |
| **Diagnóstica** | ¿Por qué pasó? | Análisis de causa raíz, drill-down, correlaciones. | "Cayeron porque perdimos dos clientes grandes y el tipo de cambio nos favoreció menos." |
| **Predictiva** | ¿Qué va a pasar? | Modelos de pronóstico, regresión, series de tiempo. | "Si la tendencia sigue, el próximo trimestre caerán otro 5%." |
| **Prescriptiva** | ¿Qué deberíamos hacer? | Optimización, simulación, sistemas de recomendación. | "Para compensar la caída, deberías aumentar la inversión en el canal digital, que tiene ROAS 3x." |

Las empresas en etapas 1 y 2 suelen tener solo analítica descriptiva (y a veces ni eso: reportes manuales en Excel). En etapa 3 aparece la diagnóstica. En etapa 4 se incorpora la predictiva. Y en etapa 5, la prescriptiva es parte del producto y del modelo de negocio.

**Ejemplo integrado.** Sos analista en una cadena de farmacias con 40 sucursales. Así se ve el mismo problema —el ausentismo de empleados— recorriendo los cuatro niveles:

- **Descriptiva:** "El ausentismo promedio es del 6.2% mensual, pero en las sucursales del turno noche llega al 11%."
- **Diagnóstica:** "El ausentismo del turno noche es más alto porque el 70% de esos empleados no tiene transporte propio y el último colectivo pasa antes de que termine el turno."
- **Predictiva:** "Si la tendencia sigue, para diciembre el ausentismo del turno noche va a superar el 14%, justo en la temporada de mayor demanda."
- **Prescriptiva:** "El modelo de optimización sugiere que reasignar el turno noche a empleados que viven a menos de 2 km de la sucursal (usando el dato de domicilio que ya tenemos) reduciría el ausentismo proyectado a 7%, sin necesidad de subir el costo de transporte."

**Contraejemplo — confundir descriptiva con diagnóstica.** Un error común: un gerente mira el reporte y dice "ya sé por qué es: el turno noche tiene más ausentismo". Eso todavía es descriptivo — está repitiendo el dato, no explicando la causa. Recién hay diagnóstico cuando se cruza el dato de ausentismo con otra variable (transporte, distancia, tipo de contrato) y se muestra una relación. Saltar directo de "esto pasó" a "hagamos X" sin pasar por el "por qué" es la forma más común en que la analítica descriptiva se disfraza de prescriptiva sin serlo.

## ¿En qué etapa está tu empresa?

Para cerrar, una pequeña autoevaluación. Leé cada afirmación y fijate cuál describe mejor a tu organización (o a la que te gustaría evaluar):

1. "No tenemos datos confiables, y los directivos deciden por instinto. Nadie habla de analítica." → **Etapa 1**
2. "Hay algún área que hace cosas interesantes con datos, pero son iniciativas aisladas y dependen de una persona. El resto de la empresa ni se entera." → **Etapa 2**
3. "Un ejecutivo de peso está empujando la analítica. Se armó un equipo central y se lanzó un proyecto grande. Pero todavía hay resistencia cultural." → **Etapa 3**
4. "La analítica es una capacidad corporativa importante, con buen equipo, buenos datos y procesos integrados. Pero no es el centro de la estrategia." → **Etapa 4**
5. "La analítica *es* nuestra ventaja competitiva. Invertimos más que nadie en datos y talento. Nuestros competidores no pueden copiarnos." → **Etapa 5**

No importa en qué etapa estés. Lo importante es saber que el camino existe, y que cada etapa tiene sus desafíos específicos. En la próxima sección, vamos a ver cómo se trabaja con datos en el día a día... y con la gerencia, que es el otro 50% del trabajo del analista.

---

⬅ [Anterior: 14.1 El modelo DELTA](01-el-modelo-delta.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.3 Trabajar con datos y con la gerencia](03-trabajar-con-datos-y-con-la-gerencia.md)

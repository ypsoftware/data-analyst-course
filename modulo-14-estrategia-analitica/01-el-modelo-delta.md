# 14.1: El modelo DELTA

Hasta ahora aprendiste a hacer análisis: limpiar datos, calcular promedios, correr pruebas de hipótesis, hacer regresiones y visualizar. Pero si no entendés cómo encaja tu trabajo en la organización, corrés el riesgo de hacer estadística impecable sobre las preguntas equivocadas. Este módulo te da ese mapa: el marco estratégico para que tu análisis tenga impacto real.

Empecemos con una herramienta que Davenport y sus colegas diseñaron justamente para diagnosticar la capacidad analítica de una empresa: el modelo DELTA.

> ▶ [Siguiente: 14.2 Etapas de madurez analítica](02-etapas-de-madurez-analitica.md)

---

## ¿Qué es DELTA?

DELTA es un acrónimo que describe los cinco ingredientes que necesita una organización para competir con datos. Cada letra es una pieza del rompecabezas. (Este modelo se introdujo brevemente en la [sección 4.1](../modulo-04-metricas-negocio/01-que-es-un-kpi.md) en el contexto de KPIs; acá lo desarrollamos en profundidad.)

| Letra | Significado | Qué pregunta responde |
|---|---|---|
| **D** | **Data** (datos) | ¿Tenemos datos de calidad, integrados y accesibles? |
| **E** | **Enterprise** (empresa) | ¿Gestionamos la analítica de forma coordinada, no en silos aislados? |
| **L** | **Leadership** (liderazgo) | ¿Hay ejecutivos comprometidos que empujan la cultura analítica? |
| **T** | **Targets** (objetivos) | ¿Sabemos en qué áreas del negocio concentrar la analítica? |
| **A** | **Analysts** (analistas) | ¿Tenemos gente con las habilidades cuantitativas necesarias? |

```mermaid
mindmap
  root((DELTA<br/>Capacidad<br/>Analítica))
    D — Data
      Datos integrados
      Alta calidad
      Fuentes distintivas
    E — Enterprise
      Gestión coordinada
      Una sola verdad
      Sin silos
    L — Leadership
      CEO comprometido
      Cultura de evidencia
      "¿Pensamos o sabemos?"
    T — Targets
      Foco estratégico
      Capacidad distintiva
      No dispersar esfuerzo
    A — Analysts
      Talento cuantitativo
      Traductores al negocio
      "PhDs with personality"
```

Una versión posterior del modelo, llamada DELTTA, agregó una segunda **T** para **Technology** (tecnología), reconociendo que en entornos de big data la arquitectura técnica es un factor aparte.

## D — Data: sin datos de calidad no hay análisis que valga

Los datos son el combustible. Sin ellos, el motor analítico no arranca. Pero no alcanza con *tener* datos: necesitás datos **integrados, de calidad y accesibles**.

Imaginate que trabajás en una cadena de retail. Ventas registra las transacciones, Marketing tiene una base de clientes del programa de fidelidad, Logística maneja inventarios en otro sistema, y Finanzas lleva la contabilidad en un ERP distinto. Si cada área define "cliente" de forma diferente (¿es quien compra, quien paga, la empresa o la persona?), no podés responder una pregunta tan básica como "¿cuánto gasta en promedio un cliente por año?".

> **Ejemplo concreto:** Canadian Tire, una cadena minorista canadiense, descubrió que su almacén de datos devolvía hasta seis números distintos para el nivel de inventario del mismo producto, dependiendo de qué sistema consultaras. No es que los datos no existieran; existían pero eran inconsistentes. Antes de poder hacer analítica competitiva, tuvieron que unificar definiciones.

¿Qué pasa cuando una empresa no resuelve esto a tiempo? No es solo un problema técnico incómodo: puede costar clientes y plata real.

> **Ejemplo concreto de lo que pasa sin integración:** En 1998, First Union Bank compró CoreStates Financial por unos USD 16.000 millones, una de las mayores fusiones bancarias de esa época en Estados Unidos. En vez de integrar gradualmente los sistemas y las bases de clientes de CoreStates, First Union migró a esos clientes de forma abrupta a su propia plataforma ("Future Bank"), sin haber unificado antes los datos ni los procesos de atención. El resultado: errores, confusión y mala atención generalizada. First Union perdió cerca del 20% de los clientes heredados de CoreStates en el primer año. La fusión, pensada para generar sinergias, terminó destruyendo valor porque los datos —y todo lo que dependía de ellos— nunca se integraron de verdad antes de forzar el cambio sobre los clientes.
>
> Un caso más reciente, y todavía más caro: en 2018 el banco británico TSB migró los datos de sus clientes a una nueva plataforma tecnológica al separarse de Lloyds Banking Group. Los datos migraron, pero los sistemas que dependían de ellos colapsaron durante casi una semana: clientes bloqueados fuera de sus cuentas, saldos incorrectos, y algunos usuarios llegaron a ver las cuentas de otras personas. Los reguladores británicos (FCA y Banco de Inglaterra) multaron a TSB con GBP 48,65 millones por fallas de gestión de riesgo operacional, y el banco pagó otros GBP 32,7 millones en compensaciones a clientes afectados. La lección para la "D" de DELTA: no alcanza con que los datos existan y se muevan de un sistema a otro. Hace falta que todo lo que depende de ellos —aplicaciones, procesos, gente entrenada— esté preparado para usarlos de forma integrada antes de apostar el negocio a esa migración.

Las empresas más analíticas no se conforman con datos transaccionales genéricos (los que vienen "de fábrica" con cualquier ERP). Buscan **fuentes distintivas de datos**: información que sus competidores no tienen. Progressive Insurance recolecta datos de comportamiento de manejo con su programa Snapshot; Amazon acumuló décadas de historial de compras y reseñas de productos; Google indexa la web entera. Esos activos de datos son difíciles de copiar.

## E — Enterprise: la analítica no puede vivir en un silo

En muchas empresas, la analítica crece de forma orgánica y desordenada: el equipo de marketing tiene sus propios analistas y sus propias bases de datos; el de operaciones tiene las suyas; el de finanzas, otras. Cada grupo genera sus propios números. El resultado: múltiples "versiones de la verdad" y nadie se pone de acuerdo.

> **Ejemplo concreto:** En BankCo (un banco real disfrazado para el libro de Davenport), cada departamento —banca retail, corretaje, fideicomisos— mantenía sus propios datos de clientes. Resultado: un cliente con $100 millones en fideicomiso recibía un cobro de $35 por un cheque rebotado, y cuando llamaba para reclamar, el agente de banca retail le decía que "su cuenta de ahorros no era suficientemente grande para justificar la condonación del cargo". El banco no podía ver al cliente completo.

La alternativa es un enfoque **enterprise-wide**: los datos, la tecnología y los analistas se gestionan de forma coordinada. Esto no significa centralizar todo en un solo equipo (muchas empresas usan un modelo *hub and spoke*: un centro de excelencia analítica que da soporte a analistas embebidos en cada área de negocio). Pero sí significa que hay estándares comunes, definiciones compartidas y una sola fuente de verdad para las métricas críticas.

Caesars Entertainment lo resume así: "centrally driven, broadly distributed" (impulsado centralmente, distribuido ampliamente).

## L — Leadership: si el CEO no compra, no despega

Este es probablemente el factor más determinante. Davenport y Harris fueron contundentes: **no encontraron un solo competidor analítico en etapas 4 o 5 donde el CEO (o la mayoría del equipo directivo) no creyera firmemente en la analítica como recurso competitivo principal**.

¿Por qué? Porque volverse una empresa analítica no es un proyecto de IT. Es un cambio cultural. Requiere que la gente deje de decidir "por intuición" y empiece a preguntar "¿qué dicen los datos?". Ese cambio no ocurre de abajo hacia arriba.

> **Ejemplo concreto:** Gary Loveman, ex CEO de Caesars (antes Harrah's), tenía un PhD en economía del MIT y había sido profesor en Harvard Business School. Cuando llegó a la empresa, impuso una cultura de experimentación: cada iniciativa de marketing se probaba con grupo de control. Su frase célebre en cada reunión era: "¿Pensamos o sabemos?" (*Do we think, or do we know?*). Llegó a decir que había tres razones para despedir a alguien en Caesars: "no acosás mujeres, no robás, y tenés que tener un grupo de control".

Un CEO analítico no necesita ser un estadístico experto. Xiao-Li Meng, ex director del departamento de estadística de Harvard, lo explica con una analogía: "no necesitás ser enólogo para ser un conocedor de vinos". Lo que sí necesita es:
- Pasión por la toma de decisiones basada en hechos.
- Apreciación básica de qué herramientas analíticas sirven para qué problemas.
- Voluntad de actuar sobre los resultados del análisis (no sirve de nada encargar análisis si después no cambiás nada).
- Disposición a gestionar una meritocracia: cuando los datos muestran quién rinde y quién no, hay que actuar en consecuencia.

> **Ejemplo concreto de lo que pasa sin liderazgo:** Nike a principios de los 2000. Phil Knight, el fundador, era un líder intuitivo que cuidaba la mística de la marca. En 2005 contrató a William Perez como CEO, que venía del mundo de datos intensivos de productos de consumo masivo. Perez intentó llevar a Nike hacia decisiones más analíticas —por ejemplo, entrar en canales de retail de gama media porque los datos mostraban que ahí estaba creciendo el mercado del calzado. Chocó con Knight y la junta directiva, y fue despedido en poco más de un año. Con el tiempo, Nike igual se volvió más analítica, pero el intento fallido de Perez muestra que sin aliados en la cima, la analítica no prende.

Caesars y Nike no son los únicos casos. Otros tres CEOs muestran variantes del mismo patrón: liderazgo que empuja (o frena) decisiones basadas en datos, con resultados de negocio verificables.

> **Jeff Bezos (Amazon).** En su carta a los accionistas de 2015, Bezos formalizó la distinción entre decisiones "puerta de dos vías" (*two-way doors*) y "puerta de una vía" (*one-way doors*). Las primeras son reversibles: si te equivocás, volvés atrás sin gran costo, así que hay que tomarlas rápido, con el 70% de la información que te gustaría tener, delegadas a equipos chicos. Las segundas son irreversibles o muy costosas de deshacer, y ahí sí vale la pena el análisis lento y profundo. La lección de negocio: no toda decisión merece el mismo nivel de análisis. Una empresa que exige el mismo proceso pesado de aprobación para una decisión reversible que para una irreversible se vuelve lenta y deja de experimentar —exactamente el problema que la cultura analítica busca resolver.
>
> **Reed Hastings (Netflix).** A diferencia de las cadenas de TV tradicionales, que deciden qué producir según la intuición de un ejecutivo o un piloto de prueba frente a una audiencia chica, Netflix usa datos de comportamiento real de millones de usuarios —qué miran, cuándo pausan, qué abandonan a mitad de camino— tanto para las recomendaciones como para decidir qué contenido original producir. El caso más citado: en 2011 Netflix compró dos temporadas completas de *House of Cards* por USD 100 millones sin ver un solo episodio piloto, apoyándose en datos que mostraban que su audiencia ya consumía en simultáneo el trabajo del director (David Fincher), del actor principal (Kevin Spacey) y de la versión británica original de la serie. La lección: los datos de comportamiento pueden reemplazar al piloto tradicional como señal de validación, siempre que tengas suficiente historial acumulado para confiar en esa señal.
>
> **Satya Nadella (Microsoft).** Cuando asumió como CEO en 2014, Microsoft dependía sobre todo de vender licencias de Windows y Office cada pocos años. Nadella giró la estrategia hacia "cloud-first, mobile-first" y, en el camino, cambió el modelo de actualización de Windows: en vez de una versión nueva cada tanto, pasó a actualizaciones continuas que además le permitían a Microsoft recolectar telemetría de uso real del producto —qué funciones se usan, dónde falla el software, qué buscan los usuarios— y priorizar el desarrollo según esos datos, no según la intuición de un comité de producto. El resultado de negocio es verificable: los ingresos de la nube comercial (Azure, Microsoft 365, Dynamics 365, LinkedIn) pasaron de prácticamente cero en 2014 a más de USD 130.000 millones anuales una década después. La lección: pasar de vender un producto una vez a operarlo de forma continua solo funciona si tenés telemetría —datos de uso real— para guiar cada iteración.

## T — Targets: no podés ser analítico en todo a la vez

Ninguna empresa tiene recursos infinitos. No podés aplicar analítica avanzada a cada rincón del negocio simultáneamente. Necesitás elegir **dónde concentrar la inversión analítica**: en la capacidad distintiva de la empresa.

La capacidad distintiva es aquello que tu empresa hace mejor que nadie y que la diferencia en el mercado:
- Para Walmart, es la cadena de suministro.
- Para Netflix, predecir qué contenido le va a gustar a cada usuario.
- Para Progressive, fijar precios de seguros con más precisión que la competencia.
- Para Marriott, gestionar ingresos por habitación (*revenue management*).
- Para Caesar's, lealtad del cliente y servicio personalizado.

> **Ejemplo concreto:** Cuando Caesars definió su foco estratégico, el mercado de nuevos casinos se había frenado. Ya no podían crecer construyendo propiedades nuevas. Su estrategia pasó a ser: hacer que los clientes existentes visitaran *múltiples* propiedades de Caesars en lugar de una sola. Esto exigía datos integrados de comportamiento de juego en todos los casinos y analítica para predecir qué ofertas harían que un cliente de Las Vegas también visitara Atlantic City. Toda la inversión analítica se alineó detrás de ese objetivo.

La elección del target tiene un efecto cascada: define qué datos necesitás recolectar, qué métricas importan, qué talento contratar y qué tecnología implementar. Si no tenés claro el foco, terminás con analítica dispersa que no mueve la aguja del negocio.

## A — Analysts: el ingrediente escaso

Podés tener los mejores datos, el CEO más comprometido y la estrategia más clara. Pero si no tenés gente que sepa convertir datos en decisiones, no pasa nada.

Davenport distingue tres grupos de personas cuyo perfil analítico importa:

1. **Alta dirección** (ya lo vimos en L): marca el tono cultural y toma las decisiones más importantes.
2. **Profesionales analíticos y data scientists**: los que diseñan experimentos, construyen modelos, hacen data mining y producen los hallazgos.
3. **Analistas aficionados** (*analytical amateurs*): "todos los demás" —gerentes de línea, supervisores, personal operativo— que usan los resultados del análisis para tomar decisiones en su día a día.

> **Ejemplo concreto:** En Verizon, el CIO Shaygan Kheradpir implementó un scorecard continuo: cientos de métricas desfilando por las pantallas de las PCs de toda la empresa, cada una visible durante 15 segundos. La idea no era que todos se volvieran estadísticos, sino que cualquier empleado, desde un gerente hasta un operador, pudiera detectar anomalías y reaccionar sin esperar instrucciones de arriba. Es llevar la mentalidad analítica al frente de batalla.

Los analistas profesionales son escasos y caros. Google, con su comida gratis y salarios de ensueño, igual sufre para contratarlos. Hal Varian, economista jefe de Google, lo admitió: "los brillantes se van a biotecnología". La escasez es tal que los salarios iniciales de data scientists superan los USD 200.000 en Estados Unidos.

¿Qué perfil buscás? Davenport lo resume en una frase: "PhDs with personality" —gente con habilidades cuantitativas pesadas pero también con capacidad de hablar el lenguaje del negocio y relacionarse con los tomadores de decisiones. Un "estadístico de trastienda" que no entiende el negocio y no sabe comunicar sus hallazgos es poco útil. Un "estadístico de mostrador" que traduce datos en recomendaciones que la gerencia entiende, vale oro.

> **Ejemplo concreto:** Katrina Lane ejemplifica este perfil híbrido. PhD en física experimental de Cornell, fue VP de marketing de canales en Caesars, luego CTO, luego ejecutiva en American Express y después VP de experiencia de entrega global en Amazon. No es una "nerd" aislada: entiende el negocio, lidera equipos y aplica pensamiento cuantitativo a problemas comerciales concretos.

## Cómo usar DELTA para evaluar tu organización

DELTA no es solo teoría: es una herramienta de diagnóstico. Podés usarla para evaluar dónde está parada tu empresa (o la empresa donde querés trabajar) en cada dimensión. Para cada letra, preguntate:

| Dimensión | Señal de fortaleza | Señal de debilidad |
|---|---|---|
| **Data** | Datos integrados, definiciones consistentes, fuentes distintivas | Múltiples versiones de la verdad, datos en silos, mala calidad |
| **Enterprise** | Hub analítico central, estándares comunes, una sola fuente de verdad | Cada área con sus propias herramientas, datos y analistas aislados |
| **Leadership** | CEO habla de datos en reuniones, exige evidencia, invierte en analítica | Decisiones por intuición, "siempre lo hicimos así", analítica vista como gasto |
| **Targets** | Claridad sobre la capacidad distintiva, inversión alineada con ella | Analítica dispersa en todas partes sin foco estratégico |
| **Analysts** | Equipo con talento cuantitativo y capacidad de comunicación, plan de carrera | Dependencia de un solo "gurú" de Excel, sin plan de desarrollo |

El modelo DELTA te da el lenguaje para diagnosticar por qué un proyecto analítico fracasa. ¿Fracasó porque los datos eran inconsistentes? Problema de **D**. ¿Fracasó porque el gerente de marketing no entendió el análisis y no actuó? Problema de **A** (o de **L**, si no hay cultura que exija actuar sobre los datos). ¿Fracasó porque se intentó aplicar analítica avanzada a un proceso que no es estratégico? Problema de **T**.

En la próxima sección, vamos a ver cómo las organizaciones *progresan* a través de etapas de madurez, usando DELTA como brújula.

---

▶ [Siguiente: 14.2 Etapas de madurez analítica](02-etapas-de-madurez-analitica.md)

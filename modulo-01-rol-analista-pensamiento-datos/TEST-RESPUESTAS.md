# Respuestas del test — Módulo 1

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-el-analista-en-el-ecosistema-de-datos.md)

*Esto es un test de autoevaluación. Al hacer trampa solo te engañarías a ti mismo ;)*

---

### Sección 1.1 — El analista en el ecosistema de datos

**1.** Respuesta: **b) Las tareas que describe corresponden más a un ingeniero de datos que a un analista.**

Construir pipelines de ETL con Spark y Airflow es trabajo de ingeniería de datos: mover, transformar y almacenar datos a escala. El analista consume esos datos (con SQL, pandas), los resume y los comunica. Spark y Airflow no son herramientas típicas del científico de datos (c), y los tres roles — ingeniero, analista, científico — son distintos y complementarios (d).

**Sección de referencia:** 1.1 (Los tres roles del mundo de datos).

---

**2.** Respuesta: **b) Transforma datos en información e información en conocimiento.**

El analista toma datos crudos, los contextualiza (información) y los interpreta para explicar causas y patrones (conocimiento). La decisión final la toma quien tiene la responsabilidad de negocio, no el analista (c). Producir y almacenar datos (a) es trabajo del ingeniero.

**Sección de referencia:** 1.1 (La cadena de valor: del dato a la decisión).

---

**3.** Respuesta: **c) Machine Learning avanzado.**

Las cinco habilidades clave del analista que se presentan en la sección son estadística aplicada al negocio, SQL, visualización, curiosidad y comunicación. Machine Learning avanzado es terreno del científico de datos, no del analista de datos de negocio. El curso lo excluye a propósito.

**Sección de referencia:** 1.1 (Las cinco habilidades del analista).

---

**4.** Respuesta: **b) Compararlo con las ventas de marzo del año anterior, segmentar por región y explicar las diferencias.**

El conocimiento va más allá del "qué pasó" (información) y responde al "por qué pasó" y "qué significa". Comparar con períodos anteriores, segmentar por región y explicar diferencias transforma información en conocimiento. Guardarlo en una base (a) es mantener el dato crudo. Exportarlo a PDF (c) es cambiar el formato, no el nivel de comprensión. Entrenar un modelo (d) es ir directo a predicción sin haber pasado por diagnóstico.

**Sección de referencia:** 1.1 (La cadena de valor: del dato a la decisión).

---

**5.** Respuesta: **b) Que el valor de los datos no está solo en quien los modela, sino en quien los entiende lo suficiente para tomar decisiones informadas con ellos.**

La estadística de McKinsey (1.5 millones de gerentes y analistas vs. 140.000-190.000 científicos de datos) muestra que por cada perfil técnico profundo se necesitan diez personas en roles de negocio que entiendan los fundamentos del pensamiento data-analítico. No se trata de que los gerentes aprendan a programar (d), sino de que puedan consumir, evaluar y actuar sobre análisis de datos.

**Sección de referencia:** 1.1 (¿Por qué importa el pensamiento data-analítico?).

---

**6.** Respuesta: **b) Un aumento de productividad del 4% al 6% por cada desviación estándar adicional en la escala de DDDM.**

El estudio de Brynjolfsson, Hitt y Kim (2011) encontró que las empresas más data-driven son estadísticamente más productivas, incluso controlando por factores que podrían confundir la relación. Una desviación estándar más en la escala de DDDM se asocia con 4%-6% más productividad. La relación parece ser causal, y el efecto se observa también en mayor retorno sobre activos, retorno sobre capital y valor de mercado.

**Sección de referencia:** 1.2 (¿Qué es data-driven decision making?).

---

### Sección 1.2 — Decisiones basadas en datos

**7.** Respuesta: **c) La evidencia medida informa la decisión, pero la decisión final la toma una persona — o un sistema diseñado y monitoreado por personas.**

DDDM no es "los algoritmos deciden solos" (a), ni "busco datos para justificar lo que ya decidí" (b), ni se reduce a tener dashboards (d). Los datos informan, y la persona — o un sistema automático diseñado, validado y monitoreado por personas — ejecuta la decisión con más y mejor evidencia.

**Sección de referencia:** 1.2 (¿Qué es data-driven decision making?).

---

**8.** Respuesta: **b) Que los datos necesitan contexto, una pregunta y análisis humano para transformarse en información útil.**

La frase "los datos hablan por sí solos" es falsa porque los datos no contienen contexto, no hacen preguntas y no interpretan. El analista es quien aporta esos tres elementos. "Las ventas bajaron" es un dato. Sin contexto (¿respecto a qué? ¿en qué segmentos? ¿por qué?) no significa nada por sí solo.

**Sección de referencia:** 1.2 (Por qué "los datos hablan por sí solos" es falso — y peligroso).

---

**9.** Respuesta: **b) Nivel 0: sin datos.**

Decidir "porque siempre lo hicimos así" es el nivel más bajo de madurez analítica: tradición o inercia, sin ninguna evidencia que respalde la decisión. No hay datos descriptivos (a), ni predictivos (c), ni prescriptivos (d) involucrados.

**Sección de referencia:** 1.2 (Niveles de madurez analítica en una decisión).

---

**10.** Respuesta: **c) Medir la tasa de cancelación, el NPS y los tickets de soporte de cada plan, y comparar con datos.**

El abordaje data-driven convierte una intuición en una hipótesis testeable y la pone a prueba con evidencia. El ciclo es intuición → hipótesis → datos → conclusión. Llamar a 5 clientes (a) introduce sesgo de muestra chica y autoselección. Cambiar el plan de inmediato (b) es actuar sin evidencia. Ignorar la intuición (d) desperdicia experiencia que puede generar buenas hipótesis.

**Sección de referencia:** 1.2 (La intuición y los datos no son enemigos).

---

**11.** Respuesta: **b) Sesgo de confirmación: usar datos para justificar una conclusión preexistente en lugar de evaluar el impacto real.**

Cuando el pedido es "buscame datos que demuestren que X fue un éxito", los datos se usan como munición para defender una decisión ya tomada, no para informarla. El analista que acepta este rol deja de ser analista y se convierte en proveedor de excusas numéricas. El abordaje correcto es definir las métricas de éxito antes de mirar los datos.

**Sección de referencia:** 1.2 (El error de buscar datos que confirmen lo que ya creemos).

---

### Sección 1.3 — La analítica como ventaja competitiva

**12.** Respuesta: **b) La analítica está integrada en sus procesos centrales y constituye su ventaja competitiva distintiva.**

Un competidor analítico no se define por cuántos dashboards tiene (a), cuántos científicos de datos contrata (c) ni cuánto gasta en BI (d). Se define porque la analítica está en el núcleo de cómo opera y compite — en sus procesos de fijación de precios, gestión de inventario, adquisición de clientes y medición de resultados.

**Sección de referencia:** 1.3 (¿Qué es un competidor analítico?).

---

**13.** Respuesta: **c) Acumular 10 años de datos históricos de comportamiento real de clientes.**

Los datos históricos propietarios son la ventaja más difícil de copiar porque un competidor nuevo no puede fabricar el pasado. Comprar la misma herramienta (a), copiar el diseño de un dashboard (b) o contratar analistas (d) es posible para cualquier empresa con presupuesto. Los datos propietarios, la cultura analítica, los procesos integrados y el talento con conocimiento del dominio son las ventajas más defendibles.

**Sección de referencia:** 1.3 (No toda ventaja analítica es igual de defendible).

---

**14.** Respuesta: **b) Para generar los datos que necesitaban para modelar la rentabilidad de clientes bajo distintas condiciones — las pérdidas fueron una inversión en datos.**

Signet Bank (futuro Capital One) no tenía datos sobre cómo diferentes perfiles de clientes respondían a diferentes condiciones de crédito, porque siempre había ofrecido condiciones uniformes. La solución fue un experimento controlado: ofrecer condiciones al azar para generar los datos faltantes. Las pérdidas inmediatas fueron el costo de adquirir el activo más valioso: datos propietarios para modelar rentabilidad con precisión. Eventualmente, esa inversión dio origen a uno de los mayores emisores de tarjetas de crédito de EE.UU.

**Sección de referencia:** 1.3 (Capital One: la empresa de información que presta dinero).

---

**15.** Respuesta: **b) Que la analítica tiene que permear hasta la primera línea de decisión: tener los mejores analistas no sirve si el que decide en el momento crítico ignora la evidencia.**

En el séptimo juego de la Serie de Campeonato de 2003, los analistas de los Red Sox habían demostrado que Pedro Martínez se volvía significativamente más bateable después de 105 lanzamientos. El manager Grady Little ignoró la advertencia, dejó a Martínez en el montículo, y los Yankees anotaron. Little fue despedido. La moraleja es que la analítica tiene que permear hasta quien toma la decisión en el momento — no alcanza con tener analistas brillantes si el decisor opera por instinto.

**Sección de referencia:** 1.3 (Los Boston Red Sox: dinero + analítica).

---

**16.** Respuesta: **b) Para predecir si la combinación de factores (serie británica original popular + Kevin Spacey + David Fincher) indicaba una demanda probable entre sus suscriptores.**

Netflix usó análisis de atributos — hasta 70.000 características de películas y programas — para evaluar si *House of Cards* tendría audiencia antes de invertir cientos de millones en producirla. El análisis mostró que muchos suscriptores veían la versión británica original, que Kevin Spacey era consistentemente popular y que las obras de David Fincher tenían altas calificaciones. La intersección de esos factores predijo la demanda. No se trató de reemplazar el criterio humano (a) sino de informarlo con datos.

**Sección de referencia:** 1.3 (La historia de Netflix: analítica como producto).

---

**17.** Respuesta: **b) Faltan los pilares de una ventaja analítica defendible: cultura, datos propietarios y procesos integrados. Sin eso, las herramientas y las personas no generan ventaja sostenible.**

La ventaja analítica defendible requiere cultura de decisión basada en evidencia, datos históricos acumulados y procesos donde la analítica esté integrada en la operación diaria. Sin esos pilares, comprar herramientas y contratar analistas es poner recursos en un entorno que no va a aprovecharlos. La solución no es cambiar de herramienta (d) ni cambiar analistas por científicos (c): es construir las bases organizacionales primero.

**Sección de referencia:** 1.3 (El test del competidor).

---

**18.** Respuesta: **b) Que la analítica puede y debe aplicarse a áreas que tradicionalmente se manejan con intuición, siempre que haya datos para medir y mejorar.**

Los Patriots miden cuantitativamente la calidad de la comida, el estacionamiento, la limpieza de los baños y la atención del personal en cada partido. Los proveedores externos son evaluados con métricas para renovación de contratos. Esto ilustra el principio de Davenport & Harris de que la frontera de las decisiones analíticas está siempre en movimiento: áreas que ayer parecían imposibles de cuantificar hoy se analizan rutinariamente.

**Sección de referencia:** 1.3 (New England Patriots: de la cancha al estacionamiento) y (La frontera móvil).

---

### Sección 1.4 — Del problema de negocio a la pregunta analítica

**19.** Respuesta: **c) Entender el negocio: el problema, la decisión que se quiere tomar y quién la va a tomar.**

El ciclo de vida empieza por entender qué problema se quiere resolver y qué decisión se va a tomar con el resultado. Saltar directo a preparar datos (a), a entender los datos (b) o a analizar (d) sin tener clara la pregunta de negocio es la causa más común de proyectos de datos que terminan en la nada.

**Sección de referencia:** 1.4 (Etapa 1: Entender el negocio).

---

**20.** Respuesta: **c) ¿Qué decisión vas a tomar con ese reporte?**

Antes de construir cualquier entregable, necesitás saber para qué va a servir. Si el gerente no tiene una decisión esperando, el reporte va a ser información decorativa. El formato (a), los colores (b) y la frecuencia de actualización (d) son detalles que vienen después de entender el propósito. Como dice la regla de oro de la sección: si la persona no puede articular qué decisión va a tomar, hay un 40% de probabilidad de que el proyecto fracase.

**Sección de referencia:** 1.4 (Etapa 1: Entender el negocio — ejemplo).

---

**21.** Respuesta: **b) Diagnóstica.**

"¿Por qué pasó?" es la definición de pregunta diagnóstica: busca causas, relaciones y explicaciones. La descriptiva (a) responde "¿qué pasó?". La predictiva (c) responde "¿qué va a pasar?". Prescriptiva no es uno de los tres tipos presentados en esta sección (son descriptiva, diagnóstica y predictiva).

**Sección de referencia:** 1.4 (Tres tipos de preguntas analíticas).

---

**22.** Respuesta: **c) Etapa 5: evaluar — buscar explicaciones alternativas antes de concluir.**

Antes de recomendar cortar el presupuesto de Instagram, el analista evaluó si había explicaciones alternativas para la alta tasa de rebote. Al investigar, descubrió que el 92% del tráfico de Instagram venía de celular y que el sitio era muy lento en ese dispositivo — un factor técnico ajeno a la "calidad de la audiencia". Buscar explicaciones alternativas y poner a prueba las conclusiones antes de comunicarlas es la esencia de la etapa 5.

**Sección de referencia:** 1.4 (Etapa 5: Evaluar).

---

**23.** Respuesta: **c) 60% a 80%.**

La preparación de datos — limpiar, unir fuentes, tratar nulos, transformar formatos, crear variables derivadas — consume típicamente entre el 60% y el 80% del tiempo total de un proyecto. Es la etapa más intensiva en trabajo y la que más subestiman quienes se inician en datos. Mike Driscoll lo resume así: "the first 90% of the work is data preparation — the other 90% is explaining why the data don't support your hypothesis."

**Sección de referencia:** 1.4 (Etapa 3: Preparar los datos).

---

**24.** Respuesta: **b) Contexto → hallazgos → interpretación → recomendación → limitaciones.**

La estructura recomendada empieza con contexto breve, presenta hallazgos principales (no más de 3), los interpreta en lenguaje de negocio, propone una recomendación concreta y accionable, y cierra con las limitaciones honestas. Empezar por gráficos impactantes sin contexto (d) puede confundir. La alternativa (a) es estructura de paper académico, no de comunicación ejecutiva.

**Sección de referencia:** 1.4 (Etapa 6: Comunicar).

---

**25.** Respuesta: **b) Descomponer el problema en subtareas abordables: describir la situación actual, segmentar la cancelación, identificar señales de riesgo, cuantificar el impacto y priorizar intervenciones.**

"Reducir la cancelación de clientes" es un problema de negocio, no una tarea analítica. La habilidad crítica — y la más subestimada según Provost & Fawcett — es descomponerlo en subtareas que correspondan a tareas analíticas conocidas (describir, segmentar, comparar, cuantificar, priorizar). Abrir la base y calcular la tasa actual (a) es solo la primera subtarea. Construir un modelo de ML (c) es saltar a predicción sin haber diagnosticado. Preguntar por la herramienta de visualización (d) es poner la forma antes del fondo.

**Sección de referencia:** 1.4 (Descomponer problemas: la habilidad más subestimada).

---

⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-el-analista-en-el-ecosistema-de-datos.md)

# 15.6: Evaluación por rúbrica

**Concepto:** autoevaluar el proyecto integrador contra los cinco criterios que usaría un empleador para juzgar la calidad de un trabajo de análisis de datos. No hay test de selección múltiple en este módulo — la evaluación es cualitativa, basada en la rúbrica de abajo.

> ⬅ [Anterior: 15.5 Visualización y comunicación](05-visualizacion-y-comunicacion.md)

---

## Por qué una rúbrica y no un test

Los módulos 0 a 14 evalúan conceptos individuales: ¿entendés qué es un p-valor? ¿Sabés escribir un `LEFT JOIN`? ¿Podés identificar un gráfico engañoso? Eso se puede medir con preguntas de selección múltiple.

Pero el módulo 15 evalúa algo distinto: tu capacidad para **integrar** todas esas habilidades en un flujo de trabajo real. Un empleador no te va a tomar un multiple-choice. Te va a pedir que hagas un proyecto y te va a juzgar por:

- ¿Las consultas SQL devuelven lo que tienen que devolver?
- ¿Detectaste y trataste los problemas de calidad de datos?
- ¿Elegiste la técnica estadística correcta para cada pregunta?
- ¿Tus gráficos comunican o solo decoran?
- ¿Tus recomendaciones son accionables y están respaldadas por datos?

Eso es exactamente lo que mide esta rúbrica.

---

## Cómo usar esta rúbrica

Hay dos formas de evaluar tu proyecto:

1. **Autoevaluación:** vos mismo puntuás cada criterio según la tabla de abajo. Pedile a un compañero, mentor o amigo que revise tu trabajo y lo puntúe también. La diferencia entre tu puntuación y la de un externo es información valiosa: te dice dónde estás siendo demasiado indulgente o demasiado duro con vos mismo.
2. **Evaluación externa:** si estás haciendo este curso con un mentor o en un contexto de formación, el mentor evalúa tu proyecto contra esta rúbrica. El puntaje mínimo para aprobar el capstone es **18 puntos sobre 25** (3.6 en promedio por criterio).

Cada uno de los cinco criterios se puntúa de 1 a 5 según la siguiente escala:

| Puntaje | Significado |
|---|---|
| **5 — Excelente** | Supera las expectativas. El trabajo muestra profundidad, justificación sólida y pulido profesional. |
| **4 — Bueno** | Cumple con lo esperado. Correcto, completo, algunas justificaciones podrían ser más profundas. |
| **3 — Aceptable** | Alcanza el mínimo. Hay algunos errores u omisiones menores. Funciona, pero no convence del todo. |
| **2 — Insuficiente** | Hay errores importantes o faltan elementos clave. Requiere revisión sustancial. |
| **1 — No entregado** | El criterio no se abordó o el trabajo presentado es incorrecto. |

---

## Criterio 1: Corrección del SQL

**¿Las consultas devuelven lo que se pide?**

Este criterio evalúa la calidad técnica de la extracción de datos. Las consultas son el cimiento de todo el análisis: si acá hay errores, todo lo que sigue está construido sobre datos equivocados.

**Qué mirar:**

- ¿Los JOINs son correctos? ¿Se usó `LEFT JOIN` cuando era necesario preservar filas sin coincidencia? ¿Se usó `INNER JOIN` cuando solo interesaban filas con datos completos?
- ¿Las agregaciones (`SUM`, `AVG`, `COUNT`) son apropiadas? ¿Se usó `COUNT(DISTINCT ...)` donde correspondía?
- ¿Los filtros `WHERE` excluyen correctamente los datos que no aplican (órdenes canceladas, nulos, outliers)?
- ¿Las consultas son legibles? ¿Tienen formato consistente, alias descriptivos?
- ¿Se usaron window functions o subconsultas cuando la lógica lo requería, en vez de hacer múltiples consultas simples y unirlas a mano?

| Puntaje | Descripción |
|---|---|
| 5 | Joins correctos, filtros adecuados, agregaciones precisas. Las consultas están deduplicadas (se detectó y corrigió el problema de órdenes duplicadas). Window functions usadas con criterio. El código es limpio y está comentado donde corresponde. |
| 4 | Joins y filtros correctos. Las consultas funcionan. Deduplicación aplicada. Alguna agregación podría ser más precisa (ej: `COUNT(*)` donde debió ser `COUNT(DISTINCT cliente_id)`). |
| 3 | Las consultas obtienen datos aproximadamente correctos, pero hay: un JOIN que debió ser LEFT, un filtro que excluye datos que debió incluir, o no se detectaron los duplicados. |
| 2 | Errores en JOINs o agregaciones que distorsionan los resultados. Filtros incorrectos. No se consideró la calidad de los datos extraídos. |
| 1 | Las consultas no funcionan, devuelven datos incorrectos, o no se entregaron. |

**Evidencia para esta evaluación:**

- Archivo `generar_datos.py`
- Las consultas SQL en la sección 15.2
- Los 12 archivos CSV generados
- La detección y corrección de duplicados y outliers en la sección 15.3

---

## Criterio 2: Calidad de la limpieza

**¿Se detectaron y trataron nulos, outliers, duplicados e inconsistencias?**

Este criterio evalúa tu capacidad para recibir datos sucios y dejarlos listos para el análisis. Es la habilidad que separa a un analista junior de uno senior: el junior corre `df.describe()` y sigue de largo; el senior primero inspecciona, limpia y documenta.

**Qué mirar:**

- ¿Se hizo una inspección inicial de todos los DataFrames (tipos, nulos, duplicados, valores extremos)?
- ¿Se detectaron todos los problemas que el generador introdujo a propósito (fechas inconsistentes, outliers, duplicados, nulos)?
- ¿Cada decisión de limpieza está justificada? ("Imputé con la mediana en vez de la media porque la distribución es asimétrica", no solo "rellené los nulos").
- ¿Las fechas se convirtieron a `datetime`? ¿Se crearon variables derivadas útiles?
- ¿Quedó registro de todo el proceso? (tabla de decisiones, código comentado, archivo de notas)

| Puntaje | Descripción |
|---|---|
| 5 | Se detectaron TODOS los problemas de calidad de datos introducidos. Cada decisión de limpieza tiene una justificación estadística o de negocio. Se crearon variables derivadas relevantes. El proceso está completamente documentado (tabla de decisiones). |
| 4 | Se detectaron la mayoría de los problemas (4 de 5 categorías). Las decisiones son razonables y están justificadas. Variables derivadas útiles. Documentación presente aunque podría ser más detallada. |
| 3 | Se detectaron los problemas más obvios (nulos, fechas como texto). Faltó detectar duplicados o outliers. Las decisiones de limpieza son correctas pero no están justificadas. |
| 2 | Se detectaron pocos problemas. Las decisiones de limpieza son arbitrarias ("borré los nulos" sin considerar alternativas). No hay documentación del proceso. |
| 1 | No se hizo limpieza, o la limpieza introdujo más errores de los que corrigió. |

**Evidencia para esta evaluación:**

- La inspección inicial (tipos, nulos, duplicados, `.describe()`)
- El tratamiento de cada tipo de problema (sección 15.3, pasos 3.1 a 3.6)
- La tabla de decisiones de limpieza al final de la sección 15.3
- Los archivos en `datos_limpios/`

---

## Criterio 3: Pertinencia del análisis estadístico

**¿Se usó la técnica correcta para cada pregunta? ¿Se verificaron los supuestos? ¿Se interpretaron correctamente los resultados?**

Este criterio evalúa si sabés elegir la herramienta adecuada para cada tipo de pregunta. No se trata de usar la técnica más compleja, sino la correcta.

**Qué mirar:**

- ¿La técnica elegida responde la pregunta? (Ej: no usar ANOVA para una pregunta descriptiva, no usar solo descriptiva para una pregunta que pide comparar grupos).
- ¿Se verificaron los supuestos de cada prueba? (normalidad, homocedasticidad, independencia).
- ¿Se usaron alternativas no paramétricas cuando los supuestos no se cumplían?
- ¿Los resultados se interpretaron correctamente? ("p < 0.05 entonces rechazo H0", no "p < 0.05 entonces mi hipótesis es verdadera").
- ¿Se reportaron los tamaños de efecto y los intervalos de confianza, no solo los p-valores?
- ¿La interpretación de negocio es fiel a lo que los resultados estadísticos permiten afirmar? (No extrapolar, no confundir correlación con causalidad).

| Puntaje | Descripción |
|---|---|
| 5 | Técnica correcta para cada pregunta. Supuestos verificados y alternativas no paramétricas usadas cuando corresponde. Interpretación estadística impecable. Los resultados se traducen a lenguaje de negocio con precisión. Se reportan tamaños de efecto e intervalos donde aplica. |
| 4 | Técnicas correctas. Supuestos verificados para las pruebas principales. Interpretación correcta. Algún tamaño de efecto o intervalo no reportado. |
| 3 | Las técnicas son mayormente correctas, pero: una prueba paramétrica usada sin verificar supuestos, una interpretación ligeramente imprecisa ("la prueba demuestra que..."), o falta de traducción a negocio. |
| 2 | Técnica incorrecta para al menos una pregunta (ej: ANOVA para datos categóricos, regresión sin verificar linealidad). Interpretación errónea de p-valores. |
| 1 | No se hizo análisis estadístico, o los análisis realizados no tienen relación con las preguntas planteadas. |

**Evidencia para esta evaluación:**

- La tabla de "Síntesis de hallazgos" al final de la sección 15.4
- El código de cada análisis en la sección 15.4
- La justificación de cada elección de técnica

---

## Criterio 4: Efectividad de las visualizaciones

**¿El gráfico comunica o solo decora?**

Este criterio evalúa si aplicaste los principios de diseño de Knaflic, Wilke y Tufte. Un gráfico estadísticamente correcto puede ser visualmente inútil si no comunica. Y un gráfico visualmente bonito puede ser engañoso si distorsiona los datos.

**Qué mirar:**

- ¿Cada gráfico responde UNA pregunta y solo una?
- ¿El título del gráfico es declarativo? (Dice el hallazgo, no describe el contenido: "Los ingresos crecieron 40% en 2024" en vez de "Ingresos mensuales 2022-2025").
- ¿Se eliminó el desorden? (sin gridlines pesadas, sin bordes innecesarios, sin colores que no codifican información).
- ¿Hay un punto focal claro? (El elemento más importante del gráfico es el primero que el ojo detecta).
- ¿Los ejes son honestos? (Sin truncar, sin 3D gratuito, escalas logarítmicas etiquetadas si se usan).
- ¿Las etiquetas son legibles? (Tamaño suficiente, sin rotaciones innecesarias).
- ¿Se consideró la accesibilidad (daltonismo, contraste)?
- ¿El gráfico pasa el "test de los 3 segundos"?

| Puntaje | Descripción |
|---|---|
| 5 | Gráficos profesionales que comunican al instante. Títulos declarativos y precisos. Sin desorden visual. Paleta de colores consistente e inclusiva. Cada gráfico tiene un punto focal claro. Las anotaciones agregan contexto sin saturar. El conjunto de gráficos es coherente (mismo estilo, misma paleta). |
| 4 | Gráficos correctos y limpios. Buenos títulos. Algún detalle menor: una leyenda redundante, una línea de cuadrícula que quedó, una anotación que sobra. |
| 3 | Gráficos funcionales pero con defectos de comunicación: títulos descriptivos en vez de declarativos, demasiada información en un solo gráfico, paleta de colores inconsistente, o escala que no empieza en cero sin aviso. |
| 2 | Gráficos confusos o engañosos: 3D innecesario, ejes truncados para exagerar, colores que no significan nada, o sin etiquetas en los ejes. |
| 1 | No se hicieron gráficos, o los gráficos son ilegibles/incorrectos. |

**Evidencia para esta evaluación:**

- Los 5 gráficos generados en la sección 15.5
- La presentación de 5 diapositivas
- La checklist de diseño visual al final de la sección 15.5

---

## Criterio 5: Calidad de las recomendaciones

**¿Son accionables y están respaldadas por los datos?**

Este criterio evalúa el producto final del trabajo: no los números, no los gráficos, sino lo que le decís a la CEO que haga. Es el criterio más importante porque es el que determina si tu análisis sirvió para algo.

**Qué mirar:**

- ¿Las recomendaciones se derivan directamente de los hallazgos? (No son ideas sueltas que se te ocurrieron antes de ver los datos).
- ¿Son específicas y accionables? ("Reducir Google Ads un 20% y redirigir a email", no "invertir mejor en marketing").
- ¿Tienen un "por qué" respaldado por los datos? ("Porque los clientes de Google Ads tienen 35% menor gasto vitalicio que los de email", no "porque me parece").
- ¿Consideran trade-offs y riesgos? ("Esto puede reducir volumen de nuevos clientes en el corto plazo, pero...").
- ¿Incluyen una forma de medir si funcionaron? (métrica de seguimiento, plazo, criterio de éxito).
- ¿Son realistas para una empresa de 20 personas? (No "implementar un sistema de machine learning para personalización en tiempo real" si la empresa no tiene ni científicos de datos).

| Puntaje | Descripción |
|---|---|
| 5 | Recomendaciones específicas, accionables y directamente vinculadas a los hallazgos. Cada recomendación incluye: qué hacer, por qué (con evidencia), cómo medir el impacto, y qué riesgos considerar. El tono es ejecutivo y seguro. La CEO puede tomar decisiones con esto. |
| 4 | Recomendaciones claras y vinculadas a los datos. Específicas. Falta alguna métrica de seguimiento o consideración de riesgos. |
| 3 | Recomendaciones genéricas ("mejorar la retención", "invertir en canales rentables") que, aunque correctas, no son lo suficientemente específicas para actuar. La conexión con los datos es débil. |
| 2 | Recomendaciones desconectadas de los hallazgos, o recomendaciones que los datos no respaldan. O demasiado vagas para ser accionables. |
| 1 | No hay recomendaciones, o son irrelevantes para el caso de negocio. |

**Evidencia para esta evaluación:**

- La diapositiva 5 de la presentación ejecutiva (sección 15.5)
- La nota de cierre recomendada para el presentador
- El documento metodológico (contexto que respalda las recomendaciones)

---

## Hoja de puntuación

Completá esta tabla con tu autoevaluación. Sé honesto: sobreestimarte no te ayuda a mejorar.

| Criterio | Puntaje (1-5) | Evidencia en mi proyecto | Qué mejoraría |
|---|---|---|---|
| 1. Corrección del SQL | | | |
| 2. Calidad de la limpieza | | | |
| 3. Pertinencia del análisis | | | |
| 4. Efectividad visual | | | |
| 5. Calidad de recomendaciones | | | |
| **TOTAL** | **/25** | | |

**Interpretación del puntaje total:**

| Rango | Significado |
|---|---|
| 23–25 | **Excelente.** Estás listo para una prueba técnica. Este proyecto entra en tu portafolio tal como está. |
| 19–22 | **Bueno.** Cumplís con lo esperado para un puesto junior. Revisá los criterios con menor puntaje y mejorá antes de mandarlo a un empleador. |
| 15–18 | **Aceptable.** Pasás el mínimo del capstone, pero hay áreas flojas que un entrevistador notaría. Volvé a las secciones con puntajes bajos y reforzalas. |
| 10–14 | **Necesita trabajo.** Varios criterios tienen errores importantes. Repetí las secciones correspondientes con ayuda de los módulos anteriores. |
| 5–9 | **Incompleto.** El proyecto no demuestra las habilidades esperadas. Volvé a hacerlo de principio a fin, consultando los módulos previos. |

---

## Qué sigue después del capstone

Terminaste el curso. Estas son tus opciones de próximos pasos:

1. **Publicá tu proyecto.** Subilo a GitHub con un buen README. Es tu carta de presentación para entrevistas.
2. **Hacé otro caso.** Cambiá el dominio (en vez de e-commerce, usá SaaS, logística, salud). Escribí vos el script generador de datos y las preguntas. La segunda vez es más rápida y consolida todo.
3. **Profundizá.** Si te quedaste con ganas de más, los libros de referencia del curso (Bruce, Provost, Wheelan) tienen capítulos que no cubrimos. Machine learning, clasificación, clustering — terreno de data scientist — pueden ser tu siguiente paso si querés seguir creciendo técnicamente.
4. **Buscá datasets reales.** Kaggle, datos abiertos de tu gobierno, APIs de empresas. Nada reemplaza la experiencia con datos del mundo real, que son más sucios, más ambiguos y más interesantes que cualquier dataset sintético.

---

## Créditos y referencias

Los principios aplicados en este proyecto integrador provienen de todos los módulos del curso, que a su vez se basan en:

- **Bruce, Bruce & Gedeck** — *Practical Statistics for Data Scientists*: estadística aplicada, bootstrap, regresión.
- **Provost & Fawcett** — *Data Science for Business*: pensamiento analítico, ciclo de vida de proyectos.
- **Wheelan** — *Naked Statistics*: intuición estadística, desmitificación de conceptos.
- **Huff** — *How to Lie with Statistics*: escepticismo y detección de manipulación.
- **Knaflic** — *Storytelling with Data*: diseño, narrativa y comunicación visual.
- **Wilke** — *Fundamentals of Data Visualization*: catálogo de gráficos y principios de diseño.
- **Tufte** — *The Visual Display of Quantitative Information*: tinta de datos, lie factor, chartjunk.
- **Davenport & Harris** — *Competing on Analytics*: estrategia analítica y madurez organizacional.
- **Johanson** — *SQL for Data Analysis* (Beginner y Pro-Level): consultas SQL fundamentales y avanzadas.
- **Tuckfield** — *Dive Into Data Science*: práctica en Python, análisis exploratorio.
- **Markus** — *Analyzing Panel Data*: datos longitudinales.

El caso de Lumina Store, el script generador de datos y las preguntas de negocio son material original desarrollado para este curso.

---

> ⬅ [Anterior: 15.5 Visualización y comunicación](05-visualizacion-y-comunicacion.md) &nbsp; | &nbsp; [Volver al inicio del módulo](01-el-caso-de-negocio.md)

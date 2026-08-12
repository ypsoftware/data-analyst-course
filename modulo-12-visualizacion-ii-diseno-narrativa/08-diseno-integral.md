# 12.8: Diseño integral

Un gráfico con los datos correctos y la historia correcta todavía puede fallar si el diseño interfiere en vez de facilitar. El diseño no es decoración — es funcionalidad visual. Cada línea, cada color y cada espacio vacío en tu gráfico ayuda a tu audiencia a entender más rápido... o la distrae y la confunde.

Este capítulo reúne el pensamiento de diseño de Cole Nussbaumer Knaflic (*Storytelling with Data*, capítulos 5 y 10) con las reflexiones finales de Claus Wilke (*Fundamentals of Data Visualization*, capítulo 29). No se trata de hacer gráficos "lindos": se trata de hacer gráficos que funcionen.

> ⬅ [Anterior: 12.7 Narrativa y storytelling](07-narrativa-y-storytelling.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.9 Práctica — rediseñar un gráfico malo](09-practica-redisenar-un-grafico-malo.md)

---

## "Form follows function": el diseño al servicio del propósito

Knaflic toma prestado este principio del diseño industrial y la arquitectura: **la forma debe seguir a la función**. Aplicado a visualización de datos, significa:

1. Primero definí **qué querés comunicar** (la función).
2. Después elegí **cómo mostrarlo** (la forma).

El error clásico es invertir el orden: elegir un tipo de gráfico porque es "el que sé hacer" o "el que queda lindo", y después forzar los datos a entrar ahí.

**Ejemplo concreto.** Querés mostrar que tres productos representan el 80% de las ventas de tu empresa. La función es "mostrar concentración". La forma correcta es un gráfico de Pareto (barras ordenadas de mayor a menor con línea acumulada). Si en vez de eso usás un gráfico de torta 3D con efecto de sombra — que mucha gente usa porque "queda lindo" — la forma traicionó a la función: el ojo humano es pésimo para comparar ángulos, peor aún en 3D, y la sombra agrega ruido visual.

| Función (qué quiero comunicar) | Forma que la sirve | Forma que la traiciona |
|-------------------------------|--------------------|------------------------|
| Comparar valores entre categorías | Barras horizontales ordenadas | Torta, radar, barras 3D |
| Mostrar evolución en el tiempo | Línea | Barras apiladas, torta animada |
| Mostrar distribución de una variable | Histograma o densidad | Barras (se pierde la continuidad) |
| Mostrar relación entre dos variables | Scatter plot | Dos gráficos de línea separados |
| Mostrar parte de un todo (pocas categorías) | Barras apiladas al 100% | Torta (si son ≤3 categorías puede andar), pero nunca 3D |

---

## Afordances: el diseño sugiere cómo usar la visualización

El concepto de **afordance** (*affordance*, del psicólogo James Gibson) se refiere a las propiedades de un objeto que sugieren cómo debe usarse. Una manija sugiere "tirá". Un botón sugiere "presioná". En diseño visual, las afordances son las pistas que le decimos al lector, sin palabras, sobre cómo mirar el gráfico.

Knaflic propone tres principios de afordance en visualización:

### 1. Destacar lo importante

En todo gráfico, solo un ~10% del contenido visual es el mensaje clave. Ese 10% debe ser lo primero que el ojo vea.

**Ejemplo concreto.** Gráfico de barras con ventas mensuales de 12 meses. De los 12 meses, solo septiembre fue atípico (cayó 40% por un problema de stock). Las otras 11 barras son contexto.

- **Sin diseño:** 12 barras azules iguales. El ojo no sabe dónde mirar.
- **Con diseño:** 11 barras grises, 1 barra naranja (septiembre). Una anotación que dice "-40%". El ojo va directo a la barra naranja. Esa es la afordance: "esto es lo que importa".

### 2. Eliminar distracciones

Knaflic propone que cada elemento del gráfico pase un test de tolerancia: ¿este elemento suma claridad? Si no suma, resta — y hay que eliminarlo.

Elementos que típicamente sobran:
- Bordes del gráfico (el rectángulo negro que encierra todo).
- Líneas de cuadrícula pesadas (gridlines).
- Efectos 3D, sombras, degradados.
- Leyendas cuando los datos se pueden etiquetar directamente.
- Colores distintos para cada categoría cuando no agregan información.
- Marcos alrededor de la leyenda.
- Eje Y redundante a la derecha.
- Marcas de graduación menores (minor ticks) cuando no se necesitan.

### 3. Crear jerarquía visual con super-categorías

Cuando tenés muchas categorías (por ejemplo, 30 productos), el gráfico de barras se vuelve ilegible. Knaflic recomienda agrupar en super-categorías para crear jerarquía visual.

**Ejemplo concreto.** Reporte de ventas por categoría de producto:

En vez de:

```
Producto A: $12,000
Producto B: $11,500
Producto C: $10,800
Producto D: $9,200
... (20 productos más)
```

Creás super-categorías con jerarquía visual:

```
BEBIDAS CALIENTES — $48,200
  Café espresso      $18,000  ████████████████████
  Cappuccino         $15,500  █████████████████
  Té chai            $8,700   ██████████
  Chocolate caliente $6,000   ███████

BEBIDAS FRÍAS — $32,100
  Frappuccino        $14,200  ████████████████
  Iced latte         $10,300  ████████████
  Smoothie           $7,600   ████████
```

Las super-categorías (en negrita, con total) le dan estructura al ojo. Ya no son 20 barras caóticas: son 2 grupos con 4 y 3 elementos respectivamente.

---

## Accesibilidad: no sobrecomplicar

Un gráfico accesible es un gráfico que **cualquier persona puede interpretar sin fricción**. Knaflic cita un estudio fascinante de Song y Schwarz (2008):

> Le dieron a un grupo de personas las mismas instrucciones para un ejercicio físico, escritas en dos tipografías distintas: Arial (limpia y simple) y Brushstroke (decorativa y compleja). **Los que leyeron las instrucciones en Brushstroke estimaron que el ejercicio les tomaría casi el doble de tiempo y sería mucho más difícil.**

La conclusión es poderosa: *if it's hard to read, it's hard to do.* Si tu gráfico es difícil de procesar visualmente, la audiencia va a asumir que los datos también son difíciles de entender — aunque no lo sean.

### Principios de accesibilidad

| Principio | Qué significa | Aplicación |
|-----------|--------------|------------|
| **Lenguaje directo** | Usar palabras que la audiencia entienda sin diccionario | "Clientes que dejaron de comprar" en vez de "Churn rate". Si usás términos técnicos, definilos. |
| **Palabras simples** | Preferir la palabra corta a la larga | "Usar" en vez de "utilizar". "Mostrar" en vez de "evidenciar". |
| **Definir acrónimos** | La primera vez, escribir completo | "ROAS (Return on Ad Spend, retorno sobre inversión publicitaria)" |
| **Texto legible** | Tamaño de fuente suficiente, contraste adecuado | Nunca menor a 10pt en reporte impreso, 14pt en presentación. Texto oscuro sobre fondo claro o viceversa. |
| **Color no es el único canal** | Si usás color para codificar información, agregá otra pista | Además del color, usá etiquetas, formas o posición. Una persona daltónica debe poder interpretar el gráfico. |
| **Evitar jerga innecesaria** | Hablarle a la audiencia, no a tus colegas | "La probabilidad de que este resultado sea obra del azar es menor al 5%" en vez de "p < 0.05, rechazamos H0". |

**Ejemplo concreto.** Compará estas dos explicaciones del mismo dato:

*Versión inaccesible:* "El *churn rate* del Q3 experimentó un incremento interanual de 340 bps, atribuible primordialmente a una disrupción en el *onboarding flow* que impactó negativamente el *time-to-value* de la cohorte de agosto."

*Versión accesible:* "La tasa de cancelación subió de 5.2% a 8.6% respecto al año pasado. La causa principal: los clientes nuevos de agosto tardaron el doble en configurar la herramienta por un error en el tutorial de bienvenida."

Mismo dato. La primera versión aleja; la segunda invita.

---

## Text is your friend: el texto como herramienta de diseño

Muchos analistas tratan al texto como un mal necesario: le ponen un título mínimo al gráfico y pasan a otra cosa. Knaflic dedica una sección entera a mostrar que **el texto bien usado es una herramienta de diseño tan poderosa como el color o la posición**.

Funciones del texto en un gráfico:

| Función | Dónde va | Ejemplo |
|---------|----------|---------|
| **Etiquetar** | Directamente sobre los elementos del gráfico | "Q3: -12%" sobre la barra de septiembre |
| **Introducir** | Título del gráfico | "Las ventas cayeron en Q3 por primera vez en 4 años" |
| **Explicar** | Nota al pie o anotación lateral | "La caída en septiembre coincide con el cambio de proveedor logístico." |
| **Reforzar** | Dentro del gráfico | Flecha señalando el punto de quiebre con texto "Cambio de proveedor" |
| **Destacar** | Color o negrita en anotaciones | El número "-12%" en naranja y negrita |
| **Recomendar** | Al pie del gráfico o en recuadro destacado | "Recomendación: renegociar con el proveedor logístico antes de diciembre." |

### Todo gráfico necesita

1. **Título** (declarativo, no descriptivo).
2. **Etiquetas de ejes** con unidades.
3. **Anotaciones directas** para explicar matices que no son obvios.

**Ejemplo concreto — anotación directa.** Imaginá un gráfico de líneas con la evolución del NPS (Net Promoter Score) durante 12 meses. En vez de una leyenda que diga "NPS" abajo y obligar al lector a interpretar la curva solo, agregás anotaciones directas:

```
NPS
70 │                                    ● —●  "Lanzamiento
   │                               ●——●/      programa de
60 │                          ●——●            fidelidad"
   │                     ●——●
50 │                ●——●
   │           ●——●
40 │      ●——●
   │ ●——●
30 │
   └─────────────────────────────────────────────► Mes
     E   F   M   A   M   J   J   A   S   O   N   D
```

La anotación "Lanzamiento programa de fidelidad" y la flecha que señala el punto de quiebre convierten un gráfico de líneas genérico en una historia. El lector ya no tiene que adivinar por qué el NPS subió; se lo estás diciendo explícitamente.

---

## Estética: la belleza facilita la aceptación

Knaflic no habla de estética por vanidad. Cita estudios que muestran un fenómeno consistente: **las personas perciben los diseños más estéticos como más fáciles de usar**, incluso cuando la funcionalidad es idéntica. Un gráfico bien diseñado no solo se ve mejor — se **acepta** mejor.

### Claves para la estética visual

| Clave | Qué significa | Cómo aplicarlo |
|-------|--------------|----------------|
| **Color inteligente** | Pocos colores, bien elegidos, con propósito | Paleta de 3-4 colores máximo. Usar gris para contexto, color para señal. |
| **Alineación de elementos** | Todo lo que puede estar alineado, debe estarlo | Títulos alineados a la izquierda. Gráficos del mismo tamaño en una misma fila. Márgenes consistentes. |
| **Espacio en blanco** | El vacío no es espacio desperdiciado — es respiración visual | Dejar margen entre gráficos. No comprimir todo para "aprovechar la página". El espacio en blanco dirige la atención hacia lo que sí está. |
| **Consistencia tipográfica** | Una o dos fuentes en todo el reporte | Misma fuente para todos los títulos, misma para todo el cuerpo. Sin mezclar Arial, Calibri y Times New Roman en la misma página. |
| **Proporción y balance** | Los elementos guardan relación de tamaño entre sí | Un gráfico de barras de 15 cm de ancho por 5 de alto es más fácil de leer que uno de 8x8. La proporción 1.6:1 (golden ratio) suele resultar agradable. |

**Ejemplo concreto.** Tomá una captura de un dashboard desordenado típico: gráficos de distinto tamaño sin alinear, 8 colores chillones, títulos en tres tipografías distintas, sin márgenes, todo apretado para llenar la pantalla. Ahora arreglalo:

- Mismo tamaño para todos los gráficos de la misma fila.
- Paleta de 3 colores (azul, naranja, gris).
- Títulos en la misma fuente y posición (arriba a la izquierda).
- 20px de margen entre gráficos.
- Los KPI principales arriba en grande; los gráficos de detalle abajo.

El contenido es idéntico. Pero la segunda versión invita a mirar; la primera invita a cerrar la pestaña.

---

## Iterar: del borrador a la comunicación

Knaflic dedica el capítulo 10 al proceso de iteración. Su mensaje central:

> **El primer gráfico es un borrador. El quinto es comunicación.**

Nadie — ni Knaflic, ni Tufte, ni Wilke — hace un gráfico perfecto en el primer intento. La diferencia entre un gráfico mediocre y uno excelente es el número de iteraciones que le dedicaste.

### El "optometrist approach"

Knaflic describe una técnica que llama *optometrist approach* (el enfoque del oculista):

1. Creá una versión A de tu gráfico.
2. Copiala a una versión B.
3. Hacé **un solo cambio** en B.
4. Compará A y B lado a lado.
5. Preguntate: ¿cuál comunica mejor? ¿Por qué?
6. Conservá la mejor y descartá la otra.
7. Repetí desde el paso 2.

Como el oculista que te pregunta "¿mejor así... o así?" mientras gira lentes, vos vas iterando hacia el gráfico ideal. Un cambio a la vez.

**Ejemplo concreto.** Iteración de un gráfico de barras de ventas por región:

| Iteración | Cambio | Resultado |
|-----------|--------|-----------|
| A → B | Ordenar barras de mayor a menor | El patrón es más claro que con orden alfabético |
| B → C | Cambiar todas las barras a gris, salvo la región con peor desempeño | El foco visual es inmediato |
| C → D | Agregar etiquetas de valor al final de cada barra | No hace falta mirar el eje para saber los números |
| D → E | Eliminar bordes y gridlines | Más limpio, menos ruido |
| E → F | Cambiar título de "Ventas por región" a "La región Sur cayó 23%, única con pérdidas este trimestre" | El mensaje se entiende sin leer el gráfico |

Cada iteración fue un cambio mínimo. El resultado final probablemente se parece poco al primer borrador — y es mucho mejor.

---

## Aceptación: vencer la resistencia al cambio

Implementar mejores prácticas de visualización en una organización no es solo un desafío técnico: es un desafío de **gestión del cambio**. Knaflic dedica una sección del capítulo 5 a este problema real: sabés hacer mejores gráficos, pero tu equipo o tu jefe están acostumbrados a los gráficos 3D con 12 colores y gridlines negras. ¿Cómo los convencés?

### Estrategias para vencer la resistencia

| Estrategia | Cómo se hace | Ejemplo |
|-----------|-------------|---------|
| **Articular beneficios** | Explicar por qué el nuevo diseño es mejor para el negocio, no para tu ego estético | "Este diseño permite ver la caída de septiembre en 2 segundos en vez de 30. En una reunión de directorio, eso es la diferencia entre que se tome una decisión o se pase a otro tema." |
| **Mostrar antes/después lado a lado** | La evidencia visual es más poderosa que la explicación verbal | Dos versiones del mismo gráfico en una diapositiva: la actual y la propuesta. Sin comentarios. Dejar que la diferencia hable. |
| **Ofrecer opciones y pedir input** | En vez de imponer un diseño, presentar 2 o 3 alternativas y preguntar "¿cuál comunica mejor?" | "Preparé tres versiones del reporte mensual. ¿Cuál preferís? ¿Hay algo que le cambiarías?" La persona siente ownership. |
| **Conseguir un aliado vocal** | Buscar a alguien de la audiencia que haya visto el beneficio y esté dispuesto a decirlo en público | Si el gerente de marketing usó tu nuevo formato y le sirvió para conseguir presupuesto, pedile que lo mencione en la próxima reunión. |
| **Empezar chico** | No intentes rediseñar todos los reportes de la empresa de golpe | Elegí un solo reporte mensual. Rediseñalo. Medí la reacción. Si funciona, expandí. |
| **Dar crédito** | Si alguien adopta tu sugerencia, hacé que el mérito sea de esa persona | "El nuevo formato de reporte que implementó María en el equipo de ventas..." — eso hace que otros quieran sumarse. |

**Ejemplo concreto.** Un analista quiere que su equipo deje de usar gráficos de torta 3D para los reportes de ventas. Sabe que son una mala práctica, pero el gerente los pide porque "queda profesional".

*Paso 1 — antes/después lado a lado.* En la próxima reunión, el analista muestra el mismo dato de dos formas: el gráfico de torta 3D que siempre usan, y un gráfico de barras horizontales ordenadas con la misma información. Pregunta al equipo: "¿En cuál se ve más rápido qué producto vendió más?" Respuesta unánime: las barras.

*Paso 2 — ofrecer opciones.* La semana siguiente, lleva dos versiones más del reporte con barras (distintas paletas de color) y pregunta cuál prefieren. El equipo participa en la decisión.

*Paso 3 — consolidar.* Al mes, el nuevo formato es el estándar del equipo.

---

## Saint-Exupéry: "La perfección se alcanza no cuando no hay nada más que añadir, sino cuando no hay nada más que quitar"

Knaflic cierra el capítulo 5 con esta cita de Antoine de Saint-Exupéry. Es el principio rector del diseño de gráficos:

> Un gráfico no mejora agregándole elementos (colores, efectos, decoraciones). Mejora quitándole todo lo que no es esencial.

Cada vez que termines un gráfico, hacete esta pregunta: **¿puedo sacar algo sin perder claridad?** Si la respuesta es sí, sacalo.

**Ejemplo concreto — antes y después de aplicar este principio.**

*Antes:* gráfico de barras con 12 colores distintos, fondo azul degradado, bordes negros de 2px, gridlines horizontales y verticales, leyenda a la derecha con recuadro, título centrado arriba, logo de la empresa en la esquina, nota al pie en gris.

*Después:* mismo gráfico. Sin fondo de color (blanco). Sin bordes. Sin gridlines. Barras en un solo color, salvo la que comunica el mensaje. Etiquetas directas sin leyenda. Título declarativo alineado a la izquierda. Nota al pie solo si es necesaria.

*Resultado:* los mismos datos se entienden en 3 segundos en vez de 15.

---

## Herramientas no deben limitarte

Knaflic cuenta que **todo su libro fue hecho con Excel**. Todos los gráficos, todos los ejemplos, todas las iteraciones que muestra — Excel. No usó Python, ni R, ni Tableau, ni Figma.

El mensaje no es "usá Excel". El mensaje es: **la herramienta no es la limitación**. Si sabés qué buen gráfico querés hacer, lo podés hacer en Excel, en Python, en R, en Google Sheets o con lápiz y papel.

Hablando de lápiz y papel: Knaflic recomienda empezar todo gráfico importante dibujándolo a mano. Antes de abrir Excel o Jupyter Notebook, tomá una hoja en blanco y dibujá:

1. Qué tipo de gráfico.
2. Dónde va el título.
3. Qué va en cada eje.
4. Dónde están las anotaciones.
5. Qué elemento es el foco visual.

El papel te obliga a pensar en la estructura sin distraerte con los menús de formato de Excel.

**Ejemplo concreto.** Antes de crear el gráfico de la presentación de churn (del capítulo anterior), dibujá en papel:

```
┌─────────────────────────────────────────────────┐
│ 73% de cancelaciones vienen de clientes sin     │
│ proyecto creado en la primera semana            │
│                                                 │
│   Sin proyecto ████████████████████████ 73%     │
│   Proyecto incomp ██████ 18%                    │
│   Otras razones ███ 9%                          │
│                                                 │
│  Fuente: datos de uso, agosto-octubre 2026      │
└─────────────────────────────────────────────────┘
```

Una vez que el papel refleja lo que querés comunicar, abrir la herramienta es solo ejecución.

---

## Buscar inspiración en buenos ejemplos

Knaflic recomienda construir una **biblioteca visual personal**: una carpeta donde guardes capturas de gráficos que te parecen efectivos. Puede ser de reportes de tu industria, de sitios de noticias (The New York Times, The Economist, FiveThirtyEight), de dashboards de productos que uses, o de portfolios de diseñadores de visualización.

**Imitar es aprender.** Cuando veas un gráfico que te guste, no lo copies para tus datos — analizalo:

1. ¿Qué tipo de gráfico usa?
2. ¿Cuántos colores? ¿Cómo los usa?
3. ¿Dónde está el foco visual?
4. ¿Qué dice el título?
5. ¿Qué elementos eliminó?
6. ¿Qué anotaciones agregó?
7. ¿Por qué funciona?

Después, aplicá esos mismos principios a tus propios datos.

### Fuentes recomendadas para inspiración visual

| Fuente | Qué ofrece |
|--------|-----------|
| **The New York Times Graphics** | Excelencia en gráficos explicativos y mapas |
| **The Economist — Daily Charts** | Gráficos que comunican un punto en segundos |
| **FiveThirtyEight** | Gráficos estadísticos con alto rigor y transparencia |
| **FlowingData** (Nathan Yau) | Tutoriales y ejemplos de visualización en R y Python |
| **Information is Beautiful** (David McCandless) | Visualización como arte — inspiración estética |
| **Storytelling with Data blog** (Knaflic) | Ejemplos de antes/después con explicación del proceso |
| **Datawrapper blog** | Excelentes artículos sobre qué gráfico elegir y por qué |

No hace falta que mires todo todos los días. Con 10 minutos por semana de exposición a buenos gráficos, tu criterio visual mejora más rápido que con cualquier curso.

---

## Construir competencia en equipos

Si trabajás en equipo, el impacto de un buen diseño se multiplica cuando todos comparten el mismo criterio. Knaflic recomienda:

### 1. Entrenar a todos

No alcanza con que vos sepas hacer buenos gráficos si el resto del equipo sigue produciendo gráficos 3D con 15 colores. Organizá (o pedí) una capacitación interna. Knaflic tiene talleres de medio día y día completo que cubren exactamente el contenido de su libro.

Si no hay presupuesto para capacitación externa, hacé una sesión de 45 minutos con ejemplos de reportes de tu propia empresa: mostrá antes y después, explicá los principios, dejá una guía de una página con las reglas básicas.

### 2. Identificar expertos internos

En todo equipo hay al menos una persona que tiene buen ojo visual, aunque no sea su rol oficial. Identificala, dale reconocimiento, convertila en referente. Cuando alguien tenga una duda sobre un gráfico, que sepa a quién preguntarle.

### 3. Contratar externos para necesidades puntuales

Si necesitás una visualización compleja para una presentación crítica (la reunión anual de accionistas, el lanzamiento de un producto), y nadie en el equipo tiene el nivel necesario, contratá a un diseñador de visualización freelance por ese proyecto puntual. Es más barato que una contratación permanente y el resultado suele ser excelente.

---

## Wilke capítulo 29: balance entre claridad y memorabilidad

Wilke cierra su libro con una reflexión sobre los trade-offs del diseño de figuras. No existe el gráfico perfecto para toda situación; existe el gráfico adecuado para una audiencia y un propósito específicos.

### El espectro claridad-memorabilidad

| Extremo | Característica | Cuándo conviene |
|---------|---------------|-----------------|
| **Máxima claridad** | Precisión, minimalismo, eliminación total de decoración | Papers científicos, reportes regulatorios, documentación técnica |
| **Máxima memorabilidad** | Impacto visual, metáforas, pictogramas, color emocional | Presentaciones a gran audiencia, pitches de venta, campañas de comunicación interna |
| **Balance intermedio** | Claridad con toques de memorabilidad | La mayoría de reportes de negocio y presentaciones a gerencia |

**Ejemplo concreto.** Tenés que comunicar que la tasa de defectos de fábrica bajó de 5.2% a 2.1% en un año.

- **Paper técnico:** gráfico de línea con bandas de confianza, ejes detallados, nota metodológica al pie. Claridad extrema.
- **Reunión de directorio:** gráfico de línea simple con dos curvas (año anterior vs. actual). Anotación directa: "-60% defectos". Claridad + algo de memorabilidad.
- **Convención anual de empleados:** un isotype plot: 100 íconos de producto, 5 tachados en rojo (año anterior) vs. 2 tachados (ahora). Texto gigante: "Redujimos defectos un 60% este año". Máxima memorabilidad.

Los tres gráficos son correctos. Ninguno es "mejor" en abstracto. Cada uno es óptimo para su contexto.

### Cuántas figuras usar

Wilke da una guía práctica sobre densidad visual:

| Contexto | Figuras recomendadas |
|----------|---------------------|
| Paper científico o reporte extenso | 3 a 6 figuras principales |
| Presentación de 30 minutos | 2 a 3 historias visuales |
| Presentación de 1 hora | ~3 historias, cada una con 3 a 6 figuras |
| Dashboard ejecutivo | 4 a 6 KPIs principales, 2 a 4 gráficos de detalle |
| Infografía | 1 idea central, 3 a 5 visualizaciones de soporte |

En una presentación de 1 hora, Wilke sugiere estructurar el tiempo alrededor de 3 historias visuales. Cada historia tiene un arco (principio-tensión-final, como vimos en el capítulo anterior) y se apoya en 3 a 6 figuras. Esto da un total de 9 a 18 figuras para una hora — mucho más manejable que 40 diapositivas densas.

**Ejemplo concreto — presentación de 1 hora de resultados trimestrales:**

| Bloque | Historia | Figuras |
|--------|---------|---------|
| Historia 1 (15 min) | "Las ventas totales crecieron, pero ocultan un problema de margen" | 4 figuras: (1) ventas trimestrales, (2) margen por línea de producto, (3) waterfall de costos, (4) proyección de margen. |
| Historia 2 (20 min) | "El canal digital está canibalizando al físico, y eso es bueno" | 5 figuras: (1) ventas por canal en el tiempo, (2) costo de adquisición por canal, (3) LTV por canal, (4) migración de clientes entre canales, (5) proyección combinada. |
| Historia 3 (15 min) | "Recomendación: acelerar la transición digital con tres acciones concretas" | 3 figuras: (1) escenarios de inversión, (2) cronograma, (3) impacto proyectado en EBITDA. |

10 minutos finales para preguntas. Total: 12 figuras en 1 hora. Cada figura tiene un propósito narrativo claro.

---

## Resumen — checklist de diseño integral

Usá esta lista antes de dar por terminado cualquier gráfico:

- [ ] ¿El tipo de gráfico sirve al propósito del mensaje? (*form follows function*)
- [ ] ¿El elemento más importante es lo primero que ve el ojo? (afordance: destacar)
- [ ] ¿Eliminé todo lo que no suma claridad? (bordes, gridlines, 3D, colores extra)
- [ ] ¿Agrupé categorías en super-categorías si hay más de 7?
- [ ] ¿Usé lenguaje directo, sin jerga innecesaria?
- [ ] ¿El texto es legible (tamaño, contraste, tipografía)?
- [ ] ¿El color no es el único canal de información?
- [ ] ¿El título es declarativo, no descriptivo?
- [ ] ¿Los ejes tienen etiquetas con unidades?
- [ ] ¿Hay anotaciones directas que explican lo que no es obvio?
- [ ] ¿La paleta de colores tiene 3-4 colores máximo?
- [ ] ¿Los elementos están alineados?
- [ ] ¿Hay suficiente espacio en blanco?
- [ ] ¿Iteré al menos 3 veces sobre este gráfico?
- [ ] ¿Le mostré el gráfico a alguien sin contexto y lo entendió en 15 segundos?
- [ ] ¿Puedo sacar algo más sin perder claridad? (Saint-Exupéry)

En el próximo capítulo vamos a poner todo esto en práctica: vas a tomar un gráfico desordenado y aplicar cada uno de estos principios para transformarlo en comunicación efectiva.

---

⬅ [Anterior: 12.7 Narrativa y storytelling](07-narrativa-y-storytelling.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.9 Práctica — rediseñar un gráfico malo](09-practica-redisenar-un-grafico-malo.md)

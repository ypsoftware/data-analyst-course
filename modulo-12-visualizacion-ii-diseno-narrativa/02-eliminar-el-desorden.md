# 12.2: Eliminar el desorden (clutter)

**Concepto:** cada elemento visual que no comunica información compite por la atención limitada de tu audiencia. Despejar un gráfico no es hacerlo "minimalista" — es hacer que el mensaje llegue sin interferencia.

> ⬅ [Anterior: 12.1 Contexto: análisis exploratorio vs. explicativo](01-contexto-analisis-exploratorio-vs-explicativo.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.3 Dirigir la atención con atributos preatentivos](03-dirigir-la-atencion-con-atributos-preatentivos.md)

---

## Carga cognitiva: la economía de la atención

El cerebro humano tiene una capacidad de procesamiento visual sorprendentemente limitada. No es una opinión de diseño; es neurociencia básica. Cada línea, cada color, cada número que ponés en un gráfico consume una unidad de atención. Y la atención de tu audiencia es un recurso finito, como el presupuesto de marketing o las horas de desarrollo.

Knaflic lo plantea con una imagen simple: la carga cognitiva es como un vaso. Cada elemento visual que agregás al gráfico vierte agua en el vaso. Cuando el vaso se desborda — cuando la carga cognitiva supera la capacidad de procesamiento — la audiencia desconecta. No es que "no entiende"; es que literalmente no puede procesar más.

Pensalo en términos de costo de oportunidad. Cada milisegundo que tu audiencia gasta procesando el borde decorativo del gráfico o la línea de cuadrícula gruesa es un milisegundo que no gasta procesando la tendencia de ventas que querés mostrar. El desorden no es inocente: roba atención.

**Ejemplo.** Imaginá un gráfico de barras que muestra la facturación mensual del último año. La versión desordenada — típica de la configuración por defecto de Excel — tiene:

- Borde grueso alrededor de todo el gráfico.
- Líneas de cuadrícula horizontales en negro intenso cada 20 unidades.
- Doce barras, cada una de un color distinto (porque Excel asigna colores automáticos).
- Leyenda a la derecha que repite la información que ya está en el eje X.
- Eje Y con números como $100,000.00, $200,000.00 (innecesariamente precisos).
- Título centrado genérico: "Ventas".

Doce elementos visuales compitiendo. La pregunta "¿subieron o bajaron las ventas?" — que es lo único que importa — tarda varios segundos en responderse.

La misma información, despejada: barras en un solo color (gris), una sola barra destacada si hay algún mes anómalo, sin bordes, sin gridlines, números de eje simplificados ($100K, $200K), y un título que ya da la respuesta: "Las ventas cayeron un 15% entre marzo y mayo, y se recuperaron en septiembre". La audiencia procesa el mensaje en menos de un segundo.

---

## Principios de la Gestalt aplicados a gráficos

Los psicólogos de la Gestalt — Wertheimer, Koffka, Köhler — identificaron hace un siglo cómo el cerebro agrupa elementos visuales de forma automática. Knaflic dedica el capítulo 3 de *Storytelling with Data* a aplicar estos principios al diseño de gráficos. No son teoría abstracta: son herramientas prácticas para eliminar desorden sin perder información.

### Proximidad

**El principio:** objetos que están cerca entre sí se perciben como parte del mismo grupo. La distancia entre elementos es más importante que cualquier otra característica visual.

**Aplicación:** si tenés etiquetas, títulos o anotaciones que se refieren al mismo dato, ponelos juntos. Si dos gráficos deben compararse, ponelos cerca sin espacio excesivo entre ellos. Si hay grupos de barras, el espacio entre grupos debe ser mayor que el espacio entre barras del mismo grupo.

**Ejemplo.** Estás mostrando la tasa de conversión de tres canales de marketing (email, redes sociales, búsqueda pagada) en tres regiones (norte, centro, sur). Si ponés nueve barras separadas equidistantes entre sí, el cerebro tarda en agrupar las de la misma región. Si agrupás las barras de cada región juntas y separás los grupos con un espacio visible, la comparación por región es inmediata. No cambiaste los datos; solo cambiaste la distancia entre barras.

| Disposición sin Gestalt | Disposición con Gestalt |
|---|---|
| [email-norte] [email-centro] [email-sur] [redes-norte] [redes-centro] [redes-sur] [busq-norte] [busq-centro] [busq-sur] | [email-norte] [redes-norte] [busq-norte] &nbsp;&nbsp;&nbsp; [email-centro] [redes-centro] [busq-centro] &nbsp;&nbsp;&nbsp; [email-sur] [redes-sur] [busq-sur] |

En el primer caso, el ojo va y viene sin patrón. En el segundo, ve tres grupos claros y puede compararlos.

### Similitud

**El principio:** objetos que comparten color, forma, tamaño u orientación se perciben como relacionados.

**Aplicación:** es lo opuesto a los gráficos multicolor por defecto. Si todas las barras de un gráfico representan ventas, usá el mismo color. Reservá el color distinto para lo que es distinto. Si tenés datos reales vs. presupuesto, que las barras de datos reales sean de un color y las de presupuesto de otro — consistente en todo el reporte. Si cambiás de color sin cambiar de significado, confundís.

**Ejemplo.** Un dashboard de KPIs usa verde para "crecimiento positivo" y rojo para "alerta". En el gráfico de ventas, verde significa "superó la meta". En el gráfico de satisfacción, verde significa "NPS arriba de 50". En el gráfico de costos, de repente verde significa... ¿costos bajos? ¿costos altos? Si usás el mismo color para significar cosas distintas en el mismo dashboard, rompés el principio de similitud y forzás a la audiencia a reaprender el código de color en cada gráfico.

### Enclosure (Cerramiento)

**El principio:** los elementos dentro de un borde, un fondo de color o cualquier límite visual se perciben como un grupo, incluso si están alejados entre sí.

**Aplicación:** si querés señalar que ciertas barras, puntos o regiones pertenecen a una misma categoría o período, encerralas visualmente con un rectángulo sutil de fondo, una sombra, o un bracket. Esto es más efectivo — y más limpio — que poner etiquetas repetidas.

**Ejemplo.** En un gráfico de línea que muestra tráfico web diario por 90 días, querés destacar que los 14 días de una campaña de marketing forman un período especial. En vez de poner 14 etiquetas o una leyenda, sombreás suavemente el fondo de esos 14 días. El cerebro entiende instantáneamente: "lo que está dentro de la zona sombreada es el período de campaña". No hace falta texto adicional.

### Closure (Cierre)

**El principio:** el cerebro completa formas incompletas automáticamente. No necesitamos ver los cuatro lados de un cuadrado para percibir un cuadrado; con tres líneas alcanza.

**Aplicación:** este principio es el fundamento de una de las recomendaciones más importantes de Knaflic: **quitá los bordes de los gráficos.** Un gráfico de barras no necesita un rectángulo que lo encierre; el cerebro interpreta la zona de datos como un espacio delimitado por los ejes. El borde es redundante. Peor: compite por atención.

Lo mismo aplica a los fondos de diferentes colores, los efectos de sombra y los degradados. Todo eso es información que el cerebro tiene que procesar para concluir que no significa nada. Como dijo Tufte: "si la tinta no representa datos, eliminarla es ganancia".

**Ejemplo.** Compará un gráfico de Excel con configuración por defecto contra uno con closure aplicado:

| Elemento | Configuración por defecto (desorden) | Con principio de closure (limpio) |
|---|---|---|
| Borde del gráfico | Línea negra gruesa alrededor del área completa | Sin borde |
| Fondo del área de gráfico | Gris claro por defecto | Blanco, desaparece en el fondo de la diapositiva |
| Ejes | Línea negra en los cuatro lados | Solo el eje izquierdo (Y) y el inferior (X) |
| Líneas de cuadrícula | Líneas grises medianamente visibles | Eliminadas o gris muy claro casi imperceptible |

### Continuity (Continuidad)

**El principio:** el ojo sigue el camino más suave y continuo. Cuando dos líneas se cruzan, el cerebro prefiere verlas como líneas que siguen de largo, no como líneas que doblan en la intersección.

**Aplicación:** en un gráfico de línea, el ojo sigue naturalmente la trayectoria de la línea. Las líneas de cuadrícula horizontales o verticales gruesas interrumpen esa continuidad — son obstáculos visuales. Si las líneas de cuadrícula son más prominentes que la línea de datos, el ojo sigue la cuadrícula, no los datos. La solución es atenuarlas al mínimo o eliminarlas. Wilke, en *Fundamentals of Data Visualization*, es aún más tajante: en muchos casos, eliminar completamente las líneas de cuadrícula produce gráficos más claros, sobre todo cuando los valores están etiquetados directamente.

**Ejemplo.** Un gráfico de ingresos diarios por 365 días con líneas de cuadrícula gruesas cada 50 unidades: la línea de datos — que es lo único que importa — compite visualmente con 15 líneas horizontales y 12 líneas verticales. Al eliminar las gridlines, la línea de ingresos queda sola en el espacio y cualquier quiebre, pico o valle es inmediatamente visible. Si la audiencia necesita leer un valor exacto, es mejor etiquetar puntos específicos que recargar todo el gráfico con una grilla.

### Connection (Conexión)

**El principio:** objetos conectados visualmente — por una línea, una flecha, una banda — se perciben como un grupo o secuencia. Es el principio que hace que los gráficos de línea funcionen: conectamos los puntos y entendemos la trayectoria.

**Aplicación:** es el fundamento de por qué un gráfico de línea es mejor que un gráfico de barras para mostrar evolución temporal. Las barras son objetos separados; la línea es una conexión continua. Para tendencias en el tiempo, la conexión visual entre puntos transmite dirección y velocidad de cambio de forma inmediata. Las barras no tienen esa propiedad; obligan al ojo a saltar de barra en barra y reconstruir mentalmente la tendencia.

---

## Contraste no estratégico = ruido visual

Knaflic lo resume con una imagen potente: "Es fácil ver un halcón en un cielo lleno de palomas. Pero a más variedad de aves, más difícil se vuelve encontrarlo."

El contraste — diferencias marcadas de color, tamaño, forma o posición — es la herramienta más poderosa para guiar la atención. Pero su poder funciona porque el cerebro asume que las diferencias visuales señalan diferencias de significado. Si todo en tu gráfico es diferente de todo, entonces nada es diferente de nada. El contraste se diluye y perdés la capacidad de destacar.

El problema es que las herramientas de visualización — Excel, matplotlib, Tableau — están diseñadas para aplicar variedad visual por defecto. Cada serie de datos recibe un color distinto. Cada barra tiene un borde. Las líneas de cuadrícula vienen activadas. Los marcadores de datos aparecen automáticamente. Todo esto es contraste no estratégico: diferencias visuales que no codifican ninguna diferencia en los datos.

**Ejemplo.** Un gráfico de barras que muestra cantidad de pedidos por canal de venta: tienda física, web, app móvil, teléfono, distribuidor. Excel colorea cada barra de un color distinto: azul, naranja, gris, amarillo, celeste. El cerebro interpreta: "estos cinco canales son conceptualmente diferentes, cada color representa una categoría distinta". Hasta ahí bien. Pero en el gráfico siguiente — misma presentación — las barras representan "meta del mes" y cada mes tiene un color. Ahora el cerebro tiene que desaprender el código de color y aprender uno nuevo en cinco segundos. Si además la paleta incluye una barra roja entre azules, el rojo grita "¡problema!" aunque esa barra sea perfectamente normal. Contraste no estratégico.

La solución: usá un solo color neutro para todas las barras que representan la misma métrica. Reservá el color diferente para lo que realmente es diferente: una barra de alerta, un período anómalo, el dato que querés que la audiencia recuerde.

---

## Método paso a paso para despejar un gráfico

Knaflic propone un proceso sistemático de seis pasos para eliminar el desorden de cualquier gráfico. Vamos a aplicarlo a un ejemplo concreto para que veas la transformación completa.

**Situación de ejemplo:** sos analista de una cadena de supermercados. Preparás un gráfico de barras verticales que muestra el ticket promedio mensual por cliente durante 2024. Querés comunicar que el ticket promedio cayó entre abril y agosto.

```mermaid
flowchart TD
    P1["1️⃣ Quitar bordes<br/>el borde del gráfico<br/>no aporta información"] --> P2["2️⃣ Quitar gridlines<br/>o volverlas gris muy claro<br/>si son necesarias"]
    P2 --> P3["3️⃣ Quitar marcadores<br/>de datos innecesarios<br/>círculos, triángulos extra"]
    P3 --> P4["4️⃣ Limpiar etiquetas<br/>de ejes: rotar, acortar,<br/>eliminar redundancia"]
    P4 --> P5["5️⃣ Etiquetar datos<br/>directamente sobre<br/>el gráfico, no con leyenda"]
    P5 --> P6["6️⃣ Usar color<br/>con moderación y<br/>de manera consistente"]
```

### Paso 1: Quitá el borde del gráfico

El borde — ese rectángulo negro o gris que encierra toda el área del gráfico — es el elemento más innecesario de todos. No existe fuera de los valores por defecto de Excel. En una revista, en un diario, en un dashboard profesional, ningún gráfico serio tiene borde.

En nuestro ejemplo: el gráfico original tiene un borde negro grueso que lo separa del resto de la diapositiva. Lo quitamos. El gráfico ahora flota en el espacio blanco y respira.

### Paso 2: Quitá las líneas de cuadrícula o volvelas gris muy claro

Las gridlines son las líneas horizontales (y a veces verticales) que cruzan el área del gráfico. Su propósito es ayudar a leer valores en el eje Y. En la práctica, rara vez necesitás ese nivel de precisión en un gráfico de comunicación. Si la audiencia necesita el valor exacto del ticket de julio, ponelo en una tabla aparte o etiquetá el punto directamente.

Si decidís mantener gridlines — por ejemplo, porque la audiencia realmente necesita comparar valores con precisión — Knaflic recomienda hacerlas gris muy claro, casi imperceptibles. El color por defecto de Excel para gridlines (#D9D9D9 en versiones recientes) todavía es demasiado visible. Bajá la opacidad o usá un gris como #E8E8E8. El objetivo es que estén disponibles para quien las busque, pero que no compitan con los datos.

En nuestro ejemplo: el gráfico original tiene 12 gridlines horizontales gruesas. Las eliminamos todas. El eje Y es suficiente para dar contexto de escala.

### Paso 3: Quitá los marcadores de datos innecesarios

En gráficos de línea, Excel agrega por defecto un rombo, cuadrado o círculo en cada punto de datos. Knaflic es contundente: en general, los marcadores no agregan información y agregan ruido. La línea sola transmite la tendencia. Solo usá marcadores si tenés pocos puntos (menos de 10–12) y cada valor individual importa.

En nuestro caso es un gráfico de barras, no de línea, pero el principio aplica igual: ¿hay bordes en cada barra? Fuera. ¿Hay etiquetas de datos con dos decimales de precisión? Simplificalas.

### Paso 4: Limpiá las etiquetas de los ejes

Los valores por defecto de los ejes suelen tener más dígitos de los necesarios y un formato que no ayuda. Knaflic recomienda:

- **Quitá los ceros innecesarios.** En vez de "$100,000.00", "$100K". En vez de "0.00%, 5.00%, 10.00%", "0%, 5%, 10%".
- **Abreviá los meses por claridad.** "Enero" en vez de "2024-01-01". O "E", "F", "M" si el espacio es muy limitado y la audiencia conoce el contexto.
- **Eliminá decimales** salvo que la precisión sea esencial para la decisión. Rara vez lo es en un gráfico de comunicación.
- **Sacá el eje vertical secundario** a menos que estés graficando dos métricas con escalas completamente distintas (y aun ahí, considerá separar en dos gráficos).

En nuestro ejemplo: el eje Y original dice "$25,000.00, $30,000.00, $35,000.00". Cambiamos a "$25K, $30K, $35K". El eje X dice "2024-01, 2024-02, 2024-03...". Cambiamos a "Ene, Feb, Mar...". La audiencia sabe que estamos en 2024 porque es el contexto que dimos verbalmente o en el título.

### Paso 5: Etiquetá los datos directamente en vez de usar leyendas

Este es uno de los cambios con mayor impacto por menor esfuerzo. Knaflic lo describe así: cuando la audiencia tiene que mover los ojos del gráfico a la leyenda — que suele estar a la derecha o abajo — y después volver al gráfico para interpretar, estás generando fricción. Esos micro-movimientos oculares se acumulan y cansan.

La alternativa: etiquetá las series directamente sobre los datos. Si son dos líneas, poné el nombre de cada una al final de la línea. Si son barras agrupadas, poné la etiqueta arriba o al lado. Eliminá la leyenda completamente.

En nuestro ejemplo: originalmente hay una leyenda que dice "Ticket promedio 2024". Es redundante; el título ya lo dice. Quitamos la leyenda y liberamos espacio valioso en el gráfico.

### Paso 6: Usá color de forma consistente

Ya tocamos este punto en los principios de la Gestalt, pero merece su propio paso en el método. Después de limpiar todo lo demás, el color es lo que queda. La regla de Knaflic: un color neutro para todos los datos (gris), y un color de acento para lo que querés destacar. La audiencia debe poder cerrar los ojos, abrirlos, y saber instantáneamente dónde mirar.

En nuestro ejemplo: las 12 barras originalmente eran 12 colores (porque Excel). Las volvemos todas grises, **excepto** las barras de abril a agosto — los meses de caída del ticket — que las ponemos en un naranja suave. Sin leer números, sin ver etiquetas, la audiencia ya ve un bloque naranja en el medio del gráfico y entiende: "ahí pasó algo".

**Resumen visual del antes y después:**

| Atributo | Antes (desordenado) | Después (limpio) |
|---|---|---|
| Borde del gráfico | Línea negra gruesa | Sin borde |
| Líneas de cuadrícula | 12 líneas horizontales negras | Sin gridlines |
| Marcadores / bordes de barra | Borde negro en cada barra | Sin bordes |
| Eje Y | $25,000.00, $30,000.00... | $25K, $30K, $35K |
| Eje X | 2024-01, 2024-02... | Ene, Feb, Mar... |
| Leyenda | Recuadro abajo: "Ticket promedio" | Eliminada (título ya lo dice) |
| Color | 12 colores distintos | Todas grises, abril–agosto en naranja |
| Título | "Ventas" (centrado, genérico) | "El ticket promedio cayó un 14% entre abril y agosto de 2024" (izquierda, declarativo) |

El resultado es el mismo dataset, la misma conclusión, pero la versión limpia comunica en un segundo lo que la versión desordenada comunica en veinte. Y la audiencia no siente que "le simplificaron" nada; siente que entendió rápido.

---

## Alineación: el texto que no se lee

Hay un dato que Knaflic cita y que todo analista debería tatuarse: el texto rotado a 45 grados se lee un 52% más lento que el texto horizontal. A 90 grados, la penalización es del 205%.

Sin embargo, abrís cualquier dashboard corporativo y encontrás etiquetas de eje X a 45 grados o peor — a 90 grados. ¿Por qué? Porque el texto horizontal no entra si hay muchas categorías. Pero esa es una solución falsa. Si tus etiquetas no entran horizontales, el problema no es el ángulo; es que tenés demasiadas categorías para un gráfico de barras. Usá un gráfico de barras horizontales, o agrupá categorías menores en "Otros".

**Reglas de alineación de Knaflic:**

1. **Texto siempre horizontal.** Nunca rotado. Nunca en diagonal. Nunca vertical.
2. **Alineación a la izquierda** para títulos, párrafos, y cualquier bloque de texto. El ojo occidental empieza a leer desde la izquierda; el texto centrado obliga a buscar el inicio de cada línea, especialmente en bloques de varias líneas.
3. **Evitá el centrado.** Títulos de gráficos centrados, texto centrado en diapositivas — es la configuración por defecto de PowerPoint y es casi siempre la opción incorrecta. Wilke dedica varias páginas en *Fundamentals of Data Visualization* a demostrar cómo la alineación izquierda produce composiciones más limpias y fáciles de leer.
4. **Gráficos de barras horizontales para categorías con nombres largos.** Si las etiquetas de tus categorías tienen más de 10 caracteres, usá barras horizontales. El texto queda a la izquierda de cada barra, horizontal, perfectamente legible.

**Ejemplo.** Un gráfico de satisfacción por sucursal con 18 sucursales, cada una con nombre como "Sucursal Alto Palermo", "Sucursal Plaza Norte", etc. En barras verticales, las etiquetas abajo rotadas a 45° son un castigo visual. En barras horizontales, cada nombre se lee naturalmente a la izquierda de su barra. Mismos datos, cero fricción.

---

## Espacio en blanco: el silencio entre las notas

Knaflic lo dice con precisión: el espacio en blanco en un gráfico o una diapositiva es como las pausas al hablar. Sin pausas, el discurso se vuelve un murmullo ininteligible. Sin espacio en blanco, la información visual se vuelve ruido.

El espacio vacío no es espacio "desperdiciado". Es espacio que cumple la función de separar, respirar y jerarquizar. Cuando mirás un cartel de la calle y tiene texto de borde a borde, no leés nada. Cuando una página web tiene márgenes generosos, el contenido se siente accesible.

El impulso de "llenar el espacio vacío" es uno de los vicios más difíciles de erradicar para un analista. Ves un rectángulo en blanco abajo de tu gráfico y pensás "puedo poner una tabla de respaldo". Ves margen a la derecha y pensás "puedo agrandar la leyenda". Resistí ese impulso. Preguntate: ¿esto que quiero agregar hace que mi mensaje sea más claro, o solo ocupa un vacío que me incomoda?

Wilke, en *Fundamentals of Data Visualization*, dedica el capítulo 22 al diseño de figuras y argumenta que el espacio en blanco es el recurso de diseño más infravalorado. Un gráfico con margen generoso se ve profesional. Un gráfico apretado contra los bordes se ve amateur, aunque los datos sean los mismos.

**Ejemplo.** Preparás una diapositiva con un gráfico de línea que muestra la evolución de la tasa de conversión. Abajo del gráfico te queda un espacio en blanco del 30% de la diapositiva. Tu primer impulso: agregar un cuadro de texto con notas metodológicas en tamaño 8. Resultado: la diapositiva se siente recargada, el texto chiquito obliga a la audiencia a entrecerrar los ojos, y el mensaje principal se diluye. Alternativa correcta: dejás el espacio en blanco exactamente como está. Agrandás el gráfico para que ocupe el 85% de la diapositiva, con márgenes parejos a los cuatro costados. Si la nota metodológica es indispensable, va en un documento aparte o en una diapositiva de apéndice.

---

## "Clutter is your enemy"

Knaflic cierra el capítulo 3 con una frase que funciona como mantra: *"Clutter is your enemy. Ban it from your visuals!"* El desorden es tu enemigo. Desterralo de tus gráficos.

No se trata de estética. No se trata de que el gráfico "se vea lindo". Se trata de respeto por el tiempo y la atención de tu audiencia. Cada segundo que alguien pasa decodificando elementos visuales innecesarios es un segundo que no pasa pensando en tu mensaje. Y en una reunión de gerencia, donde tenés quince minutos y competís con otras diez prioridades, cada segundo cuenta.

**Lista de verificación para limpiar cualquier gráfico (Knaflic, capítulo 3):**

| Elemento | Preguntate | Acción recomendada |
|---|---|---|
| Borde del gráfico | ¿Agrega información? | Quitarlo siempre |
| Gridlines | ¿La audiencia necesita leer valores exactos? | Quitarlas o volverlas gris muy claro |
| Marcadores de datos | ¿Cada punto individual requiere atención? | Quitarlos si son más de 10–12 puntos |
| Leyenda | ¿Puedo etiquetar los datos directamente? | Eliminar la leyenda, etiquetar sobre los datos |
| Colores múltiples | ¿Cada color codifica una categoría distinta? | Un solo color neutro + un color de acento |
| Decimales en ejes | ¿La decisión necesita precisión de centavos? | Redondear, abreviar con K/M |
| Texto rotado | ¿Estoy rotando texto porque no entra? | Cambiar a barras horizontales o agrupar categorías |
| Títulos centrados | ¿Mi audiencia lee de derecha a izquierda? | Alinear títulos a la izquierda |
| Fondos de color | ¿El fondo significa algo? | Fondo blanco, sin degradados |
| Efectos 3D y sombras | ¿Esto es un videojuego? | Nunca. Jamás. |

Practicá esta lista con cada gráfico que generes. Al principio vas a sentir que estás "dejando el gráfico pelado". Es normal. Con el tiempo, vas a ver un gráfico limpio y el gráfico cargado te va a parecer ruidoso e infantil. Ese es el momento en que desarrollaste criterio visual.

En la próxima sección, vamos a dar el paso siguiente: una vez que el gráfico está limpio, ¿cómo guiamos la atención de la audiencia exactamente adonde queremos que mire?

---

⬅ [Anterior: 12.1 Contexto: análisis exploratorio vs. explicativo](01-contexto-analisis-exploratorio-vs-explicativo.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.3 Dirigir la atención con atributos preatentivos](03-dirigir-la-atencion-con-atributos-preatentivos.md)

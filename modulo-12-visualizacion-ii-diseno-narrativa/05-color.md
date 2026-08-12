# 12.5: Color

El color es el atributo visual más poderoso que tenés a disposición —y el más fácil de usar mal. Bien usado, guía la mirada, agrupa categorías, revela patrones y evoca la emoción correcta. Mal usado, miente, confunde, excluye al 8% de tu audiencia masculina y hace que tu gráfico parezca un arcoíris sin sentido.

En esta sección vamos a cubrir cuándo y cómo usar cada tipo de paleta, cómo diseñar para daltonismo, por qué el color nunca debe ser el único canal de información, y cómo integrar color con identidad de marca sin sacrificar claridad.

> ⬅ [Anterior: 12.4 Tinta proporcional y el legado de Tufte](04-tinta-proporcional-y-el-legado-de-tufte.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.6 Multipanel, títulos y tablas](06-multipanel-titulos-y-tablas.md)

---

## Color para distinguir categorías: paletas cualitativas

Cuando tus datos son **categóricos** —marcas, países, segmentos de cliente, tipos de producto—, necesitás una paleta **cualitativa**. Su función es decir "esto es distinto de aquello", no "esto es más que aquello". Los colores de una paleta cualitativa deben tener el mismo peso visual: ninguno debe destacar más que otro.

**Ejemplo.** Un gráfico de torta de participación de mercado de cinco aerolíneas en rutas domésticas. Usamos una paleta cualitativa de cinco colores de similar intensidad. El ojo ve cinco categorías distintas, sin que ninguna grite más que las demás.

### Límite práctico: 3 a 5, máximo 8

Wilke es tajante en el capítulo 19: con más de 5 colores cualitativos distintos en un mismo gráfico, el lector ya no puede emparejar cada color con su categoría en la leyenda. El ojo va y viene, se pierde, se frustra. Con 8 o 10 colores, ni siquiera distinguís algunos tonos entre sí.

**Ejemplo.** Un gráfico de líneas con 12 productos, cada uno de un color distinto. La leyenda tiene 12 cuadraditos de colores. El producto "Lácteos orgánicos" es verde #4C9F70 y el producto "Lácteos convencionales" es verde #5BA87A. A simple vista son el mismo color. El lector no sabe cuál es cuál.

**Qué hacer cuando tenés más de 8 categorías:**
1. **Agrupá.** ¿Realmente necesitás mostrar los 12 productos por separado? Quizás podés agruparlos en 4 categorías (lácteos, bebidas, panadería, limpieza).
2. **Usá small multiples.** Un panel por producto, eliminando la necesidad de colores distintos.
3. **Etiquetá directamente.** En vez de leyenda, poné el nombre de cada línea al final de la línea. Con 12 etiquetas podés necesitar separar el gráfico en dos.

| Categorías | Estrategia recomendada |
|---|---|
| 2-3 | Paleta cualitativa + etiquetado directo |
| 4-5 | Paleta cualitativa + leyenda o etiquetas directas |
| 6-8 | Paleta cualitativa + etiquetas directas (obligatorio) |
| 9+ | Agrupar, small multiples o separar en múltiples gráficos |

---

## Color para representar valores: paletas secuenciales

Cuando tus datos son **numéricos** y querés que el color comunique magnitud —ingresos por región, temperatura, tasa de conversión—, necesitás una paleta **secuencial monotónica**. La clave: la **luminosidad** (qué tan claro u oscuro se ve el color) debe variar de manera uniforme y en una sola dirección.

**Ejemplo.** Un mapa de coropletas de ventas por estado. La paleta va de azul muy claro (ventas bajas, <$1M) a azul medio ($1M-$5M) a azul oscuro (ventas altas, >$10M). Cualquier lector, incluso en blanco y negro, entiende que más oscuro = más ventas. La progresión es intuitiva.

**Cómo construir una buena paleta secuencial:**
1. Elegí un solo tono (hue) o una transición suave entre dos tonos cercanos.
2. Variá la **luminosidad** de manera uniforme: cada paso debe verse como un incremento perceptualmente equivalente.
3. Probá la paleta en escala de grises (desaturando la imagen). Si los pasos siguen siendo distinguibles, la paleta funciona.

**Ejemplo.** Tasa de ocupación hotelera mensual (60% a 95%). Paleta de amarillo pálido (60%) a azul oscuro (95%). La transición es suave y uniforme: cada 5 puntos porcentuales adicionales se perciben como un salto de igual magnitud visual. Si usáramos una paleta no monotónica, algunos saltos se verían enormes y otros invisibles.

### Multi-tono secuencial

A veces conviene usar **dos tonos** en la misma paleta secuencial para ampliar el rango perceptible. Por ejemplo, de crema a naranja a rojo oscuro. La luminosidad sigue siendo el canal principal, pero el cambio de tono ayuda a diferenciar mejor los extremos.

**Ejemplo.** Mapa de calor de ingresos por cliente. Paleta de tres tonos: amarillo pálido → naranja → rojo oscuro. Los clientes de bajo valor son amarillos, los de valor medio son naranjas, los de alto valor son rojo intenso. La doble codificación (luminosidad + tono) hace que los niveles extremos sean inconfundibles.

---

## El problema de la escala arcoíris (*rainbow*)

La escala arcoíris (rojo → naranja → amarillo → verde → azul → violeta) es probablemente la paleta por defecto más usada en software de visualización. También es, según Wilke, una de las peores elecciones posibles para representar valores numéricos. El motivo es matemático: **no es monotónica en luminosidad**.

El arcoíris es una escala **circular**: el rojo y el violete están uno al lado del otro en el espectro físico, pero en los extremos opuestos de la paleta visual. La luminosidad sube y baja a lo largo de la escala (el amarillo es mucho más brillante que el rojo o el azul), creando **bandas falsas** donde el ojo percibe fronteras que no existen en los datos.

**Ejemplo.** Un mapa de temperatura promedio por provincia argentina, coloreado con escala arcoíris. Las provincias del norte (25-30°C) aparecen en rojo. Las del centro (18-22°C) en verde. Las del sur (5-12°C) en azul. Tres problemas:
1. El salto visual entre rojo y verde es enorme, pero la diferencia real puede ser de solo 5°C.
2. El salto entre azul claro y azul oscuro es sutil, pero la diferencia real puede ser de 15°C (de Tierra del Fuego a la costa patagónica).
3. El amarillo (el color más brillante del arcoíris) aparece en el medio de la escala, creando un "pico" visual artificial donde los datos no tienen ningún pico.

**La alternativa:** una paleta secuencial monotónica. Por ejemplo, de azul claro a azul oscuro, o de amarillo pálido a rojo oscuro. Las diferencias visuales ahora sí son proporcionales a las diferencias en los datos.

> **Regla:** si tus datos son numéricos y el color codifica magnitud, nunca uses la escala arcoíris. Usá una paleta secuencial monotónica.

---

## Diseñar para daltonismo (CVD)

Aproximadamente el **8% de los hombres** y el **0.5% de las mujeres** tienen alguna forma de deficiencia en la visión del color (*color vision deficiency*, CVD). La forma más común es la **deuteranomalía** (dificultad para distinguir rojo y verde), que afecta a ~6% de los hombres. Le sigue la protanomalía (también rojo-verde, ~2%) y la tritanomalía (azul-amarillo, muy rara).

Si tu gráfico usa rojo y verde como colores principales, uno de cada doce hombres de tu audiencia **no va a poder leerlo**. En una sala de 24 gerentes, estadísticamente hay al menos uno que no distingue tus colores.

### La paleta cualitativa de Okabe-Ito

Masataka Okabe y Kei Ito propusieron una paleta de 8 colores que funciona para **todos los tipos de daltonismo**, incluyendo monocromatismo total (visión en escala de grises). Es la paleta cualitativa más segura que existe:

| Color | Nombre | Uso típico |
|---|---|---|
| #000000 | Negro | Texto, líneas principales |
| #E69F00 | Naranja | Categoría A |
| #56B4E9 | Azul cielo | Categoría B |
| #009E73 | Verde azulado | Categoría C |
| #F0E442 | Amarillo | Categoría D |
| #0072B2 | Azul oscuro | Categoría E |
| #D55E00 | Rojo anaranjado | Categoría F |
| #CC79A7 | Rosa | Categoría G |

**Ejemplo.** Gráfico de barras de satisfacción del cliente por segmento (Premium, Estándar, Básico, Nuevo). Usamos naranja (#E69F00) para Premium, azul cielo (#56B4E9) para Estándar, verde azulado (#009E73) para Básico, y amarillo (#F0E442) para Nuevo. Un lector con deuteranomalía distingue los cuatro colores sin problema. Un lector con visión normal también. Nadie queda afuera.

### Escalas divergentes seguras para daltonismo

Para escalas **divergentes** —donde hay un punto medio neutro y dos direcciones opuestas (por ejemplo, variación porcentual negativa vs. positiva, o desempeño por debajo vs. por encima de la meta)—, **nunca uses rojo puro vs. verde puro**. Es la combinación más problemática para el daltonismo.

**Alternativas de ColorBrewer (diseñadas por Cynthia Brewer específicamente para daltonismo):**

- **Naranja-morado:** naranja para valores bajos, blanco/gris para el centro, morado para valores altos. Funciona para todos los tipos de CVD.
- **Azul-naranja:** azul para un extremo, gris claro para el centro, naranja para el otro extremo.
- **Magenta-verde:** magenta para valores bajos, blanco para el centro, verde para valores altos. Contraintuitivo pero funciona porque magenta y verde están lo suficientemente separados en luminosidad.

**Ejemplo.** Variación de ventas por sucursal respecto al mes anterior (-15% a +22%). En vez de rojo para caídas y verde para subidas, usamos naranja (#D55E00) para caídas, gris claro para variaciones menores a ±3%, y azul (#0072B2) para subidas. Un lector daltónico distingue los extremos por luminosidad (naranja más claro que azul), y la separación de tonos refuerza la distinción para lectores con visión normal.

---

## Codificación redundante: el color no puede estar solo

Wilke dedica el capítulo 20 a un principio fundamental: **el color nunca debe ser el único canal de información**. Si tu gráfico solo funciona cuando el lector distingue los colores, tu gráfico es frágil.

Tres razones para la redundancia:
1. **Daltonismo.** Como vimos, ~8% de tu audiencia masculina no distingue ciertos colores.
2. **Impresión en blanco y negro.** Muchos reportes se imprimen. Tu gráfico debería funcionar en escala de grises.
3. **Fotocopias.** Si alguien fotocopia tu reporte, los colores se pierden o se distorsionan.

### Técnicas de codificación redundante

**1. Forma + color.** Para gráficos de dispersión con categorías, usá color **y** forma simultáneamente: círculos rojos para el grupo A, triángulos azules para el grupo B. Si el color falla, la forma salva la distinción.

**Ejemplo.** Segmentación de clientes en un scatterplot de frecuencia vs. ticket promedio. Grupo "Premium": círculo naranja. Grupo "Estándar": triángulo azul. Grupo "En riesgo": cuadrado gris. Si un lector no distingue naranja de azul, los círculos, triángulos y cuadrados le dan la información que necesita.

**2. Etiquetado directo, no leyendas.** En vez de poner una leyenda a la derecha que diga "■ Premium  ■ Estándar  ■ En riesgo", etiquetá cada grupo directamente sobre o junto a sus puntos. El texto no depende del color.

**Ejemplo.** Un gráfico de líneas con tres productos: "Lácteos", "Bebidas", "Panadería". En vez de una leyenda con tres líneas de colores, el nombre de cada producto aparece al final de su línea respectiva. Lácteos en azul con el texto "Lácteos" en azul al lado del último punto. Bebidas en naranja con el texto "Bebidas" en naranja. No hay leyenda. No hay ambigüedad. Funciona en color y en blanco y negro (porque el texto reemplaza al color).

**3. Ordenar la leyenda para que coincida con el orden visual.** Si insistís en usar leyenda, las entradas deben aparecer en el **mismo orden** en que los elementos aparecen visualmente en el gráfico. Si las líneas se apilan de arriba a abajo como Lácteos → Bebidas → Panadería, la leyenda debe decir Lácteos → Bebidas → Panadería. Esto reduce la carga cognitiva de emparejar colores con etiquetas.

**4. Texturas y tramas (último recurso).** Para gráficos de barras que van a imprimirse en blanco y negro, podés usar sombreados distintos en vez de colores. Pero es una solución de compromiso: las tramas pueden generar vibración visual (chartjunk de Tufte). Mejor usar niveles de gris.

| Canal | ¿Suficiente por sí solo? | Combinalo con... |
|---|---|---|
| Color | No (daltonismo, B&N, fotocopias) | Forma, posición, texto, tamaño |
| Forma | No (muchas formas confunden) | Color, etiquetas directas |
| Texto (etiquetas) | Sí (pero consume espacio) | Posición, color (como refuerzo) |
| Posición | Sí (en gráficos de puntos/líneas) | Color, forma (opcional) |

---

## Fondo oscuro: consideraciones de color invertido

Knaflic dedica un caso de estudio en su capítulo 8 al diseño sobre fondo oscuro —una tendencia cada vez más común en dashboards, presentaciones y modos oscuros de aplicaciones.

La regla fundamental del fondo oscuro: **lo que está más lejos del negro destaca más.** Sobre fondo negro:
- El blanco puro es **extremadamente** llamativo. Usalo con moderación (títulos, valores clave).
- El amarillo y el cian también destacan mucho sobre negro.
- Los colores oscuros (azul marino, verde oscuro, rojo oscuro) desaparecen contra el fondo.
- Las líneas finas y los textos chicos en gris medio se vuelven ilegibles.

**Ejemplo.** Dashboard ejecutivo de KPIs sobre fondo oscuro (#1A1A1A). Los números grandes de cada KPI van en blanco (#FFFFFF). Las etiquetas de categoría van en gris claro (#B0B0B0). Las líneas de tendencia usan colores brillantes pero no saturados al máximo: naranja (#FF9F40) para ventas, cian (#40E0D0) para margen. Las gridlines, si las hay, son gris muy oscuro (#333333) para que no compitan con los datos. El resultado: jerarquía visual clara, sin fatiga ocular.

**Lo que NO funciona sobre fondo oscuro:**
- Texto negro o gris oscuro (invisible).
- Colores muy saturados y oscuros (se confunden con el fondo).
- Rojo puro y azul puro uno al lado del otro: sobre fondo oscuro generan una vibración cromática molesta llamada *cromostereopsis*.
- Líneas finas en gris medio (< #888888): se pierden.

**Ejemplo.** Una presentación corporativa usa fondo azul marino (#0F1A3C). Los gráficos heredan el tema de Excel estándar: barras azules, texto negro, gridlines grises. Resultado: las barras azules sobre fondo azul marino son invisibles. El texto negro sobre fondo oscuro no se lee. La presentación es un fracaso visual. Solución: invertir todo —barras blancas o amarillo pálido, texto blanco, gridlines suprimidas— y recalibrar la paleta completa para fondo oscuro.

---

## El tono del color evoca emoción

Knaflic, en el capítulo 5, insiste en que el color no solo comunica datos: comunica **tono emocional**. La misma información, con distinta paleta, puede sentirse como una celebración, una advertencia, un análisis neutral o una emergencia.

**Ejemplo 1 — Artículo sobre una app de citas.** El artículo analiza patrones de uso de una aplicación de citas online. La paleta usa magenta vibrante, naranja cálido y púrpura. Los colores son juveniles, energéticos y ligeramente provocativos. Reflejan el contexto: citas, conexión, emoción. Una paleta de grises y azules corporativos mataría el tono del artículo.

**Ejemplo 2 — Reporte financiero anual.** El reporte muestra ingresos, EBITDA, flujo de caja y deuda. La paleta usa azul corporativo, grises sobrios y un solo color de acento (verde oscuro) para destacar los resultados positivos. Los colores comunican seriedad, precisión, confianza. Una paleta de arcoíris haría que el reporte pareciera poco profesional.

**Ejemplo 3 — Alerta de ciberseguridad.** Un dashboard de monitoreo muestra el estado de 200 servidores. Los servidores comprometidos se muestran en rojo intenso. Es el único uso del rojo en toda la interfaz. Cuando un operador ve rojo, su atención va directo al problema. El tono emocional —urgencia, peligro— está perfectamente calibrado con el contexto.

> **Principio:** preguntate "¿qué quiero que sienta mi audiencia cuando vea este gráfico?". Si la respuesta es "confianza y precisión", usá colores sobrios. Si es "energía y novedad", usá colores vibrantes. Si es "alerta", reservá el rojo exclusivamente para lo que requiere acción inmediata.

---

## Colores de marca (*brand colors*)

Si tu organización tiene colores de marca definidos, usalos. Pero con inteligencia:

1. Identificá **1 o 2 colores de marca** que van a ser los protagonistas del gráfico.
2. Todo lo demás —categorías secundarias, contexto, gridlines, fondos— va en **grises**.
3. No intentes usar los 5 colores de la paleta corporativa en un mismo gráfico. El resultado es un carnaval.

**Ejemplo.** Una empresa de logística cuyo color de marca es naranja (#FF6B00). Un gráfico de barras de tiempos de entrega por sucursal:
- La sucursal que estás analizando: barra naranja (#FF6B00).
- Las otras 4 sucursales (contexto): barras gris medio (#999999).
- La meta de tiempo de entrega: línea horizontal punteada en gris oscuro (#666666).
- Título y etiquetas: gris oscuro.
- Fondo: blanco.

Resultado: el ojo va instantáneamente a la barra naranja. El color de marca cumple su función de identidad **y** dirige la atención al dato más importante. Las otras barras, en gris, proveen contexto sin competir.

**Ejemplo.** La misma empresa quiere mostrar la evolución de tres métricas clave (entregas a tiempo, costo por envío, satisfacción del cliente) en un dashboard. En vez de asignar un color de marca distinto a cada métrica, usan **el mismo naranja** para las tres líneas de tendencia, y diferencian las métricas por **posición** (tres paneles separados en small multiples) y por **etiquetas**. La marca es consistente; la información es clara.

---

## Color con moderación y consistencia

Knaflic, en el capítulo 4, establece una regla simple pero poderosa:

> **Usá color con moderación. Y cuando lo uses, usalo de manera consistente en toda tu comunicación.**

Moderación significa: si todo tiene color, nada tiene color. El color solo llama la atención cuando el resto es gris. Si cada barra, cada línea, cada título y cada etiqueta tiene un color distinto, el gráfico es un ruido cromático donde nada destaca.

**Ejemplo.** Antes y después en un mismo reporte trimestral.

*Antes:* el reporte tiene 12 gráficos. Cada uno usa una paleta distinta: uno tiene barras verdes y azules, otro líneas rojas y naranjas, otro una torta con 7 colores. No hay criterio unificado. La sección de ventas usa verde para "Crecimiento" en un gráfico y rojo en otro. El lector no sabe si rojo es bueno o malo.

*Después:* el reporte unifica todo bajo un esquema consistente:
- **Azul corporativo (#1A5276):** siempre = datos de la empresa o del período actual.
- **Gris (#B0B0B0):** siempre = comparación, período anterior, promedio de industria.
- **Naranja (#E67E22):** siempre = meta u objetivo.
- **Verde (#27AE60):** siempre = variación positiva.
- **Rojo (#E74C3C):** siempre = variación negativa (usado solo en 2 de los 12 gráficos).

El lector ya no tiene que reaprender el significado de los colores en cada página. La consistencia reduce la carga cognitiva y acelera la comprensión.

---

## Aplicación integrada: diseñar la paleta de un proyecto

Supongamos que estás preparando el reporte mensual de desempeño para una cadena de cafeterías. Tenés 6 gráficos que cubren: ventas por sucursal, ticket promedio, productos más vendidos, satisfacción del cliente, ausentismo del personal, y margen operativo.

**Paso 1 — Identificá los colores de marca.** La cadena se llama "Brote" y su identidad visual usa verde musgo (#5B7553) y crema (#F5F0E1).

**Paso 2 — Definí la paleta funcional.**

| Rol del color | Color | Cuándo usarlo |
|---|---|---|
| Marca / principal | Verde musgo #5B7553 | Datos de Brote en el período actual |
| Secundario | Crema #F5F0E1 | Fondo de dashboard (opcional, usar con moderación) |
| Contexto | Gris medio #999999 | Período anterior, sucursales de referencia |
| Positivo | Verde esmeralda #2ECC71 | Variaciones favorables (>+2%) |
| Negativo | Rojo coral #E74C3C | Variaciones desfavorables (<-2%) |
| Neutro | Gris claro #DDDDDD | Gridlines, bordes, separadores |

**Paso 3 — Verificá daltonismo.** Probamos la paleta en un simulador de deuteranomalía:
- Verde musgo vs. verde esmeralda: se distinguen por luminosidad (musgo es más oscuro).
- Rojo coral vs. verde esmeralda: aunque ambos se ven amarronados, la luminosidad del coral es mayor, lo que los diferencia.
- Agregamos **codificación redundante**: las variaciones positivas llevan una flecha hacia arriba (↑) y las negativas hacia abajo (↓), además del color.

**Paso 4 — Aplicá consistencia.** Los 6 gráficos del reporte usan exactamente esta misma paleta. En todos ellos, verde musgo = Brote período actual. En todos, ↑ verde = favorable. En todos, ↓ rojo = desfavorable.

**Paso 5 — Moderación.** De los 6 gráficos, solo 2 usan rojo (los que muestran métricas con variaciones negativas). En los otros 4, el rojo ni aparece. El gris domina. El verde musgo dirige la atención a lo importante. La paleta no grita.

---

## Puntos clave de esta sección

- **Paletas cualitativas:** para distinguir categorías. Todos los colores con igual peso visual. Máximo 3-5 categorías; 8-10 es el límite absoluto.
- **Paletas secuenciales monotónicas:** para representar valores numéricos. Variación uniforme de luminosidad. Ejemplo: azul claro → azul oscuro.
- **Escala arcoíris:** no la uses para valores. Es circular, no monotónica, crea patrones falsos y oculta diferencias reales.
- **Daltonismo (CVD):** ~8% de hombres no distinguen rojo-verde. Usá la paleta de Okabe-Ito para cualitativas y variantes de ColorBrewer (naranja-morado, azul-naranja) para divergentes.
- **Codificación redundante:** el color nunca debe ser el único canal. Combiná con forma, posición, etiquetas directas. Ordená la leyenda para que coincida con el orden visual de los datos.
- **Fondo oscuro:** lo más lejos del negro destaca más. Blanco y amarillo son muy llamativos. Los colores oscuros desaparecen. Rediseñá la paleta completa, no solo inviertas colores.
- **Tono emocional:** ajustá la paleta al contexto. Vibrante para citas online, sobrio para finanzas, rojo solo para alertas.
- **Colores de marca:** 1-2 colores protagonistas; el resto en grises. Consistencia en toda la comunicación.
- **Moderación:** si todo tiene color, nada destaca. Reservá los colores intensos para lo que requiere acción.

---

⬅ [Anterior: 12.4 Tinta proporcional y el legado de Tufte](04-tinta-proporcional-y-el-legado-de-tufte.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.6 Multipanel, títulos y tablas](06-multipanel-titulos-y-tablas.md)

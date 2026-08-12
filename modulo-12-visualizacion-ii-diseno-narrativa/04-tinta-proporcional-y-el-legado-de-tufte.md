# 12.4: Tinta proporcional y el legado de Tufte

Edward Tufte publicó *The Visual Display of Quantitative Information* en 1983. Cuatro décadas después, sus ideas siguen siendo la columna vertebral de cualquier gráfico que se respete. En esta sección vamos a recorrer los principios que Tufte estableció —tinta de datos, factor de mentira, integridad gráfica— y cómo se conectan con las advertencias de Huff sobre gráficos engañosos y con las recomendaciones prácticas de Wilke sobre escalas y proporciones.

No es teoría académica: cada principio tiene consecuencias directas sobre si tu audiencia entiende los números o se va con una impresión equivocada.

> ⬅ [Anterior: 12.3 Dirigir la atención con atributos preatentivos](03-dirigir-la-atencion-con-atributos-preatentivos.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.5 Color](05-color.md)

---

## Principio de tinta proporcional

Wilke lo formula de manera brutalmente simple en el capítulo 17 de *Fundamentals of Data Visualization*:

> **Lo que el ojo percibe debe ser proporcional al dato que representa.**

Si un valor es el doble de otro, el elemento visual que lo representa debe verse exactamente el doble de grande. Suena obvio. Pero se viola todo el tiempo.

El caso más común es el **gráfico de barras con escala lineal**. En un gráfico de barras, la longitud de la barra codifica el valor. Para que la percepción sea proporcional al dato, **las barras deben empezar en cero**. Siempre.

**Ejemplo.** Dos barras representan las ventas mensuales de dos sucursales: Sucursal A vendió $50,000 y Sucursal B vendió $52,500. Si el eje Y arranca en $48,000, la barra de B ($52,500) mide el triple que la de A ($50,000). El ojo ve "B triplica a A", pero la diferencia real es solo 5%. Estás mintiendo, aunque no quieras.

> **Regla:** si usás barras, el eje Y empieza en cero. Si tus datos están todos lejos de cero y las diferencias entre ellos son lo que importa, no uses barras: usá un dot plot (gráfico de puntos), donde la posición del punto codifica el valor y podés recortar el eje al rango relevante sin engañar.

**Ejemplo.** Expectativa de vida en ocho países latinoamericanos (2023). Todos los valores están entre 72 y 82 años. Con barras que empiezan en cero, las ocho barras miden ~75-85% del alto del gráfico y las diferencias entre países son casi invisibles. Con un dot plot que muestra el eje de 70 a 85, las diferencias entre Costa Rica (80.3), Chile (81.2) y Panamá (78.9) saltan a la vista, y cada punto está en la posición correcta. No hay engaño: el ojo compara posiciones, no longitudes.

| Situación | Gráfico recomendado | El eje Y... |
|---|---|---|
| Datos desde cero, diferencias amplias | Barras | Empieza en 0 |
| Datos lejos de cero, diferencias finas | Dot plot | Recortado al rango relevante |
| Dos categorías, comparación de magnitudes | Barras horizontales | Empieza en 0 |
| Muchas categorías, valores similares | Dot plot o heatmap | Según corresponda |

### Áreas y volúmenes: la trampa de las dos dimensiones

El principio de tinta proporcional se complica cuando el elemento visual tiene **área** o **volumen** en vez de longitud. El ojo humano es pésimo para comparar áreas y pésimo para comparar volúmenes.

**Ejemplo.** Un gráfico de burbujas muestra el market share de tres competidores: Empresa X (30%), Empresa Y (45%), Empresa Z (25%). Si la burbuja de Y se dibuja con el triple de **radio** que la de Z —porque el diseñador mapeó el valor al radio—, el ojo percibe un área 9 veces mayor (porque el área crece con el cuadrado del radio). La diferencia real es 45% vs. 25% (1.8×), pero la diferencia visual es 9×. El *lie factor* de este gráfico sería 9 / 1.8 = 5.0. Un desastre.

> **Regla de oro para áreas:** si usás burbujas, círculos o cualquier gráfico basado en área, mapeá el dato al **área** del elemento, no a su radio. Área = π × r², así que r = √(valor / π). O mejor aún: poné los números directamente sobre las burbujas para que el lector no tenga que adivinar.

---

## Tinta de datos (*data-ink ratio*)

Tufte introdujo el concepto de **tinta de datos** —la tinta (o píxeles) que representa los datos mismos— y la contrastó con la **tinta total** del gráfico. La fórmula es:

> **Data-ink ratio = tinta de datos / tinta total**

La meta: maximizar este cociente. Toda tinta que no representa un dato debería eliminarse, a menos que tenga una función comunicativa clara. Tufte sugiere que un buen gráfico debería apuntar a un ratio **> 0.7**.

**Ejemplo.** Un gráfico de línea de ventas trimestrales ($2.1M, $2.4M, $1.8M, $2.9M, $3.1M). Versión "decorada": fondo gris con gradiente, gridlines gruesas cada $100K en negro, puntos de datos con efectos 3D y sombra, borde doble alrededor del área del gráfico, título en WordArt. La tinta de datos (la línea y cuatro etiquetas) es apenas un 20% de la tinta total. Data-ink ratio ≈ 0.2.

Versión limpia: fondo blanco, sin gridlines, línea negra fina, etiquetas de valor sobre cada punto, sin bordes. La tinta de datos es ahora un 75% de la tinta total. Data-ink ratio ≈ 0.75. El gráfico es más fácil de leer y la atención va directo a los datos, no a la decoración.

**Cómo aplicar el data-ink ratio en la práctica:**

1. **Eliminá los bordes.** El marco alrededor del gráfico rara vez aporta información. Si acaso, dejá solo los ejes.
2. **Eliminá o atenuá las gridlines.** Si las necesitás para leer valores con precisión, que sean gris muy claro, no negras.
3. **Eliminá fondos de color.** El fondo del gráfico no contiene datos. Que sea blanco (o transparente).
4. **Eliminá efectos 3D, sombras y degradados.** Son tinta que no representa datos.
5. **Eliminá las leyendas cuando puedas etiquetar directamente.** Si tenés tres líneas de colores, poné el nombre de cada una al lado de la línea, no en una cajita separada que obliga al ojo a ir y venir.
6. **Eliminá marcas de graduación redundantes.** Si ya tenés etiquetas en los ejes cada $500K, no necesitás marcas cada $100K.

> **Advertencia:** maximizar data-ink no significa eliminar TODO lo que no es dato. Un título, etiquetas de ejes y anotaciones son tinta "no-dato" pero tienen función comunicativa. La pregunta no es "¿esto es dato?" sino "¿esto ayuda a entender los datos?".

---

## Chartjunk: decoración que no cuenta historia

Tufte acuñó el término **chartjunk** para describir la decoración visual que no comunica información sobre los datos. Es ruido. Distrae. Resta. Identificó tres tipos principales:

### 1. Patrones de moiré y vibración

Cuando usás tramas de líneas cruzadas, cuadrículas densas o patrones repetitivos muy finos, el ojo percibe movimientos y vibraciones que no existen en los datos. Son artefactos visuales creados por el diseño, no por la información.

**Ejemplo.** Un gráfico de barras de ingresos por segmento con relleno de rayas diagonales en cuatro ángulos distintos. Las rayas generan un efecto óptico molesto que dificulta comparar las alturas de las barras. Reemplazar las tramas por colores sólidos (o por grises de distinta intensidad) elimina la vibración y hace la comparación directa.

### 2. Gridlines pesadas

Las líneas de cuadrícula oscuras y gruesas compiten visualmente con los datos. Tufte las llama "dark grid lines: chartjunk par excellence".

**Ejemplo.** Un dashboard financiero muestra el ROA de seis unidades de negocio con gridlines negras cada 1%. El ojo se va a la cuadrícula, no a las barras. Solución: gridlines gris muy claro (#E0E0E0), o mejor aún, eliminarlas por completo y etiquetar las barras directamente con el valor. Si tu audiencia necesita leer valores con precisión, poné los números sobre las barras, no confíes en que los lean del eje.

### 3. El "pato" (*the duck*)

Tufte cuenta la historia del edificio *Big Duck* en Long Island: un local de venta de patos con forma de pato gigante. La forma es decoración que se convirtió en fin en sí misma, no en vehículo para comunicar. En visualización, el "pato" es cualquier elemento decorativo que toma protagonismo y desplaza a los datos.

**Ejemplo.** Un gráfico de participación de mercado donde las barras son botellas de cerveza que se "llenan" hasta el nivel del valor. Las botellas tienen etiquetas, tapas y reflejos dibujados. Visualmente atractivo, pero: ¿la participación de la marca A es 23% o 27%? Imposible saberlo con precisión porque el ancho de la botella varía, la curvatura del vidrio distorsiona la altura percibida, y no hay marcas de referencia. El pato ganó. Los datos perdieron.

> **Test del pato:** preguntate "si saco este elemento, ¿el mensaje del gráfico cambia?". Si la respuesta es no, sacalo.

---

## Factor de mentira (*lie factor*)

Tufte definió el *lie factor* como:

> **Lie factor = tamaño del efecto visual / tamaño del efecto real en los datos**

El valor ideal es 1.0: lo que ves es exactamente lo que dicen los números. Si el lie factor es mayor que 1, el gráfico está **exagerando** el efecto. Si es menor que 1, lo está **minimizando**. Tufte considera aceptable un rango entre 0.95 y 1.05; fuera de ahí, hay distorsión significativa.

**Cómo se calcula, paso a paso:**

1. Identificá el **efecto real en los datos**: la diferencia entre dos valores, o el cambio porcentual, o la razón entre ellos.
2. Medí el **efecto visual**: la diferencia de longitud, área o volumen tal como aparece en el gráfico.
3. Dividí: efecto visual / efecto real.

**Ejemplo 1 — Eje Y truncado.** Un gráfico en un informe anual muestra que las ganancias "se dispararon" de $2,000M a $2,100M. El eje Y arranca en $1,900M. En los datos, el cambio real es del 5% ($100M de aumento). Pero en el gráfico, la barra de la derecha mide el doble de alto que la de la izquierda (porque $2,100M − $1,900M = $200M de altura visual vs. $2,000M − $1,900M = $100M de altura visual). El efecto visual es 2×. El efecto real es 1.05×. **Lie factor = 2.0 / 1.05 = 1.90.** El gráfico exagera el crecimiento casi al doble de lo real.

**Ejemplo 2 — Pictograma inflado.** Una infografía compara la cantidad de autos vendidos por dos concesionarias: 400 y 800. En vez de barras, usan dibujitos de autos. Pero el diseñador, para que "se vea bien", hace el auto de la concesionaria B el **doble de alto** que el de la A. Como el auto es una figura bidimensional, su **área** se cuadruplica. El ojo percibe "B vende 4 veces más que A", cuando la diferencia real es solo 2×. **Lie factor ≈ 4.0 / 2.0 = 2.0.** Huff lo llama *the one-dimensional picture*: estás usando un objeto de dos dimensiones para representar un dato de una dimensión.

**Ejemplo 3 — Gráfico honesto.** Mismos datos de autos. Barras horizontales que empiezan en cero. Barra A mide 400 unidades, barra B mide 800 unidades. El efecto visual es exactamente 2.0 (una barra es el doble de larga que la otra). El efecto real es también 2.0 (800/400). **Lie factor = 1.0.** Gráfico impecable.

---

## Los seis principios de integridad gráfica de Tufte

Tufte estableció seis principios que todo gráfico debería respetar. Son el equivalente gráfico del juramento hipocrático: primero, no engañar.

### 1. La representación de los números debe ser proporcional a las cantidades numéricas

Es el principio de tinta proporcional aplicado a todo el gráfico. Si el valor A es el 30% del total, el área que ocupa A en el gráfico debe ser el 30% del área total dedicada a datos.

**Ejemplo.** Un treemap de ventas por categoría de producto. La categoría "Lácteos" representa el 18% de las ventas totales ($3.6M de $20M). El rectángulo de Lácteos debe ocupar exactamente el 18% del área del treemap. Si ocupa el 12% o el 25%, el gráfico miente.

### 2. Usá etiquetas claras, detalladas y exhaustivas

No hagas que el lector adivine qué significa cada elemento. Las etiquetas deben describir qué se midió, cuándo, dónde y con qué unidades. Escribí las etiquetas horizontalmente (nunca rotadas si podés evitarlo).

**Ejemplo.** En vez de etiquetar el eje Y como "Ventas", etiquetalo como "Ventas netas (millones de USD), Q1 2026". En vez de "País" en el eje X, usá los nombres completos ("Argentina", no "ARG").

### 3. Mostrá la variación en los datos, no en el diseño

Si tus datos varían un 5%, el gráfico debe mostrar una variación visual del 5%. Si el diseño (colores, grosores, formas) varía más que los datos, estás contando la historia del diseño, no la de los números.

**Ejemplo.** Un gráfico de línea con cinco productos cuyas ventas varían entre $10M y $12M (diferencia máxima: 20%). Pero el diseñador usa una línea verde gruesa punteada, una roja fina sólida, una azul con marcadores triangulares... la variación visual entre líneas es enorme mientras que los datos casi no varían. Un lector va a ver "estos productos son muy distintos", cuando en realidad son casi idénticos.

### 4. Usá unidades monetarias deflactadas

Comparar dólares de 1990 con dólares de 2026 sin ajustar por inflación es engañoso. Siempre que compares valores monetarios a lo largo del tiempo, usá moneda constante (por ejemplo, "dólares de 2026").

**Ejemplo.** Un gráfico muestra que el gasto en publicidad pasó de $500K en 2010 a $620K en 2026. Parece un aumento del 24%. Pero si ajustamos por inflación, los $500K de 2010 equivalen a $680K de 2026. El gasto real en publicidad **bajó** un 9% en términos reales, aunque los números nominales subieron. Si no deflactás, estás contando la historia al revés.

### 5. El número de dimensiones informativas no debe exceder el número de dimensiones en los datos

Si tenés datos unidimensionales (ventas por mes), no uses un gráfico de dos dimensiones (área) ni mucho menos de tres (volumen). Una barra fina o un punto bastan.

**Ejemplo.** Ventas mensuales de una tienda (12 números). Un gráfico de barras 3D con efecto de profundidad usa tres dimensiones visuales para representar datos de una sola dimensión. La barra de diciembre está más "cerca" en la perspectiva 3D que la de enero, y se ve más grande por eso. El gráfico agrega información falsa (profundidad) que los datos no contienen.

### 6. No cités datos fuera de contexto

Mostrar un número sin su contexto es una de las formas más comunes de manipulación estadística (Huff lo trata extensamente en los capítulos 3 y 4). Todo dato debe venir acompañado de: el período de tiempo, la base de comparación, la fuente, y el margen de error si lo hay.

**Ejemplo.** Un titular dice "Las ventas crecieron 15%". ¿Respecto a qué? ¿El mes pasado, el mismo mes del año pasado, el trimestre anterior? ¿En términos nominales o reales? ¿Con qué margen de error? Un gráfico responsable incluye: "Ventas Q1 2026 vs. Q1 2025: +15% (nominal, datos preliminares sujetos a ajuste, fuente: sistema ERP interno)".

---

## Gráficos engañosos: el manual de Huff

Darrell Huff dedicó los capítulos 5 y 6 de *How to Lie with Statistics* a los gráficos como herramienta de manipulación. Las técnicas que denuncia siguen vigentes —y se usan más que nunca en dashboards automáticos, presentaciones ejecutivas y redes sociales.

### El eje Y truncado (*gee-whiz graph*)

Huff lo bautizó así porque el gráfico te hace decir "gee whiz!" (¡guau!) ante un cambio que en realidad es modesto. La técnica: cortar la parte inferior del eje Y para que las diferencias se magnifiquen.

**Ejemplo.** Un reporte trimestral muestra el NPS (Net Promoter Score) de un producto SaaS. Pasó de 42 a 46 en seis meses. Si el eje Y va de 0 a 50, las barras son casi idénticas. Si el eje Y va de 40 a 46, las barras muestran un "salto espectacular". El gráfico correcto usa 0 como base y, si querés destacar el cambio, agregás una anotación: "+4 puntos en 6 meses".

| Técnica | Qué hace | Cómo detectarla |
|---|---|---|
| Eje Y truncado | Corta el eje para exagerar diferencias | Preguntar: ¿el eje empieza en cero? |
| Escala no lineal mal etiquetada | Usa escala logarítmica sin avisar | Verificar distancias entre marcas del eje |
| Gráfico 3D gratuito | Agrega profundidad que distorsiona proporciones | Si los datos son 1D o 2D, nunca 3D |
| Pictogramas no proporcionales | Íconos cuyo área/volumen no escala con el dato | Comparar altura vs. área vs. valor reportado |
| Cambio de escala entre gráficos | Dos gráficos lado a lado con ejes distintos | Siempre verificar que los ejes coincidan |

### Gráficos 3D: casi nunca

Tanto Tufte como Wilke y Knaflic coinciden: los gráficos 3D son chartjunk. La tercera dimensión no aporta información (porque los datos no la tienen) y **distorsiona activamente** la percepción.

**Ejemplo.** Un gráfico de torta 3D de la composición de gastos operativos de una empresa. La porción de "Salarios" (40%) está en el frente y abajo. La porción de "Alquiler" (15%) está atrás y arriba. Por la perspectiva, "Alquiler" se ve casi tan grande como "Salarios", cuando en realidad es menos de la mitad. La porción de "IT" (10%) está en el borde lateral y casi desaparece.

**La única excepción legítima:** datos que genuinamente tienen tres dimensiones (coordenadas espaciales x, y, z) —por ejemplo, una superficie topográfica o un modelo molecular. Pero incluso ahí, un gráfico 2D con curvas de nivel suele ser más preciso.

### Áreas no proporcionales

Cuando usás íconos, pictogramas o cualquier elemento con área para representar datos unidimensionales, la distorsión es inevitable: un valor 3× mayor se convierte en un área 9× mayor (crece con el cuadrado).

**Ejemplo.** Una campaña de marketing interno muestra la cantidad de tickets resueltos por dos equipos: Equipo Alfa (150 tickets) y Equipo Beta (300 tickets). El gráfico usa siluetas de personas. La silueta de Beta tiene el doble de alto que la de Alfa. Pero el ojo percibe el área, que es 4× mayor (2² = 4). El mensaje visual: "Beta rinde 4 veces más que Alfa". La realidad: Beta rinde el doble. Si vas a usar pictogramas, que todos los íconos sean del **mismo tamaño** y uses **cantidad** de íconos, no tamaño: 3 íconos para Alfa, 6 para Beta.

---

## Small multiples: repetir para comparar

Tufte popularizó los **small multiples**: una serie de gráficos idénticos en diseño y escala, uno por cada categoría, dispuestos en una cuadrícula. La idea es brillante en su simplicidad: el lector aprende a leer el gráfico **una sola vez**. Después, su atención se concentra exclusivamente en las diferencias entre paneles.

**Ejemplo.** Tasa de desempleo mensual en cinco países latinoamericanos (2020-2025). En vez de cinco líneas de colores enredadas en un solo gráfico, five paneles idénticos, uno por país. Mismo eje X (meses), mismo eje Y (0% a 25%), mismo diseño de línea. El ojo recorre la cuadrícula y detecta de inmediato:
- Chile: pico en 2021 (~13%), recuperación rápida.
- Argentina: pico en 2022 (~11%), recuperación lenta y errática.
- Perú: pico en 2020 (~16%), recuperación más gradual.
- Colombia: perfil más estable, entre 10% y 15%.
- Brasil: oscilación amplia, con dos picos separados.

Si hubiéramos puesto todo en un solo gráfico, sería una maraña ilegible. Los small multiples convierten cinco curvas superpuestas en cinco historias claras.

**Reglas para small multiples:**
1. Todos los paneles deben usar exactamente el **mismo rango de ejes**.
2. Todos los paneles deben usar el **mismo diseño visual** (colores, formas, escalas).
3. Ordená los paneles según un **criterio lógico**: alfabético, de mayor a menor, geográfico, cronológico.
4. Dejá los nombres de los países **dentro** de cada panel, no en una leyenda externa.

---

## Densidad de datos (*data density*)

Tufte define la densidad de datos como:

> **Data density = número de entradas en la matriz de datos / área del gráfico**

La idea: maximizar la cantidad de información por centímetro cuadrado, dentro de lo razonable. Un gráfico con 12 números en una página entera tiene bajísima densidad. Un sparkline de 200 puntos en 2 cm tiene altísima densidad.

**Ejemplo.** Un reporte de ventas diarias de una cadena de 50 tiendas durante un año. Eso son 50 × 365 = 18,250 datos. Imprimirlos en 10 páginas de tablas tiene densidad baja. Un heatmap de 50 filas × 365 columnas en una sola página condensa los 18,250 datos en un rectángulo de 15 × 20 cm: densidad = 18,250 / 300 cm² ≈ 61 datos/cm². Altísima. Y más informativo.

**Límites de la densidad.** Una tabla de números con 100 datos/cm² es ilegible. Una visualización con el mismo número de datos puede ser perfectamente clara. El arte está en elegir la forma gráfica que maximiza densidad **sin sacrificar legibilidad**. Tufte menciona que un gráfico bien diseñado puede manejar densidades de 10 a 50 datos/cm² cómodamente.

---

## Multifuncionalidad gráfica

Un principio menos conocido pero igual de potente: **un mismo elemento gráfico debe servir múltiples funciones**. No agregues un elemento para cada propósito; hacé que cada trazo, etiqueta o marca cumpla más de un rol.

**Ejemplo.** Un gráfico de barras de gasto en I+D por división de la empresa. En vez de poner las barras + etiquetas de valor + etiquetas de categoría separadas, integrá el valor **dentro** de cada barra (texto blanco sobre barra oscura). La barra codifica magnitud **y** sirve de fondo para la etiqueta. Dos funciones, un solo elemento.

**Ejemplo avanzado.** Un diagrama de dispersión de clientes (eje X: frecuencia de compra, eje Y: ticket promedio). Los puntos están coloreados por segmento (rojo = premium, azul = estándar) **y** su tamaño codifica el valor total gastado (LTV). Color, posición y tamaño —tres variables en dos dimensiones, sin agregar elementos extra. Cada punto cumple tres funciones simultáneamente.

---

## Aplicación integrada: antes y después

Veamos cómo todos estos principios transforman un gráfico real de negocio.

**Situación.** El director de marketing quiere mostrar que la inversión en campañas digitales está dando resultados. Presenta este gráfico:

- Gráfico de barras 3D con efecto metálico.
- Eje Y truncado: arranca en $800K para que las barras "se vean diferentes".
- Gridlines gruesas negras.
- Leyenda en un recuadro con borde y sombra.
- Cinco barras: una por trimestre, desde Q1 2025 ($1.05M) hasta Q1 2026 ($1.22M).
- Título: "Ventas por trimestre".

**Problemas detectados:**
1. Barras 3D: chartjunk, distorsión visual (lie factor > 1).
2. Eje Y truncado: la diferencia real es de $1.05M a $1.22M (crecimiento del 16%). Con el eje empezando en $800K, la barra de Q1 2026 mide el doble que la de Q1 2025.
3. Gridlines negras: compiten con las barras.
4. Leyenda separada e innecesaria (hay una sola serie de datos).
5. Título descriptivo, no declarativo ("Ventas por trimestre" no dice nada sobre qué pasó).

**Rediseño aplicando Tufte + Wilke:**

- Gráfico de línea simple (no barras, porque el tiempo es continuo).
- Eje Y desde $0.9M hasta $1.3M, con etiquetas claras cada $100K. El origen no es 0, pero es un gráfico de **línea**, no de barras: las líneas codifican posición, no longitud, así que es legítimo.
- Fondo blanco, sin gridlines.
- Etiquetas de valor sobre cada punto de datos.
- Una única anotación en gris claro: "Inversión en campañas digitales iniciada en Q2 2025".
- Título: **"Las ventas crecen 16% tras el lanzamiento de campañas digitales en Q2 2025"**.
- Subtítulo: "Ventas netas trimestrales (millones de USD), precios constantes de 2026. Fuente: ERP interno."

El resultado ocupa el mismo espacio pero comunica con honestidad y claridad. Data-ink ratio: ~0.8. Lie factor: ~1.0. Sin patos.

---

## Puntos clave de esta sección

- **Tinta proporcional (Wilke):** en gráficos de barras lineales, el eje Y **siempre empieza en cero**. Si los datos están lejos de cero, usá dot plots, no barras.
- **Data-ink ratio (Tufte):** maximizá la tinta que representa datos. Eliminá bordes, fondos, gridlines pesadas, efectos 3D y cualquier decoración que no cumpla función comunicativa.
- **Chartjunk:** decoración que no cuenta historia sobre los datos. Tres tipos: patrones de vibración, gridlines pesadas, y el "pato" (decoración que se vuelve fin en sí misma).
- **Lie factor (Tufte):** efecto visual / efecto real. Debe valer 1.0. Si es > 1.05, el gráfico exagera; si es < 0.95, minimiza.
- **Seis principios de integridad gráfica:** proporcionalidad, etiquetas claras, mostrar variación en datos no en diseño, deflactar moneda, no exceder dimensiones de los datos, no citar fuera de contexto.
- **Gráficos engañosos (Huff):** eje Y truncado (gee-whiz graph), 3D gratuito, áreas no proporcionales en pictogramas. El 3D distorsiona y casi nunca se justifica.
- **Small multiples (Tufte):** repetir el mismo diseño para distintas categorías. Misma escala en todos los paneles. El ojo aprende una vez y compara diferencias.
- **Data density:** maximizar entradas de datos por cm² sin sacrificar legibilidad.
- **Multifuncionalidad:** cada elemento gráfico debe cumplir más de una función comunicativa.

---

⬅ [Anterior: 12.3 Dirigir la atención con atributos preatentivos](03-dirigir-la-atencion-con-atributos-preatentivos.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.5 Color](05-color.md)

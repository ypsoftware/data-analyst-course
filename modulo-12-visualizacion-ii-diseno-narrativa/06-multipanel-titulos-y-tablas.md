# 12.6: Multipanel, títulos y tablas

Un gráfico individual cuenta una historia. Pero muchos problemas de negocio no caben en un solo gráfico: necesitamos comparar la misma métrica en varias regiones, desglosar un indicador por segmento y por mes, o mostrar una tabla con los números exactos que respaldan la decisión. En esta sección cubrimos cómo combinar múltiples visualizaciones, cómo titularlas para que comuniquen —no solo describan—, y cuándo una tabla bien formateada supera a cualquier gráfico.

> ⬅ [Anterior: 12.5 Color](05-color.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.7 Narrativa y storytelling](07-narrativa-y-storytelling.md)

---

## Small multiples: el poder de la repetición

Los **small multiples** —término acuñado por Tufte y desarrollado extensamente por Wilke en el capítulo 21— son una serie de gráficos pequeños, idénticos en diseño y escala, que muestran la misma variable para distintas categorías. El cerebro humano es extraordinario para detectar diferencias una vez que entendió el patrón. Los small multiples explotan exactamente esa habilidad.

### Por qué funcionan

Cuando ponemos cinco líneas de distintos colores en un mismo gráfico, el lector tiene que:
1. Aprender qué significa cada color.
2. Ir y venir entre las líneas y la leyenda.
3. Intentar seguir mentalmente una línea a través de las intersecciones con las otras.

Con small multiples, el lector:
1. Aprende a leer **un solo diseño gráfico** (una vez).
2. Recorre los paneles comparando diferencias —sin leyenda, sin colores, sin intersecciones que descifrar.

**Ejemplo.** Tasa de cancelación de suscripciones (churn rate) mensual para cinco segmentos de clientes de una empresa SaaS durante 2024. Cinco paneles idénticos, uno por segmento. Cada panel es un gráfico de línea simple: eje X = meses (Ene a Dic), eje Y = churn rate (0% a 12%). El segmento "Enterprise" tiene un panel con una línea casi plana en 2-3%. "Pymes" muestra un pico en marzo (renovación anual) y bajada gradual. "Startups" es una montaña rusa entre 5% y 11%. El patrón de cada segmento es inmediatamente visible y comparable con los demás —porque todos comparten exactamente la misma escala.

### Reglas para small multiples

Wilke establece condiciones estrictas. Si no las cumplís, los paneles no son small multiples: son gráficos separados que el lector tiene que reaprender cada vez.

**1. Mismo rango de ejes en todos los paneles.** Si el eje Y del panel de Enterprise va de 0% a 10% y el de Startups va de 0% a 30%, las líneas no son comparables. La pendiente visual de una línea en un panel chico es distinta de la misma pendiente en un panel grande. Todos los paneles deben compartir exactamente los mismos límites de X e Y.

**2. Mismo diseño visual.** Colores, formas, grosores de línea, tamaños de fuente: idénticos en todos los paneles. La única variable que cambia de panel a panel es el **subconjunto de datos**, no el diseño.

**3. Orden lógico de los paneles.** No los dispongas al azar. Ordenalos por:
- **Magnitud** (de mayor a menor churn rate promedio).
- **Cronología** (de enero a diciembre, si cada panel es un año distinto).
- **Geografía** (norte a sur, este a oeste).
- **Jerarquía** (segmento más importante primero, o de mayor a menor ingreso).

**Ejemplo.** Los cinco segmentos del ejemplo anterior se ordenan por churn rate **promedio anual**, de menor a mayor: Enterprise (2.4%) → Mid-market (4.7%) → Freelancers (6.1%) → Pymes (7.3%) → Startups (8.9%). El ojo recorre de arriba a abajo y ve una historia clarísima: "a menor tamaño de cliente, mayor y más errático el churn".

**4. Etiquetas dentro de cada panel.** El nombre del segmento va **dentro** del área del gráfico, típicamente en una esquina superior. No uses una leyenda externa ni un título general que obligue a mapear nombres a posiciones. Cada panel debe ser autosuficiente.

### Cuándo usar small multiples vs. un solo gráfico

| Situación | Small multiples | Gráfico único |
|---|---|---|
| 2-3 categorías | Opcional (gráfico único con etiquetas directas también funciona) | Funciona bien con colores distintos |
| 4-8 categorías | Ideal | Las líneas empiezan a enredarse; la leyenda se vuelve necesaria y molesta |
| 9+ categorías | Única opción viable | Ilegible, incluso con etiquetas directas |
| Las categorías tienen escalas muy distintas | No usar; o usar con escalas libres pero **advertirlo claramente** | No aplica |
| Querés comparar la forma/tendencia, no la magnitud | Small multiples con escalas libres (cada panel puede tener su propio rango Y) si el foco es la forma | Gráfico único con normalización (cada serie ajustada a 100 al inicio) |

---

## Figuras compuestas: múltiples visualizaciones, una historia

A diferencia de los small multiples —donde todos los paneles muestran lo mismo para distintas categorías—, una **figura compuesta** combina visualizaciones **independientes** unidas por un punto en común. Puede ser la misma entidad vista desde ángulos distintos, o distintas variables que juntas explican un fenómeno.

**Ejemplo.** Análisis de la rotación de personal en una cadena minorista durante 2025. Una figura compuesta de tres paneles:

- **Panel (a):** gráfico de barras — rotación mensual (%). Muestra que la rotación tiene un pico en marzo y otro en noviembre.
- **Panel (b):** boxplot — salario por hora de los empleados que se fueron vs. los que se quedaron. Los que se fueron ganaban sistemáticamente menos.
- **Panel (c):** scatterplot — rotación por tienda vs. distancia promedio al trabajo de sus empleados. Tiendas con empleados que viven más lejos tienen mayor rotación.

Cada panel responde una pregunta distinta, y juntos construyen un argumento: "la rotación tiene picos estacionales, está asociada a salarios bajos, y afecta más a tiendas cuyo personal viaja lejos".

### Reglas para figuras compuestas

**1. Etiquetá cada panel con letras (a, b, c).** Es una convención universal en publicaciones científicas y técnicas. Las letras van en negrita, en una esquina del panel (típicamente arriba a la izquierda). En el texto del reporte o en la presentación, podés referirte a "la Figura 2(c)" sin ambigüedad.

**2. Lenguaje visual consistente entre paneles.** Si el panel (a) usa azul para "empleados que se fueron" y gris para "empleados que se quedaron", el panel (b) debe usar exactamente los mismos colores para las mismas categorías. Si el panel (a) ordena las barras de enero a diciembre, el panel (c) no debería usar un orden distinto para los meses sin una buena razón.

**3. Alineación perfecta.** Los paneles deben estar alineados entre sí: mismos márgenes, mismas alturas si están en fila, mismos anchos si están en columna. La alineación imperfecta distrae y da sensación de descuido.

**Ejemplo.** Una figura de 2×2 paneles. Los cuatro comparten el mismo ancho y alto. Los ejes Y de los paneles de la izquierda están alineados verticalmente. Los ejes X de los paneles de abajo están alineados horizontalmente. El resultado es una cuadrícula limpia donde la atención va a los datos, no a la disposición.

**4. Un solo título y caption para toda la figura.** El título de la figura compuesta describe la idea unificadora. Luego, cada panel puede tener un subtítulo breve que describa su contenido específico. Ejemplo: **"Figura 3: La rotación de personal está asociada a salarios bajos y distancia al trabajo."** Y dentro de cada panel: "(a) Rotación mensual, 2025", "(b) Salario por hora según estado laboral", "(c) Rotación por tienda vs. distancia promedio al trabajo".

---

## Alineación: el detalle invisible que el ojo sí ve

La alineación es uno de esos principios que nadie nota cuando está bien hecha, pero todos notan cuando falla. En visualización, **alineación** significa que elementos que están juntos comparten bordes, centros o líneas de referencia.

**Ejemplo.** Un dashboard con tres gráficos en fila. Los tres tienen distinto ancho. El primero mide 8 cm, el segundo 9.2 cm, el tercero 7.8 cm. Los títulos de cada gráfico están a alturas ligeramente distintas. Los ejes Y no coinciden en posición horizontal. El resultado no es un dashboard: es un collage. El ojo detecta cada desalineación como una irregularidad, y eso genera una incomodidad sutil pero constante.

**Versión corregida:** los tres gráficos tienen exactamente el mismo ancho. Los títulos están a la misma altura (alineados por la línea de base del texto). Los ejes Y de los tres paneles comparten la misma coordenada X. Los ejes X comparten la misma coordenada Y. Todo encaja en una cuadrícula invisible. El dashboard se siente profesional y es más fácil de leer.

### Checklist de alineación

- ¿Todos los gráficos en una misma fila tienen idéntica altura?
- ¿Todos los gráficos en una misma columna tienen idéntico ancho?
- ¿Los títulos, subtítulos y notas al pie están alineados entre paneles?
- ¿Los ejes Y de gráficos adyacentes están en la misma posición vertical?
- ¿Las etiquetas de los ejes tienen el mismo tamaño de fuente y orientación en todos los paneles?

---

## Títulos de figuras: declarativos, no descriptivos

Wilke dedica el capítulo 22 a un principio que transforma la comunicación visual: **el título de un gráfico debe ser una declaración, no una descripción.**

Un título descriptivo dice **qué** hay en el gráfico. Un título declarativo dice **qué significa** lo que hay en el gráfico.

| Título descriptivo (no uses) | Título declarativo (usá) |
|---|---|
| Ventas por trimestre | Las ventas caen 12% en Q3 por la disrupción de la cadena de suministro |
| Satisfacción del cliente por segmento | Los clientes Premium duplican la satisfacción del segmento Estándar |
| Rotación de personal 2025 | La rotación cae a su mínimo histórico en Q4 tras el nuevo plan de beneficios |
| Uso de la app por edad | Usuarios de 18-25 concentran el 60% del tiempo en la app |
| Margen bruto por línea de producto | Línea Gourmet: único segmento con margen creciente por tercer año consecutivo |

**Por qué funciona el título declarativo:**

1. **Le ahorra trabajo al lector.** El lector no tiene que interpretar el gráfico para extraer la conclusión. El título ya se la da. Después mira el gráfico para ver la evidencia.
2. **Fuerza al analista a tener una opinión.** Si no podés escribir un título declarativo, probablemente no terminaste de entender qué dicen los datos. Es un test de claridad mental.
3. **Sobrevive al contexto.** Si alguien ve solo el gráfico sin leer el resto del reporte, el título declarativo le da el mensaje completo. Un título descriptivo no le dice nada.

> **Regla:** si tu título es "X vs. Y" o "Z por categoría", reescribilo.

### El caption como extensión del título

En publicaciones y reportes formales, el título declarativo suele ir como **primera frase del caption** (la leyenda debajo de la figura). El resto del caption agrega detalles metodológicos: fuente de los datos, período, definiciones, notas sobre valores atípicos.

**Ejemplo:**

> **Figura 4: Las suscripciones canceladas se concentran en los primeros 90 días, con un segundo pico en el mes 12 por renovación anual.** Churn rate mensual por cohorte de suscripción, 2024-2025. Cohorte definida como clientes que iniciaron suscripción en el mismo mes. Fuente: base de datos de suscriptores (ERP interno). Se excluyen cuentas de prueba gratuita.

---

## Etiquetas de ejes: grandes, legibles, con unidades

Las etiquetas de ejes son la interfaz entre el lector y los datos. Si son chicas, ambiguas o ausentes, el gráfico pierde todo significado.

**Reglas:**

1. **Tamaño de fuente suficiente.** En una presentación proyectada, el texto de los ejes debe ser legible desde el fondo de la sala. En un reporte impreso, no menos de 8 pt (ideal 10 pt). Si tenés que entrecerrar los ojos, la fuente es muy chica.

2. **Incluí siempre las unidades.** "Ventas" no alcanza. "Ventas netas (millones de USD)" sí. "Temperatura" no. "Temperatura media (°C)" sí. "Churn" no. "Churn rate mensual (%)" sí.

3. **Orientación horizontal siempre que sea posible.** Las etiquetas rotadas 45° o 90° son difíciles de leer. Si los nombres de categoría son largos, usá un gráfico de barras horizontales (donde las etiquetas van naturalmente horizontales).

4. **Se pueden omitir cuando son autoexplicativas.** Si cada barra tiene su valor numérico pegado, el eje Y es redundante y podés eliminarlo. Si el gráfico muestra meses y el título ya dice "Enero-Diciembre 2025", el eje X puede llevar solo "J", "F", "M" abreviados o incluso omitirse si las etiquetas de datos son suficientes.

5. **Nunca hagas que el lector adivine.** Si un eje no tiene etiquetas ni unidades, el gráfico es inútil. Mejor poner información de más que de menos.

**Ejemplo.** Un gráfico de barras de ingresos trimestrales. Eje Y: "Ingresos netos (miles de USD)". Eje X: "Q1 2025", "Q2 2025", "Q3 2025", "Q4 2025". El lector sabe exactamente qué significan los números, en qué moneda, en qué escala y en qué período. Cero ambigüedad.

---

## Tablas: cuándo y cómo una tabla supera a un gráfico

Wilke dedica parte del capítulo 22 a defender algo que muchos analistas olvidan: **a veces, una tabla comunica mejor que cualquier gráfico.** La tabla no es el enemigo de la visualización; es su complemento.

### Cuándo usar una tabla en vez de un gráfico

**1. Cuando tenés pocos números (≤20).** Una tabla con 5 filas y 3 columnas se lee en segundos. Un gráfico de esos mismos 15 números requiere que el lector estime valores desde barras o puntos. Si la precisión importa, la tabla gana.

**Ejemplo.** Las tasas de interés de cinco préstamos ofrecidos por un banco, con tres columnas: TNA, CFTEA y costo mensual para un préstamo de $100,000. Con 15 números, una tabla permite comparar exactamente la diferencia entre el Préstamo A (CFTEA 48.3%) y el Préstamo B (CFTEA 52.7%). Un gráfico de barras solo mostraría que B es "un poco más alto", sin la precisión que el cliente necesita para decidir.

**2. Cuando la comparación es entre números de magnitudes muy distintas.** Si una fila vale 1,500 y otra 0.03, un gráfico va a aplastar el valor chico hasta hacerlo invisible o va a distorsionar la escala. Una tabla muestra ambos números con igual claridad.

**3. Cuando cada fila tiene múltiples atributos que el lector necesita comparar.** Una tabla permite escanear horizontalmente (¿cuál es la sucursal con mayor margen **y** menor rotación?) de una manera que los gráficos no facilitan.

### Las reglas de formato de una tabla profesional

Wilke propone un conjunto de reglas que transforman una tabla genérica de Excel en una tabla profesional:

**1. Nada de líneas verticales.** Las líneas verticales entre columnas son chartjunk tabular: agregan ruido visual y no ayudan al ojo a seguir una fila (porque el ojo lee horizontalmente, no verticalmente). Si creés que necesitás separar columnas, usá espacio en blanco: un margen generoso entre columnas es más efectivo y más limpio.

**2. Nada de líneas horizontales entre filas de datos.** La única línea horizontal que necesitás es la que separa el encabezado de los datos. Las líneas entre filas de datos interrumpen el flujo de lectura. Si necesitás ayuda visual para seguir una fila a lo largo de muchas columnas, usá **sombreado alternado sutil** (ver siguiente punto).

**3. Texto alineado a la izquierda.** Los nombres de sucursales, productos, países y cualquier campo de texto van alineados a la izquierda. Es lo natural para la lectura en español.

**4. Números alineados a la derecha, mismo número de decimales.** La alineación a la derecha permite comparar magnitudes de un vistazo (los dígitos de las unidades, decenas y centenas quedan alineados verticalmente). Todos los números de una misma columna deben tener **exactamente la misma cantidad de decimales** (dos decimales para montos en dólares, uno para porcentajes, cero para conteos).

**5. Columnas de un solo carácter, centradas.** Si una columna contiene solo íconos (✓, ✗) o indicadores de un carácter (S/N, A/B/C), centrá el contenido. Es la excepción a la regla de alineación.

**6. Encabezados alineados con los datos.** Si los datos de una columna van alineados a la derecha, el encabezado de esa columna también va a la derecha. Si los datos van a la izquierda, el encabezado también. La alineación consistente entre encabezado y datos crea una línea visual continua.

**7. Sombreado alternado (si es necesario) en vez de líneas.** Si la tabla es ancha (más de 5 columnas) y el ojo necesita ayuda para no saltar de fila, usá un sombreado de fondo **muy sutil** en filas alternas. Por ejemplo: filas impares en blanco (#FFFFFF), filas pares en gris casi blanco (#F5F5F5). La diferencia debe ser apenas perceptible —no un contraste fuerte que distraiga.

| Regla | Ejemplo correcto | Ejemplo incorrecto |
|---|---|---|
| Sin líneas verticales | Columnas separadas por espacio | Columnas separadas por `│` |
| Sin líneas entre datos | Solo línea bajo encabezado | Cada fila tiene borde inferior |
| Texto a la izquierda | `Buenos Aires     ` | `     Buenos Aires` |
| Números a la derecha | `    1,250.50` | `1,250.50     ` |
| Misma cantidad de decimales | `3.14` y `2.10` | `3.14` y `2.1` |
| Encabezado alineado con datos | Encabezado numérico alineado a la derecha | Encabezado centrado con datos a la derecha |

### Ejemplo completo: antes y después

**Tabla inicial (lo que Excel genera por defecto):**

| Sucursal | Ventas | Margen % |
|---|---|---|
| Palermo | $1,250,000 | 22.1 |
| Recoleta | $980,500 | 18 |
| Belgrano | $1,540,200 | 25.43 |
| Caballito | $720,000 | 15.7 |

Problemas: líneas verticales y horizontales, números con decimales inconsistentes (22.1, 18, 25.43, 15.7), encabezados centrados y datos sin alinear, unidades solo en encabezados.

**Tabla corregida:**

```
Sucursal        Ventas netas (miles ARS)    Margen operativo (%)
─────────────────────────────────────────────────────────────────
Palermo                       1,250.00                   22.1
Recoleta                        980.50                   18.0
Belgrano                      1,540.20                   25.4
Caballito                       720.00                   15.7
─────────────────────────────────────────────────────────────────
Nota: Datos correspondientes a Q1 2026. Valores netos de IVA.
```

Cambios aplicados:
- Eliminadas todas las líneas verticales.
- Solo una línea horizontal: la que separa encabezado de datos (y una línea de cierre al final, opcional).
- Nombres de sucursal: alineados a la izquierda.
- Ventas: alineadas a la derecha, exactamente dos decimales, separador de miles.
- Margen: alineado a la derecha, un decimal consistente.
- Encabezados: "Sucursal" alineado a la izquierda, los numéricos alineados a la derecha (igual que sus datos).
- Unidades explicitadas en los encabezados (miles ARS, %).
- Una nota al pie con fuente y período.

---

## La leyenda de la tabla va ARRIBA

Una convención que mucha gente aplica mal: en las **figuras** (gráficos), el caption o leyenda va **debajo**. En las **tablas**, el título o leyenda va **arriba**. La razón es simple: las tablas se leen de arriba hacia abajo; el lector necesita saber qué está viendo **antes** de empezar a leer los datos.

**Ejemplo.** Una tabla de desempeño financiero.

*Correcto:* Arriba de la tabla, en negrita: **"Tabla 2: Ingresos, costos y margen operativo por línea de negocio, Q1 2026."** Debajo, la tabla con los datos.

*Incorrecto:* La tabla flotando sin título, y abajo una nota que dice "Tabla 2: Ingresos..." El lector ya leyó toda la tabla sin saber qué era.

**Para figuras (gráficos), la leyenda va abajo.** La tradición en publicaciones técnicas es: Figura X: [título declarativo]. Debajo del área del gráfico. La mirada recorre el gráfico y al bajar encuentra la interpretación.

---

## Aplicación integrada: de los datos crudos a la comunicación

Veamos cómo se integran todos estos principios en un entregable realista para un director de operaciones.

**Contexto:** Una cadena de 20 locales de comida rápida quiere entender la relación entre satisfacción del cliente, velocidad de servicio y ventas. Tenemos datos mensuales de cada local durante 2025 (240 filas, 20 locales × 12 meses).

**Paso 1 — Decidir qué va en gráficos y qué en tabla.**

- Las **ventas totales por local** (20 números): too many para tabla, pero excelente para un gráfico de barras horizontales ordenado de mayor a menor.
- El **detalle de los 5 locales con mejor y peor desempeño** en todas las métricas: solo 30 números. Tabla.
- La **evolución temporal** de satisfacción, velocidad y ventas: small multiples.
- La **relación entre velocidad y satisfacción**: scatterplot con etiquetas por local.

**Paso 2 — Small multiples de evolución temporal.**

Tres métricas × 12 meses. Creamos tres filas de small multiples: una fila para cada métrica, con una línea por local. Pero como 20 líneas en un panel son un desastre, en vez de eso creamos **tres paneles de calor** (heatmaps). Cada heatmap muestra meses en columnas, locales en filas, y el color codifica el valor de la métrica. En un solo vistazo, el director ve qué locales mejoraron, cuáles empeoraron y en qué meses hubo quiebres.

Alternativa más simple: un solo heatmap grande de 20 filas × 12 columnas para cada métrica. Tres heatmaps, uno debajo del otro, alineados. Títulos declarativos:
- **(a) La satisfacción mejora en 14 de 20 locales durante 2025.**
- **(b) La velocidad de servicio se deteriora en el segundo semestre.**
- **(c) Las ventas cierran el año por encima de enero en 17 locales.**

**Paso 3 — Tabla de los 5 mejores y 5 peores.**

```
Local              Ventas (M ARS)    Satisfacción (%)    Velocidad (min)    Margen (%)
─────────────────────────────────────────────────────────────────────────────────────
Top 5
Centro                     182.5                 88                    4.2         34.1
Palermo                   167.3                 91                    3.8         31.5
Belgrano                  154.2                 85                    4.5         29.8
Caballito                 148.9                 87                    4.1         33.2
Recoleta                  142.1                 89                    3.9         30.7
...
Bottom 5
Flores                     89.4                 72                    6.8         21.3
Liniers                    82.1                 68                    7.2         18.9
Constitución               78.3                 65                    7.5         19.4
Soldati                    71.6                 61                    8.1         15.2
Nueva Pompeya              65.9                 58                    8.7         14.8
─────────────────────────────────────────────────────────────────────────────────────
Nota: Promedios mensuales de 2025. Velocidad = tiempo promedio desde pedido hasta entrega.
```

Encabezado de tabla: **"Tabla 1: Los cinco locales con mayor y menor desempeño integral, 2025."** Arriba de la tabla. Sin líneas verticales. Solo una línea bajo el encabezado y otra al final. Números alineados a la derecha, texto a la izquierda. Datos separados visualmente con un espacio en blanco entre el Top 5 y el Bottom 5 (sin línea horizontal).

**Paso 4 — Scatterplot final.**

Un scatterplot con los 20 locales: eje X = velocidad de servicio (min), eje Y = satisfacción (%). Cada local es un punto etiquetado. Línea de tendencia en gris. Título: **"Figura 5: Cada minuto adicional de espera reduce la satisfacción en aproximadamente 4 puntos porcentuales."**

---

## Puntos clave de esta sección

- **Small multiples:** mismo gráfico repetido para cada categoría. Misma escala, mismo diseño, orden lógico. El ojo aprende una vez y compara diferencias. Ideal para 4-20 categorías.
- **Figuras compuestas:** paneles con visualizaciones distintas unidas por un tema. Etiquetar con letras (a, b, c). Lenguaje visual consistente entre paneles.
- **Alineación:** márgenes, alturas, anchos y posiciones de ejes deben coincidir entre paneles. El ojo detecta desalineaciones aunque el lector no sepa nombrarlas.
- **Títulos declarativos:** el título debe comunicar el hallazgo, no describir el contenido. "Las ventas caen en Q3" en vez de "Ventas por trimestre". Si no podés escribir un título declarativo, no entendiste los datos.
- **Etiquetas de ejes:** grandes, legibles, siempre con unidades. Horizontales. Se pueden omitir solo si los datos están etiquetados directamente.
- **Tablas:** superan a los gráficos cuando hay pocos números, cuando la precisión es clave, o cuando hay muchas columnas de atributos para comparar.
- **Formato de tablas:** sin líneas verticales, sin líneas horizontales entre filas (solo bajo encabezado), texto a la izquierda, números a la derecha con decimales consistentes, encabezados alineados con sus datos, sombreado alternado sutil si hace falta.
- **Leyenda de tabla va ARRIBA** (porque las tablas se leen de arriba a abajo). La leyenda de figura va ABAJO.

---

⬅ [Anterior: 12.5 Color](05-color.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.7 Narrativa y storytelling](07-narrativa-y-storytelling.md)

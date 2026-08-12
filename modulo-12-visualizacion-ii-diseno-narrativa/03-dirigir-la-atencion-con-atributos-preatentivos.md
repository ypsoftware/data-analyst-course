# 12.3: Dirigir la atención con atributos preatentivos

**Concepto:** el cerebro humano procesa ciertos atributos visuales — color, tamaño, posición, orientación — antes de que la atención consciente entre en juego. El diseño estratégico de estos atributos permite guiar la mirada de la audiencia sin que esta se dé cuenta.

> ⬅ [Anterior: 12.2 Eliminar el desorden](02-eliminar-el-desorden.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.4 Tinta proporcional y el legado de Tufte](04-tinta-proporcional-y-el-legado-de-tufte.md)

---

## El experimento de los nueves

Knaflic abre el capítulo 4 de *Storytelling with Data* con un ejercicio clásico de la psicología cognitiva. Mirá la siguiente lista de números por un segundo y contá mentalmente cuántos nueves hay:

```
8 3 7 5 2 9 6 1 4 8 3 7 9 2 6
```

Probablemente tardaste un instante en barrer la lista y encontrar los dos nueves. Ahora repetí el ejercicio con esta versión:

```
8 3 7 5 2 **9** 6 1 4 8 3 7 **9** 2 6
```

En esta segunda versión no "buscás" los nueves. Te golpean la vista. El cerebro los procesa antes de que decidas conscientemente prestarles atención. Eso es un atributo preatentivo en acción: la negrita (un atributo de intensidad) hace que los nueves resalten automáticamente, sin esfuerzo.

Este fenómeno no es una curiosidad de laboratorio. Es el principio más poderoso del diseño visual aplicado a datos. Te permite decidir qué ve primero tu audiencia, qué ve segundo, y qué ignora por completo.

---

## Memoria icónica y los 4 chunks

Para entender por qué los atributos preatentivos funcionan, hay que conocer dos límites del hardware humano.

**Memoria icónica.** Es un almacén visual de altísima capacidad pero duración ultrabreve — menos de un cuarto de segundo. Es lo que ocurre cuando cerrás los ojos después de haber visto una escena compleja: por una fracción de segundo, la escena persiste como imagen. Durante ese brevísimo lapso, el cerebro ya segmentó la imagen en regiones, detectó bordes, identificó diferencias de color brusco y agrupó elementos similares. Todo esto antes de la atención consciente.

Los atributos preatentivos son exactamente las propiedades que la memoria icónica procesa. Cuando usás color, tamaño o posición estratégicamente, le estás hablando a un sistema que ya está funcionando antes de que la audiencia decida "voy a mirar este gráfico".

**Memoria de corto plazo (working memory).** La información que sí llega a la atención consciente pasa a la memoria de corto plazo. Pero acá viene la mala noticia: la memoria de corto plazo puede manejar aproximadamente 4 *chunks* de información visual simultánea. Un *chunk* es una unidad de información con significado — puede ser un número, una barra en un gráfico, un color asociado a una categoría.

Esto significa que un gráfico con 10 colores distintos que requieren una leyenda viola el límite de 4 chunks desde el primer segundo. La audiencia no puede mantener 10 asociaciones color-categoría en la memoria de trabajo. Va a mirar la leyenda, volver al gráfico, olvidar qué color correspondía a qué, volver a la leyenda, y eventualmente rendirse.

**Implicancia directa para el diseño de gráficos:**

| Si tu gráfico tiene... | La audiencia... |
|---|---|
| 1–4 elementos visuales distintos | Procesa todo simultáneamente sin esfuerzo |
| 5–8 elementos visuales distintos | Puede procesar con algo de ir y venir entre gráfico y leyenda |
| 9+ elementos visuales distintos | No procesa. Mira el gráfico, no entiende, pasa a la siguiente diapositiva |

**Ejemplo.** Un analista de operaciones presenta un gráfico de barras con el tiempo promedio de entrega por ciudad. Hay 22 ciudades. Excel colorea cada barra de un color distinto y la leyenda ocupa un cuarto de la diapositiva. La audiencia ve un arcoíris y desconecta.

La solución: una sola línea horizontal que marca el objetivo de entrega (2 horas) en rojo. Todas las barras en gris, **excepto las tres ciudades que superan las 3 horas**, en naranja. La audiencia ve instantáneamente: "hay tres ciudades con problemas". De las 22, solo tres importan. El resto es contexto, y el gris lo deja claro.

---

## Catálogo de atributos preatentivos

No todos los atributos preatentivos son iguales. Algunos comunican magnitud; otros solo comunican diferencia categórica. Usar el atributo incorrecto para el tipo de dato incorrecto es uno de los errores de diseño visual más comunes y más difíciles de detectar.

Knaflic y Wilke coinciden en la clasificación, aunque Wilke la desarrolla con más profundidad técnica.

### Atributos que codifican cantidad (magnitud)

Estos atributos permiten que el ojo perciba "más" o "menos" sin necesidad de leer números. Una barra más larga es inequívocamente más grande. Un punto más alto en el eje vertical es inequívocamente mayor. Estos son los atributos que deberías usar cuando querés que la audiencia compare magnitudes.

| Atributo | Cómo funciona | Ideal para | Ejemplo |
|---|---|---|---|
| **Posición espacial** (eje común) | El ojo compara posiciones sobre un eje alineado con precisión | La comparación más precisa de todas. Base de gráficos de barras, puntos y líneas. | Dos barras: una llega a 45 en el eje Y, otra a 72. La diferencia es inmediata. |
| **Longitud** (sin eje común) | El ojo compara largos relativos | Barras horizontales, gráficos de rectángulos (waffle charts) | Barra de ventas de sucursal A mide el doble que la de sucursal B. |
| **Tamaño / área** | El ojo compara superficies | Gráficos de burbujas, treemaps | Un círculo de ingresos de $10M es más grande que uno de $3M. Pero el ojo subestima diferencias de área frente a diferencias de longitud. |
| **Intensidad de color** (saturación o brillo en una escala monotónica) | Colores más oscuros o más saturados = valores más altos | Mapas de calor, mapas de coropletas. Solo para escala secuencial, no categórica. | Un mapa de ventas por región: azul oscuro = más ventas, azul claro = menos ventas. |

### Atributos que codifican categoría (diferencia cualitativa)

Estos atributos dicen "esto es distinto de aquello", pero no "esto es más que aquello". Si los usás para comunicar magnitud, la audiencia no va a percibir diferencias cuantitativas — va a ver grupos distintos y nada más.

| Atributo | Cómo funciona | Ideal para | Peligro |
|---|---|---|---|
| **Color / tono** (hue) | El ojo distingue categorías por tono: rojo, azul, verde, naranja | Distinguir 2–5 categorías discretas. "Ventas reales vs. presupuesto", "Producto A vs. Producto B". | No usar para magnitudes. "Más rojo = más crecimiento" no funciona: el rojo no es "más" que el azul, es distinto. |
| **Forma** | Círculo, cuadrado, triángulo, rombo | Scatterplots con 2–4 categorías | Con más de 4 formas, el ojo no distingue. Además, algunas formas son preatentivamente más fuertes (círculo lleno > triángulo vacío). |
| **Orientación** | Líneas con distinta inclinación | Gráficos de pendiente. Línea que sube = mejora, línea que baja = empeora. | Solo funciona con pocos elementos. Con muchas líneas, las orientaciones se confunden. |

**Regla de oro de Knaflic:** no uses color (tono) para representar magnitudes cuantitativas. El ojo no tiene un orden natural para los colores del arcoíris. ¿El verde es "más" que el amarillo? ¿El violeta es "más" que el naranja? No hay respuesta. Para magnitudes, usá posición, longitud o intensidad de un solo color (escala secuencial).

**Ejemplo de mal uso de color para magnitud.** Un analista de marketing crea un gráfico de barras con el ROI de diez campañas. La campaña con mayor ROI la colorea de verde, la de menor ROI de rojo, y las intermedias en amarillo y naranja. ¿Qué comunica esto? ¿Que la campaña verde es "buena" y la roja "mala"? ¿O que hay un orden de magnitud? Si el verde está asociado a "positivo" en el resto del dashboard, la audiencia infiere que la campaña verde es exitosa y la roja fracasó — aunque ambas tengan ROI positivo, solo que una es mayor. El tono de color (green/red) introdujo un juicio de valor donde solo había diferencia de magnitud.

**Ejemplo correcto.** Las diez barras en azul, ordenadas de mayor a menor. Las tres campañas con ROI > 200% tienen la barra en azul oscuro (intensidad); las demás en azul claro. Acá sí hay orden: más oscuro = más ROI. Es una escala secuencial, no categórica.

---

## Estrategia: empujar todo al fondo, destacar solo el 10%

Knaflic describe una estrategia de dos pasos que cambia radicalmente la calidad de cualquier gráfico:

**Paso 1: empujá todo al fondo.** Antes de decidir qué destacar, volvé todo gris. Literalmente todo. Barras, líneas, puntos, etiquetas — todo en un gris medio (Knaflic recomienda tonos alrededor de #8C8C8C o #A6A6A6). Esto crea un lienzo neutro donde nada compite por atención. El gráfico se ve "apagado", y ese es exactamente el objetivo.

**Paso 2: iluminá máximo el 10%.** Ahora decidí: ¿cuál es el elemento que, si la audiencia solo pudiera ver una cosa, debería ver? Ese elemento lo sacás del gris y lo ponés en un color de acento — azul intenso, naranja, o el color de tu marca. Nada más. Un solo punto focal.

Si necesitás un segundo punto focal — por ejemplo, destacar dos períodos, o dos categorías que compiten — usá dos colores de acento, pero asegurate de que sean distinguibles entre sí y del fondo gris. A partir de tres puntos focales, ya no hay foco: todo compite con todo.

**Ejemplo completo.** Volvamos al gráfico de ticket promedio mensual de la sección anterior.

*Versión con estrategia de fondo y foco:*
1. Empujamos al fondo: las 12 barras que representan los meses de 2024 se ponen en gris claro (#B0B0B0). El eje Y, las etiquetas de meses y el título también en gris oscuro, no negro puro, para que no compitan. Las líneas de cuadrícula, si las dejamos, en gris casi blanco.
2. Destacamos el 10%: identificamos que el mensaje central es "el ticket promedio cayó entre abril y agosto". Cuatro barras (33% del gráfico — ya es más que el 10% ideal, pero es una categoría temporal unificada, no cuatro mensajes distintos). Esas cuatro barras las pintamos de naranja suave (#E6842D). Agregamos una anotación al lado de esas barras que dice "−14% vs. enero–marzo".

El resultado: una audiencia que nunca vio este gráfico antes, en menos de un segundo, mira las barras naranjas. Sin leer el título, sin entender el eje, el ojo ya está en el lugar correcto. La atención fue guiada con éxito.

---

## El test "¿A dónde van tus ojos?"

Knaflic propone un test de bajo esfuerzo y altísimo retorno para verificar si tu diseño funciona. Cuando termines un gráfico, hacé lo siguiente:

1. Alejate de la pantalla. Ponete a un metro del monitor o achicá la ventana a un tamaño pequeño.
2. Cerrá los ojos. Contá hasta tres. Abrilos.
3. Preguntate: ¿a dónde fueron mis ojos primero?

Si lo primero que ves es exactamente lo que querés que la audiencia vea primero, el diseño funciona. Si tus ojos fueron a la leyenda, a una barra gris irrelevante, a un borde grueso o a un espacio vacío raro, el diseño falló.

Este test no es subjetivo. El procesamiento preatentivo es automático y consistente entre personas. Si tus ojos van a un lugar, los ojos de tu audiencia — gerentes, directores, clientes — van a ir al mismo lugar. La diferencia es que ellos no van a darse cuenta de que fueron guiados; simplemente van a sentir que "el gráfico se entiende bien".

**Variante del test con otras personas.** Knaflic recomienda mostrarle tu gráfico a un compañero por cinco segundos y después preguntarle: "¿qué viste?". Si te dice "no sé, había muchas barras" o "el título decía algo de ventas", tu gráfico falla. Si te dice "que las ventas cayeron entre abril y agosto", tu gráfico comunica.

**Ejemplo.** Preparás un dashboard con cuatro gráficos. Le pedís a un compañero que lo mire cinco segundos y te diga qué recuerda. Responde: "había un número grande en azul, creo que 24%". Perfecto: el KPI principal — la tasa de conversión, 24%, destacada en azul grande — fue lo único que retuvo. Los gráficos de soporte, todos en gris, cumplieron su función de contexto sin robar protagonismo.

---

## Color con moderación y consistencia

El color es el atributo preatentivo más potente... y por eso mismo el más peligroso. Un toque de color en un gráfico gris es como un grito en una biblioteca. Pero si todo grita, nada se escucha.

Knaflic dedica el capítulo 5 completo al color. Acá resumimos los principios aplicados a la estrategia preatentiva. En la sección 12.5 profundizaremos en paletas, accesibilidad y daltonismo.

### Usá el mismo color para el mismo significado en toda la comunicación

Si tu presentación tiene ocho diapositivas con gráficos, y en todas usaste azul para destacar el dato principal, la audiencia aprende en la diapositiva 2 que "azul = prestá atención acá". Para la diapositiva 5, ya no necesitan procesar el color como información nueva; es una convención establecida que acelera la comprensión.

Si en la diapositiva 6 cambiás el color de acento de azul a verde "porque sí", rompés la convención. La audiencia se pregunta: "¿el verde significa algo distinto del azul? ¿Cambió el tema?". Ruido.

**Ejemplo.** Un reporte trimestral de desempeño tiene gráficos de ventas, costos, satisfacción y rotación de personal. El analista decide usar:
- Azul oscuro (#2C3E50) para datos reales.
- Gris medio (#95A5A6) para datos de períodos anteriores (contexto).
- Naranja (#E67E22) para señalar problemas o alertas.
- Verde (#27AE60) para señalar logros positivos.

En los cuatro gráficos, exactamente el mismo código de color. En el gráfico de ventas, la barra de julio es naranja (alerta: ventas debajo del target). En el gráfico de satisfacción, la barra de julio es verde (logro: NPS superó meta). La audiencia no necesita reaprender cada vez; el código de color es consistente y por lo tanto invisible.

### Cambiá de color solo cuando cambie el tema

Si tu presentación cubre dos temas distintos — por ejemplo, primero análisis de ventas y después análisis de retención — podés cambiar la paleta de acento para marcar la transición. Knaflic recomienda que el cambio sea deliberado y evidente: un nuevo color de acento para una nueva historia. Pero dentro de cada historia, mantené la consistencia.

| Tema | Color de acento | Color de contexto |
|---|---|---|
| Ventas | Azul intenso (#1F618D) | Gris claro |
| Retención | Verde bosque (#1E8449) | Gris claro |
| Costos | Naranja quemado (#CA6F1E) | Gris claro |

La audiencia percibe el cambio de color como un cambio de capítulo, casi sin darse cuenta.

---

## Posición en la página: el patrón Z

Wilke y Knaflic coinciden en un principio que viene de la usabilidad web pero aplica perfectamente a gráficos y dashboards: en culturas que leen de izquierda a derecha, la audiencia recorre una página visual nueva en un patrón Z.

1. Empieza arriba a la izquierda.
2. Recorre horizontalmente hacia la derecha.
3. Baja en diagonal hacia la izquierda inferior.
4. Vuelve a recorrer hacia la derecha.

Esto significa que el contenido más importante — tu KPI principal, tu gráfico estrella, tu Big Idea — debe estar arriba a la izquierda. El contenido de apoyo va a la derecha o abajo. El contenido menos relevante, abajo a la derecha, que es lo último que la audiencia mira... si es que llega.

**Ejemplo de layout de dashboard:**

| Arriba izquierda (máxima atención) | Arriba derecha (segunda mirada) |
|---|---|
| Gráfico principal: evolución de ventas mensuales | KPI resumen: "Ventas totales $4.2M ▲ 8% vs. trimestre anterior" |

| Abajo izquierda (tercera mirada) | Abajo derecha (última mirada) |
|---|---|
| Gráfico de soporte: ventas por categoría de producto | Gráfico de soporte: comparación regional |

Si en cambio ponés el gráfico de ventas por región arriba a la izquierda y el gráfico principal abajo a la derecha, la audiencia va a dedicar sus primeros segundos de atención — los más valiosos — a un gráfico de soporte. Cuando llegue al gráfico principal, ya gastó energía cognitiva en información secundaria.

---

## Diseñar para daltonismo

Aproximadamente el 8% de los hombres y el 0.5% de las mujeres tienen alguna forma de deficiencia en la visión del color (CVD, *color vision deficiency*). La forma más común es la deuteranopía (dificultad para distinguir verde de rojo), seguida de la protanopía (dificultad similar pero con menor sensibilidad al rojo) y la tritanopía (dificultad con azul y amarillo, muy rara).

En una sala con quince gerentes hombres, estadísticamente al menos uno no distingue bien el rojo del verde. Si tu gráfico codifica información crítica — "rojo = pérdida, verde = ganancia" — estás excluyendo a esa persona de la conversación. Peor: probablemente no te lo va a decir.

Knaflic y Wilke recomiendan dos estrategias complementarias:

### 1. Evitá las combinaciones problemáticas

La combinación más conflictiva es rojo + verde. Si tenés que marcar positivo/negativo, usá **azul para positivo y naranja para negativo.** El azul y el naranja son distinguibles para prácticamente todas las formas de daltonismo.

| Evitá | Usá en su lugar |
|---|---|
| Rojo = malo, Verde = bueno | Naranja = malo, Azul = bueno |
| Rojo y verde como categorías en el mismo gráfico | Azul y naranja, o azul y amarillo |
| Escala de calor rojo-amarillo-verde (semáforo) | Escala azul claro a azul oscuro (secuencial, sin mezclar tonos) |

**Ejemplo.** Un gráfico de barras que compara la tasa de conversión antes y después de un rediseño del sitio.

*Mala práctica:* barra "antes" en rojo, barra "después" en verde. El daltónico ve dos barras de un gris similar y no entiende cuál es cuál.

*Buena práctica:* barra "antes" en gris medio, barra "después" en azul intenso. El gris retrocede, el azul avanza, y el daltónico distingue perfectamente ambas barras. Además, el azul comunica "esto es lo nuevo, prestá atención" de forma preatentiva.

### 2. Usá codificación redundante

El color nunca debería ser el único canal de información. Acompañalo con otro atributo visual: texto, posición, forma o patrón. Si falla el color — por daltonismo, por una impresión en blanco y negro, por un proyector mal calibrado — el segundo canal salva el mensaje.

Wilke lo llama *redundant coding* y lo considera una práctica de accesibilidad básica.

**Técnicas de codificación redundante:**

| Situación | Solo color (frágil) | Color + canal redundante (robusto) |
|---|---|---|
| Dos líneas en un gráfico | Línea roja y línea verde | Línea roja con etiqueta directa al final + línea verde con etiqueta directa al final |
| Barras positivas vs. negativas | Barras verdes y barras rojas | Barras por encima del eje cero en azul, por debajo en naranja (la posición ya distingue positivo/negativo; el color es refuerzo) |
| Categorías en scatterplot | Puntos rojos, verdes y azules | Puntos rojos (círculo), verdes (triángulo), azules (cuadrado). La forma + el color. |
| Alertas en tabla | Celda verde, celda amarilla, celda roja | Celda con ícono ✅, ⚠️, ❌ además del color. El símbolo funciona sin color. |

**Ejemplo concreto.** Preparás una tabla de desempeño de sucursales. Querés marcar visualmente las que están por debajo del 80% de su meta mensual.

*Solo color:* sombreás la fila completa en rojo claro. El gerente daltónico ve la tabla igual que el resto.

*Codificación redundante:* sombreás la fila en naranja claro **y** agregás un ícono ⚠️ en la primera columna, **y** ponés el número de desempeño en negrita. Tres canales. Si uno falla, los otros dos comunican. Y para el resto de la audiencia, la combinación es aún más clara que el color solo.

---

## Crear jerarquía visual en tres niveles

Combinando todos los principios anteriores, Knaflic propone una estructura de tres niveles de jerarquía visual para cualquier gráfico o dashboard:

| Nivel | Propósito | Atributos visuales | ¿Qué porcentaje del gráfico ocupa? |
|---|---|---|---|
| **Nivel 1: Mensaje principal** | Lo que la audiencia DEBE ver | Color intenso (azul, naranja), tamaño grande, posición arriba-izquierda | ~10% del área visual |
| **Nivel 2: Contexto necesario** | Información de apoyo para interpretar el mensaje | Gris medio, tamaño normal, posición intermedia | ~60% del área visual |
| **Nivel 3: Estructura** | Ejes, títulos, notas al pie que enmarcan el gráfico | Gris claro, tamaño pequeño, posición de borde | ~30% del área visual |

**Ejemplo aplicado a un gráfico de línea de ingresos diarios por un año:**

*Nivel 1 (10%):* una anotación en azul sobre el mes de julio que dice "Campaña de verano: +34% vs. junio". Una banda vertical sombreada suave sobre los 30 días de julio. La línea de ingresos en azul intenso durante julio.

*Nivel 2 (60%):* la línea de ingresos en gris medio para los otros 11 meses. Las etiquetas de mes en el eje X en gris medio.

*Nivel 3 (30%):* el eje Y con escala abreviada en gris claro, sin título (el título del gráfico ya explica qué mide). Una nota al pie chiquita en gris claro: "Fuente: sistema de facturación. Datos a diciembre 2024."

La audiencia ve la anotación azul primero, entiende el mensaje ("julio fue excepcional"), y después — si quiere — explora el resto del contexto. La jerarquía hizo el trabajo de priorizar por ella.

---

## Errores comunes al usar atributos preatentivos

Incluso conociendo la teoría, ciertos errores se repiten. Acá va una lista de los más frecuentes con su corrección inmediata.

| Error | Por qué falla | Corrección |
|---|---|---|
| **Destacar demasiados elementos** | Si el 60% del gráfico es "destacado", nada lo es. El ojo no sabe dónde mirar primero. | Volvé al 10%. Elegí un solo punto focal. Si necesitás más, creá dos gráficos separados. |
| **Usar rojo y verde como única distinción** | ~8% de hombres no los distingue. Además, el rojo tiene una carga cultural de "peligro" que puede distorsionar la interpretación. | Azul + naranja, o codificación redundante (color + texto + forma). |
| **Color arcoíris para datos secuenciales** | El arcoíris no tiene orden perceptual. ¿El verde es mayor que el amarillo? No hay respuesta innata. | Escala secuencial de un solo color (azul claro → azul oscuro). |
| **Usar tamaño/área para comparaciones cuantitativas precisas** | El ojo subestima diferencias de área. Un círculo con el doble de radio tiene 4x el área, pero el ojo lo percibe como ~2.5x más grande. | Usá posición sobre un eje común (barras) o longitud cuando necesites precisión comparativa. |
| **Olvidar el test de "cierra los ojos y abrilos"** | El creador del gráfico sabe exactamente qué quiso decir; la audiencia no está en su cabeza. | Hacé el test siempre, con vos mismo y con otra persona. |
| **Gris demasiado oscuro para el contexto** | Un gris #666666 compite visualmente con un azul de acento. El ojo no sabe cuál es el "gris de contexto" y cuál es "el dato que importa". | Contexto en gris #B0B0B0 o más claro. Reservá el color saturado solo para el foco. |
| **Usar intensidad de color sin orden natural en los datos** | Si usás azul oscuro → claro, la audiencia infiere un orden cuantitativo. Si tus datos son categorías (nombres de producto, ciudades), ese orden es falso. | Para categorías sin orden, usá tonos de color distintos (no intensidad del mismo color). |

**Ejemplo de error #6 (gris demasiado oscuro) corregido.** Un gráfico de barras tiene 10 productos. El producto "Audífonos Pro" es el más vendido y lo destacamos en azul. Los otros nueve productos los ponemos en gris #808080. El problema: el gris #808080 tiene un contraste similar al azul contra fondo blanco. El ojo no identifica claramente cuál es "especial".

Corrección: subimos el gris a #C8C8C8 (más claro, menos contraste) y bajamos el azul a un tono más saturado (#1F618D). Ahora el azul salta; los grises susurran. La audiencia sabe instantáneamente qué mirar.

---

## De la teoría a la práctica: una secuencia de aplicación

Cerrá esta sección con una secuencia mental que podés aplicar cada vez que crees un gráfico para comunicación:

1. **Definí el mensaje.** Si no podés escribirlo en una oración, el gráfico no está listo. (Esto viene de la sección 12.1.)
2. **Limpiá el desorden.** Bordes fuera, gridlines fuera, colores por defecto fuera. (Sección 12.2.)
3. **Empujá todo a gris.** Todo el gráfico, salvo lo que vas a destacar.
4. **Elegí UN elemento para destacar.** ¿Cuál es? Coloréalo con un solo tono de acento.
5. **Agregá anotación directa.** No hagas que la audiencia deduzca; escribí sobre el gráfico lo que querés que entiendan. "Caída del 14% en Q2."
6. **Hacé el test de los ojos.** ¿Van directo a tu punto focal? Si no, ajustá.
7. **Verificá daltonismo.** Preguntate: ¿si este gráfico estuviera en escala de grises, se entendería? Si no, agregá canal redundante.

En la próxima sección, vamos a explorar el legado de Edward Tufte y los principios de tinta proporcional, *chartjunk* y *lie factor* — ideas que complementan y profundizan todo lo que vimos hasta acá sobre cómo un gráfico comunica honestamente.

---

⬅ [Anterior: 12.2 Eliminar el desorden](02-eliminar-el-desorden.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.4 Tinta proporcional y el legado de Tufte](04-tinta-proporcional-y-el-legado-de-tufte.md)

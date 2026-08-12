# 6.2: Sesgo de selección y calidad de los datos

Si los datos de entrada son basura, el análisis de salida también lo será. En inglés se dice *garbage in, garbage out* (GIGO). No importa qué tan sofisticada sea tu técnica estadística: si los datos están mal, el resultado es inválido. Esta sección explora los vicios más comunes que contaminan los datos **antes** de que lleguen a tus manos.

> ⬅ [Anterior: 6.1 Población, muestra y muestreo aleatorio](01-poblacion-muestra-y-muestreo-aleatorio.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.3 Distribuciones muestrales y teorema central del límite](03-distribuciones-muestrales-y-teorema-central-del-limite.md)

---

## Garbage in, garbage out

Imaginá que cocinás con ingredientes podridos. No importa que seas un chef con estrella Michelin: el plato va a ser incomible. Con los datos pasa exactamente igual. Un t-test impecable, un modelo de regresión perfectamente especificado o un dashboard hermoso son **inútiles** si los datos subyacentes están sesgados, mal medidos o incompletos.

> **Ejemplo real:** en 2008, los modelos de riesgo de Wall Street (los famosos modelos VaR, *Value at Risk*) usaban datos de mercado de los 20 años anteriores — un período de relativa calma. Cuando llegó la crisis, esos modelos, matemáticamente impecables, colapsaron porque los datos de entrada no reflejaban la posibilidad de un crash. El resultado: la peor crisis financiera desde la Gran Depresión.

---

## Sesgo de autoselección

Ya lo mencionamos en la sección 6.1, pero merece un tratamiento más profundo. La autoselección ocurre cuando **los propios individuos deciden si forman parte de la muestra**. Los que deciden participar son sistemáticamente diferentes de los que no.

### El sesgo de las reseñas online

Las personas que escriben reseñas en internet no son una muestra aleatoria:
- Escriben los que tuvieron una experiencia **excelente** o **pésima**.
- El 90 % que tuvo una experiencia "normal" no escribe.
- Resultado: el promedio de estrellas está polarizado.

> **Ejemplo:** un hotel con 1000 huéspedes al mes. 10 tuvieron una experiencia pésima y escriben reseñas de 1 estrella. 15 tuvieron una experiencia mágica y escriben reseñas de 5 estrellas. Los otros 975 no escriben. El promedio visible es ~3.2 estrellas. Pero la experiencia real del huésped típico probablemente fue de 4 estrellas.

### Encuestas de satisfacción voluntarias

Cuando mandás una encuesta por email y solo responde el 5 % de los clientes, **ese 5 % no es representativo del 100 %**. Responde gente con opiniones fuertes (a favor o en contra). El 95 % silencioso puede estar satisfecho, insatisfecho o ser indiferente — pero no lo sabés.

> **Tip profesional:** cuando la tasa de respuesta es muy baja, la encuesta deja de ser una muestra y se convierte en un **censo de gente con ganas de opinar**, que es otra cosa.

---

## Sesgo de supervivencia (*survivorship bias*)

Este es uno de los sesgos más traicioneros porque es invisible: solo ves los datos de los que **sobrevivieron**. Los que desaparecieron —y que probablemente eran diferentes— no dejan rastro en tu dataset.

### El caso de los aviones en la Segunda Guerra Mundial

Durante la guerra, los analistas examinaban los aviones que volvían de combate, llenos de agujeros de bala. La idea intuitiva era reforzar las zonas más agujereadas. Pero Abraham Wald, un matemático, señaló lo obvio: **esos son los aviones que volvieron**. Los agujeros que ves están en zonas no letales. Los aviones derribados recibieron impactos en otras partes — el motor, la cabina — y nunca volvieron para ser analizados. Reforzaron justo las zonas **sin** agujeros visibles, y las bajas disminuyeron.

### Fondos mutuos y rendimientos "impresionantes"

Una empresa de inversiones lanza 20 fondos nuevos. Después de 3 años:
- 3 fondos tuvieron rendimientos excelentes (pura suerte).
- 10 tuvieron rendimientos mediocres.
- 7 rindieron mal y fueron **cerrados silenciosamente**.

La empresa ahora anuncia: "¡3 de nuestros fondos superan consistentemente al mercado!". Lo que no te dicen es que los otros 17 desaparecieron. Si solo mirás los sobrevivientes, cualquier industria parece llena de genios. Esto se llama *survivorship bias* en finanzas.

> **Ejemplo tuyo como analista:** si analizás las empresas que hoy cotizan en bolsa y concluís "invertir en tecnología es muy rentable", estás ignorando las cientos de empresas tecnológicas que quebraron y ya no están en el índice. Tus datos solo incluyen sobrevivientes.

---

## Sesgo de selección en grupos de tratamiento y control

Para evaluar si una intervención funciona, necesitás comparar un grupo que la recibió (tratamiento) con uno que no (control). Pero si los grupos no se arman aleatoriamente, cualquier diferencia puede deberse a quién está en cada grupo, no a la intervención.

> **Ejemplo:** querés evaluar un programa de capacitación laboral para exconvictos. Comparás la tasa de reincidencia entre los que tomaron el curso (25 %) y los que no (60 %). Parece un éxito, ¿no? El problema: **los que tomaron el curso fueron los que se ofrecieron como voluntarios**. Tal vez esas personas ya estaban más motivadas para no reincidir, con o sin curso. El efecto real del curso podría ser mucho menor, o incluso cero.

### Healthy user bias (sesgo del usuario saludable)

Las personas que toman vitaminas regularmente son más sanas que las que no. ¿Prueba eso que las vitaminas funcionan? No necesariamente. La gente que toma vitaminas también tiende a hacer ejercicio, comer mejor, dormir más y fumar menos. Son sistemáticamente diferentes. Comparar "tomadores de vitaminas" con "no tomadores" es comparar estilos de vida completos, no el efecto de una pastilla.

> **Ejemplo de negocio:** los clientes que asisten a tu webinar gratuito tienen mayor tasa de conversión a clientes pagos que los que no asisten. ¿El webinar causa la conversión? No exactamente: los que asisten ya están más interesados. El webinar filtra, no necesariamente convence.

---

## Sesgo de publicación (*publication bias*)

Este sesgo no está en tus datos sino en **lo que llega a publicarse**. Los estudios con resultados positivos ("el fármaco funciona", "la estrategia de marketing aumenta ventas") tienen muchas más probabilidades de ser publicados que los que no encuentran nada.

> **Ejemplo:** 100 equipos de investigación estudian si el té verde previene el cáncer. Por puro azar, 5 encuentran una correlación positiva (p < 0,05) y se publican. Los otros 95 no encuentran nada y quedan en un cajón. Si leés la literatura publicada, concluís que "hay evidencia de que el té verde previene el cáncer". La realidad: 95 de 100 estudios dicen lo contrario, pero nunca los viste.

En medicina esto es tan grave que hoy las revistas exigen que los estudios se **registren antes de empezar**, para poder saber cuántos se hicieron y cuántos nunca se publicaron.

---

## Sesgo de recuerdo (*recall bias*)

Las personas recuerdan el pasado de forma selectiva, especialmente cuando buscan explicar un evento presente. Si hoy te diagnostican una enfermedad, tu cerebro "reconstruye" tus hábitos pasados para encontrar una explicación.

> **Ejemplo:** un estudio de Harvard entrevistó a mujeres con cáncer de mama sobre su dieta en la juventud. Ellas reportaron dietas significativamente más altas en grasa que las mujeres sin cáncer. Pero —y esto es genial— los investigadores tenían encuestas de dieta de esas mismas mujeres de **años antes**, cuando ninguna tenía cáncer. Las dietas reales no diferían. El diagnóstico de cáncer había **alterado su recuerdo** de lo que comían. No es que mintieran: el cerebro reescribe memorias para darle sentido al presente.

---

## Muestras grandes vs. muestras representativas

Un error común es creer que "mientras más datos, mejor". Una muestra **grande y sesgada** puede ser peor que una muestra **chica y sesgada**, porque la primera te da una falsa sensación de precisión.

| Característica | Muestra grande sesgada | Muestra chica representativa |
|---|---|---|
| Tamaño | Millones de observaciones | Cientos o miles |
| Precisión | Altísima (error estándar ínfimo) | Moderada |
| Exactitud | Pésima (el sesgo no se va con el tamaño) | Buena |
| Conclusión | Muy precisa, totalmente equivocada | Algo imprecisa pero en la dirección correcta |

> **El ejemplo del Literary Digest** (sección 6.1) es perfecto: 10 millones de encuestados produjeron una predicción muy precisa del resultado... **equivocado**. Mientras tanto, 2000 encuestados bien elegidos acertaron.

---

## Cómo defenderte: preguntas para hacerle a tus datos

Antes de correr cualquier análisis, hacete estas preguntas:

1. **¿Cómo se recolectaron estos datos?** ¿Muestreo aleatorio? ¿Encuesta voluntaria? ¿Registros administrativos? La respuesta define qué podés inferir.

2. **¿Quién falta?** ¿Hay grupos que no aparecen en los datos? ¿Clientes que se dieron de baja? ¿Transacciones fallidas que no se registraron? ¿Empresas que quebraron?

3. **¿Qué sesgo de selección puede haber?** ¿Los datos vienen de gente que eligió participar? ¿De un período particular (ej. solo días hábiles)? ¿De ciertos canales (ej. solo ventas online, no físicas)?

4. **¿Hay efectos temporales?** Si los datos cubren una época atípica (una pandemia, una crisis, una promoción especial), no asumas que representan "lo normal".

5. **¿Se publicaron todos los resultados o solo los favorables?** Si estás leyendo un estudio o reporte, preguntate cuántos análisis se hicieron y cuántos se muestran.

---

## Conceptos clave de esta sección

| Sesgo | Definición | Pregunta para detectarlo |
|---|---|---|
| GIGO | Datos malos → conclusiones malas | ¿Confío en la fuente de estos datos? |
| Autoselección | Los que responden no representan al total | ¿Quién decidió estar en estos datos? |
| Supervivencia | Solo ves a los que "sobrevivieron" | ¿Quién falta? ¿Quién desapareció? |
| Selección en grupos | Los grupos no son comparables | ¿Se asignaron al azar o se autoseleccionaron? |
| Publicación | Solo se publican resultados positivos | ¿Cuántos estudios/experimentos se hicieron en total? |
| Recuerdo | La memoria reconstruye el pasado | ¿Los datos se registraron en el momento o se preguntaron después? |

---
⬅ [Anterior: 6.1 Población, muestra y muestreo aleatorio](01-poblacion-muestra-y-muestreo-aleatorio.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.3 Distribuciones muestrales y teorema central del límite](03-distribuciones-muestrales-y-teorema-central-del-limite.md)


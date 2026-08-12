# 3.2: El promedio bien elegido

"El salario promedio en esta empresa es de $5,700." ¿Es mucho? ¿Es poco? La pregunta correcta no es esa. La pregunta correcta es: **¿cuál promedio?**

La palabra "promedio" es una de las más escurridizas del idioma. Puede significar al menos tres cosas distintas — media, mediana y moda — y quien la usa puede elegir la que más le convenga sin mentir técnicamente. Esta sección te enseña a reconocer cuándo un promedio está contando la verdad... y cuándo está contando solo la parte que le sirve a quien lo eligió.

> ⬅ [Anterior: 3.1 La muestra con sesgo incorporado](01-la-muestra-con-sesgo-incorporado.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md)

---

## Media, mediana y moda: tres promedios, tres historias

Ya viste estas medidas en el Módulo 2. Pero acá las miramos con otros ojos: los del que quiere usarlas para engañarte.

| Promedio | Cómo se calcula | Cuándo miente |
|---|---|---|
| **Media** | Suma de todos los valores dividida por la cantidad | Cuando hay valores extremos que la inflan o la hunden |
| **Mediana** | El valor del medio (50 % arriba, 50 % abajo) | Cuando los extremos son lo que más importa (ej: cura de una enfermedad) |
| **Moda** | El valor que más se repite | Cuando la distribución tiene múltiples picos y uno solo no cuenta la historia |

---

## El barrio de los dos promedios

Huff cuenta la historia de un agente inmobiliario que quiere venderte una casa. En la primera conversación, te dice: "El ingreso promedio en este barrio es de **$15,000** al año." (Estamos en los años 50; ajustalo mentalmente a tu moneda y época.) Te sentís bien: vas a vivir entre gente próspera.

Un año después, el mismo agente — ahora como miembro de una asociación de contribuyentes — te pide que firmes contra un aumento de impuestos. Su argumento: "No podemos pagar más. El ingreso promedio en este barrio es de apenas **$3,500**."

¿Te mintió la primera vez o la segunda? **Ninguna de las dos.** Simplemente usó dos promedios distintos sobre los mismos datos.

El barrio tiene:
- 20 familias de agricultores y jubilados que ganan entre $2,000 y $5,000
- 3 multimillonarios de fin de semana que declaran ingresos enormes

La **media** ($15,000) se dispara por los tres ricos. La **mediana** ($3,500) refleja lo que gana la familia típica. El agente usó la media para vender y la mediana para quejarse de los impuestos. Mismos datos, misma gente, dos conclusiones opuestas. Las dos "correctas".

---

## Cuando "casi todos están por debajo del promedio"

Esto no es un chiste. En cualquier distribución de ingresos, la mayoría de la gente gana **menos** que la media. La razón es que los ingresos tienen una distribución asimétrica con cola larga hacia la derecha: mucha gente gana poco o mediano, y muy poca gente gana muchísimo. Esos pocos arrastran la media hacia arriba.

> **Ejemplo concreto:** una empresa tiene 90 empleados que ganan $2,000 cada uno y 3 dueños que se llevan $11,000 de sueldo cada uno más $15,000 de ganancias cada uno.
>
> - **Salario medio de los empleados:** $2,200
> - **Salario medio incluyendo a los dueños:** ($198,000 + $33,000) / 93 = $2,484
> - **Media de "salario y ganancia" de los dueños:** $26,000
> - **Si repartimos $30,000 de ganancias como bonus a los dueños y calculamos la media general:** ($198,000 + $33,000 + $30,000) / 93 = $2,806
>
> El dueño puede elegir entre publicar que el "salario promedio" es $2,200 o $2,806. O que "el promedio de ganancias de los dueños es solo $5,000" (después de distribuir bonus). Mismos datos. Distinta historia.

---

## La trampa del empleado "promedio"

Huff cuenta el caso de U.S. Steel: la empresa anunció que el salario semanal promedio de sus empleados subió un 107 % entre 1940 y 1948. Técnicamente cierto. Pero en 1940, con la economía saliendo de la Depresión, muchos empleados trabajaban medio tiempo. En 1948 trabajaban tiempo completo. El **salario semanal** subió porque trabajaban más horas, no porque les pagaran mejor por hora. El salario por hora — que es lo que realmente importa — probablemente subió mucho menos.

> **Regla:** cuando escuchés "aumentó el ingreso promedio", preguntate si aumentó lo que ganan por el mismo trabajo o si simplemente trabajan más.

---

## Media vs. mediana: cuándo cada una miente

### Caso 1: La enfermedad que "no vale la pena tratar"

Wheelan cuenta un ejemplo brillante. Tenés una enfermedad potencialmente fatal. El médico te dice que un nuevo medicamento "aumenta la mediana de supervivencia en 2 semanas". Dos semanas. Con los efectos secundarios y el costo, ¿vale la pena?

Pero resulta que el 40 % de los pacientes que toman el medicamento **se curan completamente** y viven décadas. El 60 % no responde y muere pronto. La mediana solo mira el valor del medio — ignora cuán lejos están los extremos. En este caso, la mediana esconde que el medicamento salva al 40 % de los pacientes.

> **Moraleja:** la mediana es resistente a outliers, y eso suele ser bueno. Pero cuando los outliers son justamente lo que te interesa (los que sobreviven, los que ganan, los que responden al tratamiento), la mediana te miente por omisión.

Stephen Jay Gould, el famoso biólogo evolutivo, fue diagnosticado con un cáncer que tenía una **mediana de supervivencia de 8 meses**. Él vivió 20 años más y murió de otra cosa. Escribió un artículo titulado "The Median Isn't the Message" ("La mediana no es el mensaje"): la mediana de 8 meses significaba que la mitad de los pacientes vivía al menos 8 meses, y algunos vivían **mucho** más. La distribución era asimétrica hacia la derecha, y la cola derecha era justamente donde él quería estar.

### Caso 2: La reducción de impuestos que beneficiaba a todos (guiño, guiño)

La administración Bush promocionó su recorte de impuestos diciendo que "92 millones de estadounidenses recibirían una reducción promedio de $1,083". ¿Era cierto? Técnicamente sí. Pero la **mediana** de la reducción era menos de $100. Un grupo pequeño de personas muy ricas recibía reducciones enormes, y esas reducciones enormes inflaban la media. La familia típica recibía bastante menos de lo que el "promedio" sugería.

---

## El "promedio" sin etiqueta

La revista *Time* publicó sobre sus nuevos suscriptores: "Su mediana de edad es 34 años y su ingreso familiar promedio es $7,270." ¿Por qué "mediana" para la edad y "promedio" para el ingreso? ¿Será que para la edad cualquiera de los dos da parecido, pero para el ingreso la media es más alta que la mediana? Si no especifican, desconfiá.

---

## Cómo detectar un promedio engañoso

| Pregunta | Por qué importa |
|---|---|
| ¿Es media, mediana o moda? | Si no te lo dicen, probablemente eligieron la que más les convenía |
| ¿Hay valores extremos? | Un solo Elon Musk en tu muestra de 100 personas te infla la media a cifras irreales |
| ¿Media y mediana son muy distintas? | Si Media ≫ Mediana → distribución asimétrica con cola a la derecha (ingresos, precios). Si Media ≪ Mediana → cola a la izquierda |
| ¿Quién está incluido en el promedio? | ¿Solo empleados de tiempo completo? ¿Solo los que respondieron? ¿Incluye al CEO? |
| ¿Cambió la base de comparación? | ¿El "antes" y el "después" usan el mismo tipo de promedio? ¿Los mismos criterios de inclusión? |

---

## El promedio de la familia "promedio"

Huff cierra el capítulo con dos ejemplos que muestran cómo un promedio — aunque sea correcto — puede llevar a decisiones desastrosas:

**Vivienda "promedio":** durante décadas, los constructores estadounidenses planificaron viviendas para la "familia promedio" de 3.6 personas. Traducido a la realidad: 3 o 4 personas, dos dormitorios. Pero ese tamaño "promedio" solo aplica al 45 % de las familias. El 35 % son de 1 o 2 personas; el 20 % son de 5 o más. Se construyeron demasiadas casas de dos dormitorios y muy pocas de los otros tamaños, porque el promedio ocultó la diversidad real.

**Altura "promedio":** en 1952, la revista *Collier's* publicó un gráfico para predecir cuánto mediría tu hijo de adulto según su estatura actual. "Científicamente probado." El problema: el gráfico se basaba en promedios de miles de chicos, pero cada chico crece a su propio ritmo. Algunos pegan el estirón a los 12, otros a los 16. Huff mide 1.80 m; el gráfico predecía 1.73 m. Tres pulgadas de error no es "ciencia".

> **En criollo:** "promedio" no significa "típico". La familia promedio de 3.6 personas no existe — es una abstracción matemática. Las decisiones basadas solo en promedios tratan a todos como si fueran iguales, y la realidad es tozudamente diversa.

---
⬅ [Anterior: 3.1 La muestra con sesgo incorporado](01-la-muestra-con-sesgo-incorporado.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md)

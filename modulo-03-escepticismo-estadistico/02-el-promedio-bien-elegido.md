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

Una agente inmobiliaria de la consultora "Bienes Raíces del Norte" quiere venderte una casa en Villa del Parque. En la primera conversación, te dice: "El ingreso promedio en este barrio es de **₲ 28,000,000** al mes." Te sentís bien: vas a vivir entre gente próspera.

Un año después, la misma agente — ahora como miembro de una asociación de contribuyentes — te pide que firmes contra un aumento del impuesto predial. Su argumento: "No podemos pagar más. El ingreso promedio en este barrio es de apenas **₲ 4,800,000**."

¿Te mintió la primera vez o la segunda? **Ninguna de las dos.** Simplemente usó dos promedios distintos sobre los mismos datos.

El barrio tiene:
- 25 familias de clase trabajadora y jubilados que ganan entre ₲ 3,000,000 y ₲ 7,000,000
- 4 empresarios con casas de fin de semana que declaran ingresos enormes

La **media** (₲ 28,000,000) se dispara por los cuatro ricos. La **mediana** (₲ 4,800,000) refleja lo que gana la familia típica. La agente usó la media para vender y la mediana para quejarse de los impuestos. Mismos datos, misma gente, dos conclusiones opuestas. Las dos "correctas".

---

## Cuando "casi todos están por debajo del promedio"

Esto no es un chiste. En cualquier distribución de ingresos, la mayoría de la gente gana **menos** que la media. La razón es que los ingresos tienen una distribución asimétrica con cola larga hacia la derecha: mucha gente gana poco o mediano, y muy poca gente gana muchísimo. Esos pocos arrastran la media hacia arriba.

> **Ejemplo concreto:** "Manufacturas del Norte SA" tiene 120 empleados que ganan ₲ 3,500,000 cada uno y 4 dueños que se llevan ₲ 18,000,000 de sueldo cada uno más ₲ 25,000,000 de ganancias cada uno.
>
> - **Salario medio de los empleados:** ₲ 3,500,000
> - **Salario medio incluyendo a los dueños:** (₲ 420,000,000 + ₲ 72,000,000) / 124 = ₲ 3,967,742
> - **Media de "salario y ganancia" de los dueños:** ₲ 43,000,000
> - **Si repartimos ₲ 60,000,000 de ganancias como bono a los dueños y calculamos la media general:** (₲ 420,000,000 + ₲ 72,000,000 + ₲ 60,000,000) / 124 = ₲ 4,451,613
>
> El dueño puede elegir entre publicar que el "salario promedio" es ₲ 3,500,000 o ₲ 4,451,613. O que "el promedio de ganancias de los dueños es solo ₲ 15,000,000" (después de distribuir bonos). Mismos datos. Distinta historia.

---

## La trampa del empleado "promedio"

"Manufacturas del Norte SA" anunció que el salario semanal promedio de sus empleados subió un 85 % entre 2010 y 2018. Técnicamente cierto. Pero en 2010, saliendo de una crisis económica, muchos empleados trabajaban medio tiempo. En 2018 trabajaban tiempo completo. El **salario semanal** subió porque trabajaban más horas, no porque les pagaran mejor por hora. El salario por hora — que es lo que realmente importa — probablemente subió mucho menos.

> **Regla:** cuando escuchés "aumentó el ingreso promedio", preguntate si aumentó lo que ganan por el mismo trabajo o si simplemente trabajan más.

---

## Media vs. mediana: cuándo cada una miente

### Caso 1: El tratamiento que "no vale la pena"

Tenés una enfermedad potencialmente fatal. El médico te dice que un nuevo medicamento desarrollado por "Laboratorios Biovital" "aumenta la mediana de supervivencia en 3 semanas". Tres semanas. Con los efectos secundarios y el costo, ¿vale la pena?

Pero resulta que el 35 % de los pacientes que toman el medicamento **se curan completamente** y viven décadas. El 65 % no responde y muere pronto. La mediana solo mira el valor del medio — ignora cuán lejos están los extremos. En este caso, la mediana esconde que el medicamento salva al 35 % de los pacientes.

> **Moraleja:** la mediana es resistente a outliers, y eso suele ser bueno. Pero cuando los outliers son justamente lo que te interesa (los que sobreviven, los que ganan, los que responden al tratamiento), la mediana te miente por omisión.

Un paciente famoso fue diagnosticado con un cáncer que tenía una **mediana de supervivencia de 8 meses**. Vivió 20 años más y murió de otra causa. La mediana de 8 meses significaba que la mitad de los pacientes vivía al menos 8 meses, y algunos vivían **mucho** más. La distribución era asimétrica hacia la derecha, y la cola derecha era justamente donde ese paciente quería estar.

### Caso 2: La reforma fiscal que beneficiaba a todos (guiño, guiño)

La administración del "Partido Renovación" promocionó su reforma fiscal diciendo que "5 millones de ciudadanos recibirían una reducción promedio de ₲ 1,800,000". ¿Era cierto? Técnicamente sí. Pero la **mediana** de la reducción era menos de ₲ 180,000. Un grupo pequeño de personas muy ricas recibía reducciones enormes, y esas reducciones enormes inflaban la media. La familia típica recibía bastante menos de lo que el "promedio" sugería.

---

## El "promedio" sin etiqueta

La revista "Horizonte" publicó sobre sus nuevos suscriptores: "Su mediana de edad es 32 años y su ingreso familiar promedio es ₲ 9,850,000." ¿Por qué "mediana" para la edad y "promedio" para el ingreso? ¿Será que para la edad cualquiera de los dos da parecido, pero para el ingreso la media es más alta que la mediana? Si no especifican, desconfiá.

---

## Cómo detectar un promedio engañoso

| Pregunta | Por qué importa |
|---|---|
| ¿Es media, mediana o moda? | Si no te lo dicen, probablemente eligieron la que más les convenía |
| ¿Hay valores extremos? | Un solo dueño de "Supermercados El Roble" en tu muestra de 100 personas te infla la media a cifras irreales |
| ¿Media y mediana son muy distintas? | Si Media ≫ Mediana → distribución asimétrica con cola a la derecha (ingresos, precios). Si Media ≪ Mediana → cola a la izquierda |
| ¿Quién está incluido en el promedio? | ¿Solo empleados de tiempo completo? ¿Solo los que respondieron? ¿Incluye al CEO? |
| ¿Cambió la base de comparación? | ¿El "antes" y el "después" usan el mismo tipo de promedio? ¿Los mismos criterios de inclusión? |

---

## El promedio de la familia "promedio"

Dos ejemplos muestran cómo un promedio — aunque sea correcto — puede llevar a decisiones desastrosas:

**Vivienda "promedio":** durante años, la constructora "Edificar SA" planificó viviendas para la "familia promedio" de 3.8 personas. Traducido a la realidad: 3 o 4 personas, dos dormitorios. Pero ese tamaño "promedio" solo aplica al 42 % de las familias. El 38 % son de 1 o 2 personas; el 20 % son de 5 o más. Se construyeron demasiadas casas de dos dormitorios y muy pocas de los otros tamaños, porque el promedio ocultó la diversidad real.

**Altura "promedio":** la revista "Familia Hoy" publicó un gráfico para predecir cuánto mediría tu hijo de adulto según su estatura actual. "Respaldado por estudios científicos." El problema: el gráfico se basaba en promedios de miles de chicos, pero cada chico crece a su propio ritmo. Algunos pegan el estirón a los 11, otros a los 15. Un padre mide 1.78 m; el gráfico predecía para su hijo 1.72 m. Seis centímetros de error no es "ciencia".

> **En criollo:** "promedio" no significa "típico". La familia promedio de 3.8 personas no existe — es una abstracción matemática. Las decisiones basadas solo en promedios tratan a todos como si fueran iguales, y la realidad es tozudamente diversa.

---
⬅ [Anterior: 3.1 La muestra con sesgo incorporado](01-la-muestra-con-sesgo-incorporado.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md)

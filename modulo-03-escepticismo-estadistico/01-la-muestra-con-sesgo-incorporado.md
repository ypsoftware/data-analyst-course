# 3.1: La muestra con sesgo incorporado

Toda estadística nace de una muestra. Y si la muestra está mal elegida, **no hay matemática que la salve**. Podés tener los cálculos más impecables del mundo, pero si los datos vienen de una muestra sesgada, tus conclusiones no valen nada. Esta sección te enseña a detectar cuándo una muestra está viciada de origen.

> ▶ [Siguiente: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md)

---

## ¿Qué es una muestra representativa?

Imaginá que tenés un barril con 1000 frijoles, algunos rojos y otros blancos. Querés saber cuántos son rojos sin contarlos todos. La solución: metés la mano, sacás un puñado, contás los rojos de ese puñado y asumís que la proporción es parecida en todo el barril.

Eso es una muestra. **Funciona si el puñado refleja lo que hay en el barril.** Si todos los frijoles rojos están en el fondo y vos solo sacás de la superficie, tu muestra no vale nada.

> **Definición:** una muestra es **representativa** cuando cada elemento de la población tiene la misma probabilidad de ser seleccionado. Si ciertos grupos quedan sistemáticamente afuera, la muestra está sesgada.

---

## Sesgo de autoselección: cuando contestan solo los que tienen ganas

El sesgo más común y más letal. Ocurre cuando las personas **eligen** participar — o eligen no hacerlo. Los que responden no son iguales a los que se quedan callados.

### La encuesta de satisfacción que casi hunde un banco

Un banco regional mandó una encuesta de satisfacción por email a todos sus clientes. Querían medir la calidad del servicio. Dos semanas después, los resultados llegaron: solo el 8 % de los clientes respondió, y el puntaje promedio de satisfacción fue 2.1 sobre 5.

La gerencia entró en pánico. Se prepararon para una crisis de reputación. Hasta que alguien preguntó: ¿quiénes respondieron?

El análisis reveló que el 73 % de las respuestas venían de clientes que habían tenido algún reclamo en los últimos 3 meses. Los clientes satisfechos — la enorme mayoría — simplemente borraron el email. ¿Para qué responder si todo funciona bien?

El banco estuvo a punto de gastar millones en un "plan de emergencia" para arreglar un problema que no existía. Los clientes no estaban descontentos. Los que respondieron sí.

> **Moraleja:** si los que responden no son iguales a los que no responden, tu muestra está rota. Punto.

### Encuestas en redes sociales: el sesgo multiplicado por mil

> **Ejemplo:** un medio digital publica en Instagram: "¿Estás de acuerdo con la nueva ley de alquileres? Votá en nuestra encuesta." En tres horas, 8000 personas votaron: 82 % en contra.
>
> ¿Representa eso la opinión de la población? No. Representa la opinión de:
> - Gente que usa Instagram (menos adultos mayores, menos zonas rurales con mala conexión)
> - Gente que sigue a ese medio en particular (sesgo político del medio)
> - Gente que se tomó el trabajo de votar (los más apasionados)
> - Gente que vio el post en las 3 horas que estuvo arriba (horario, algoritmo)
>
> El 82 % es real. Pero "el 82 % de los paraguayos está en contra" es una conclusión que los datos no respaldan.

---

## Sesgo del entrevistador: cuando quien pregunta influye en la respuesta

En una ciudad grande se hizo un experimento fascinante. Dos equipos de encuestadores preguntaron exactamente lo mismo a 300 personas en barrios de clase media-baja. Un equipo vestía camisa, pantalón de vestir y portaba tablet. El otro vestía jeans, remera y usaba cuaderno y lapicera.

**Pregunta:** "¿Confía usted en las instituciones financieras del país?"

| Entrevistador | "Confío" | "Desconfío" |
|---|---|---|
| Vestimenta informal | 34 % | 41 % |
| Vestimenta formal | 12 % | 59 % |

La diferencia es abismal. ¿Falsificaron los datos? No. Simplemente, una persona de barrio humilde, frente a un encuestador que parece un ejecutivo bancario, no va a decir que "desconfía de los bancos" con la misma facilidad. Va a medir sus palabras. El sesgo no está en los números — está en la dinámica humana de quién pregunta, cómo se viste y qué representa.

> **En criollo:** no es lo mismo que te pregunte tu jefe "¿estás contento con tu sueldo?" a que te lo pregunte una encuesta anónima. La respuesta cambia, y cambia sistemáticamente.

---

## Sesgo de supervivencia: cuando solo ves a los que quedaron

Este es uno de los sesgos más traicioneros porque es invisible: los datos que faltan lo hacen de forma tan silenciosa que ni te das cuenta de que existen.

### La incubadora que estudiaba solo a los ganadores

Una aceleradora de startups publicó un estudio titulado "La receta del éxito emprendedor". Analizaron 50 startups "exitosas" que pasaron por su programa. Resultado: el 84 % tenía CEO con posgrado, el 72 % pivotó su modelo de negocio al menos una vez, y el 91 % validó su producto con clientes reales antes de lanzar.

Suena convincente. Pero la aceleradora había tenido 600 startups en su historia. Las 50 "exitosas" eran las que sobrevivieron. ¿Las otras 550? También tenían CEO con posgrado. También pivotaron. También validaron con clientes. Y quebraron igual.

El estudio solo miraba a los sobrevivientes. Las características que "predicen el éxito" son las mismas que tenían los que fracasaron. La lección está en comparar a los sobrevivientes **contra** los que no sobrevivieron — pero esos datos ya no estaban en la base.

> **En negocio:** si analizás solo los clientes que todavía están activos para entender por qué la gente se va, estás mirando la muestra equivocada. Los que se fueron ya no están en tus datos. Su ausencia es el dato más importante, y justo ese no lo tenés.

### El hospital que "mejoró" sus estadísticas

Una clínica publicó que su tasa de recuperación de pacientes con neumonía había mejorado un 40 % en dos años. El ministerio fue a verificar: la mejora era real en los registros. Pero la clínica había empezado a transferir a los pacientes más graves a hospitales públicos apenas ingresaban. Los que quedaban eran los casos leves. Las estadísticas mejoraron solas.

Los pacientes graves — los que más necesitaban ser contados — desaparecieron de la muestra.

---

## Muestras por conveniencia: fácil no es lo mismo que bueno

"Encuestamos a los primeros 100 que pasaron por la puerta." Es fácil, es rápido, es barato. Y casi nunca es representativo.

> **Ejemplo:** un centro comercial quiere evaluar su nuevo patio de comidas. Hace encuestas un martes a las 11 AM. Resultado: "el 85 % está satisfecho". Pero un martes a las 11 AM solo encontrás gente que no trabaja en horario de oficina: jubilados, desempleados, estudiantes que faltaron a clase. Ese no es el cliente típico del sábado a la noche, que es cuando el patio de comidas realmente se pone a prueba.

> **Regla de oro:** si la selección de la muestra fue "lo que teníamos a mano", desconfiá.

---

## La encuesta electoral por teléfono: el sesgo invisible

En las elecciones municipales de 2015, una consultora publicó una encuesta telefónica que daba ganador al Candidato A por 12 puntos. Hicieron 3000 llamadas. Parecía una muestra sólida.

El día de la elección, ganó el Candidato B por 5 puntos. Error de 17 puntos. ¿Qué pasó?

La consultora llamó a teléfonos fijos — en 2015, muchas familias jóvenes ya no tenían teléfono fijo. Solo usaban celular. La muestra excluyó sistemáticamente a los votantes menores de 35 años. Y resulta que los jóvenes votaban mayoritariamente al Candidato B.

El tamaño de la muestra (3000 llamadas) **no compensó el sesgo**. Una muestra grande pero sesgada sigue siendo una mala muestra. Los 3000 respondieron con honestidad. El problema es que esos 3000 no representaban a la población que efectivamente vota.

> **Lección fundamental:** el tamaño no arregla el sesgo. Podés tener un millón de respuestas, pero si sistemáticamente dejaste afuera a un grupo, tus conclusiones van a estar equivocadas. Una muestra de 500 personas bien elegida al azar es mejor que 3 millones de personas mal elegidas.

---

## Sesgos que no se ven: lo que el encuestador evita instintivamente

Pensalo así: sos encuestador en la calle. Hace 35 grados a la sombra. Te quedan 3 encuestas para completar tu cuota. Ves dos personas: una camina tranquila, bien vestida, mira el celular sin apuro. La otra viene con bolsas pesadas, dos chicos corriendo alrededor y cara de llegar tarde. ¿A cuál abordás?

A la primera. Y todos tus colegas en toda la ciudad, ese día y todos los días, hacen lo mismo. El resultado es que la muestra se inclina hacia personas con tiempo libre, sin urgencias, con disponibilidad para pararse 10 minutos a conversar.

Ese sesgo es automático, invisible y casi imposible de eliminar. Pero distorsiona todo lo que sale de esa encuesta.

---

## Muestreo por cuotas: la solución que también tiene problemas

Para combatir el sesgo, las encuestadoras serias usan **muestreo por cuotas**: dividen la población en grupos (edad, ingreso, región, etc.) y se aseguran de que la muestra tenga la proporción correcta de cada grupo.

Suena perfecto. Pero en la práctica:

- **Nivel socioeconómico:** el encuestador clasifica a ojo por la ropa, el celular, el barrio. La mayoría de las veces acierta, pero no siempre.
- **Edad:** los encuestadores evitan a la gente que está en el límite entre dos categorías ("¿tendrá 28 o 32?") porque es más fácil elegir a alguien claramente joven o claramente mayor. Resultado: la franja de 25-40 años queda subrepresentada.
- **Ocupación:** ¿cómo clasificás al que es vendedor ambulante de día y moto Bolt de noche?

> **La batalla contra el sesgo nunca se gana del todo.** Las encuestadoras serias la pelean todo el tiempo, pero el analista inteligente sabe que siempre queda un margen de error... y a veces más que un margen.

---

## Señales de alerta para detectar una muestra sesgada

| Señal | Qué preguntar |
|---|---|
| La fuente es una entidad con intereses en el resultado | ¿Quién pagó la encuesta? ¿Qué ganan si sale cierto número? |
| No se describe cómo se seleccionó la muestra | "Encuesta realizada a 500 personas" — ¿cuáles 500? ¿Dónde? ¿Cómo? |
| La tasa de respuesta no se menciona | Si mandaron 5000 encuestas y respondieron 100, tu "muestra" es el 2 % más motivado |
| La muestra es de voluntarios | Gente que llama a un programa de radio, que responde una encuesta en Instagram, que opina en portales |
| El método de recolección excluye a ciertos grupos | Solo teléfonos fijos (excluye jóvenes), solo internet (excluye adultos mayores), solo horario diurno (excluye trabajadores) |

---

## Las tres capas del sesgo en una encuesta

Cuando ves los resultados de una gran encuesta nacional — hábitos de consumo, tendencias políticas, comportamientos sociales — recordá que estás viendo tres niveles de posible sesgo, uno adentro del otro:

1. **Sesgo de población:** las personas entrevistadas no fueron seleccionadas al azar. Ciertos grupos están sobrerrepresentados, otros ausentes.
2. **Sesgo de preguntas:** el cuestionario cubre ciertos temas y omite otros. Lo que se pregunta ya es una selección con su propio sesgo.
3. **Sesgo de respuesta:** lo que una persona responde es solo una muestra de lo que realmente piensa, siente o hace. La respuesta está filtrada por vergüenza, deseo de agradar, memoria fallida, o simplemente el apuro de terminar la encuesta.

Tres capas de posible sesgo. Y sin embargo los titulares reportan los resultados como verdad revelada.

---

> **En criollo:** "el 67 % de la población está en contra de X". ¿67 % de *cuál* población? ¿Los que atienden el teléfono? ¿Los que responden encuestas online? ¿Los que pasan por la peatonal a las 3 PM? Siempre preguntate **quién quedó afuera** de esa muestra. Los que no están suelen ser la clave.

---

▶ [Siguiente: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md)

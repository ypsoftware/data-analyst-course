# 3.1: La muestra con sesgo incorporado

Toda estadística nace de una muestra. Y si la muestra está mal elegida, **no hay matemática que la salve**. Podés tener los cálculos más impecables del mundo, pero si los datos vienen de una muestra sesgada, tus conclusiones valen menos que un billete del Monopoly. Esta sección te enseña a detectar cuándo una muestra está viciada de origen.

> ▶ [Siguiente: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md)

---

## ¿Qué es una muestra representativa?

Imaginá que tenés un barril con 1000 frijoles, algunos rojos y otros blancos. Querés saber cuántos son rojos sin contarlos todos. La solución: metés la mano, sacás un puñado, contás los rojos de ese puñado y asumís que la proporción es parecida en todo el barril.

Eso es una muestra. **Funciona si el puñado refleja lo que hay en el barril.** Si todos los frijoles rojos están en el fondo y vos solo sacás de la superficie, tu muestra no vale nada.

> **Definición:** una muestra es **representativa** cuando cada elemento de la población tiene la misma probabilidad de ser seleccionado. Si ciertos grupos quedan sistemáticamente afuera, la muestra está sesgada.

---

## Sesgo de autoselección: cuando contestan solo los que tienen ganas

El sesgo más común y más letal. Ocurre cuando las personas **eligen** participar — o elegir no hacerlo. Los que responden no son iguales a los que se quedan callados.

### El graduado de Yale que ganaba $25,111

Huff abre su libro con este ejemplo perfecto. En 1949, la revista *Time* publicó que "el graduado promedio de Yale, promoción 1924, gana $25,111 al año". Una cifra impresionantemente precisa... y casi con certeza falsa.

**¿De dónde salió ese número?** De una encuesta enviada a los exalumnos. Pero:
- Muchos graduados tenían dirección desconocida 25 años después. ¿Quiénes son los "perdidos"? No los ejecutivos exitosos — esos están en el *Who's Who*. Los perdidos son los que no tuvieron una carrera brillante: empleados de comercio, artistas que apenas sobreviven, desempleados.
- De los que sí recibieron la encuesta, muchos no respondieron. ¿Quiénes tiran un cuestionario de ingresos a la basura? Principalmente los que no tienen mucho que presumir.

Resultado: la muestra excluyó sistemáticamente a los dos grupos que más habrían bajado el promedio. El $25,111 no representa a la promoción 1924 — representa solo a los que tenían dirección conocida **y** ganas de contar cuánto ganaban.

> **Moraleja:** si los que responden no son iguales a los que no responden, tu muestra está rota. Punto.

### Encuestas de satisfacción por email

> **Ejemplo:** una empresa manda una encuesta de satisfacción por correo. Los clientes furiosos responden con entusiasmo — tienen algo que descargar. Los clientes satisfechos la ignoran — total, todo funciona bien, ¿para qué perder el tiempo?
>
> Resultado: la "satisfacción promedio" sale 2,3 sobre 5. La empresa entra en pánico. Pero la realidad probablemente es otra: los que no respondieron estaban contentos, y su silencio pesa tanto como las quejas de los enojados.

---

## Sesgo del entrevistador: cuando quien pregunta influye en la respuesta

El ejemplo más brutal de Huff viene de una encuesta hecha durante la Segunda Guerra Mundial. El National Opinion Research Center envió dos equipos de entrevistadores a preguntar lo mismo a 500 personas negras en una ciudad del sur de Estados Unidos. Un equipo era blanco, el otro negro.

**Pregunta:** "¿Cree que los negros serían tratados mejor o peor si Japón conquistara Estados Unidos?"

| Entrevistador | "Mejor" | "Peor" |
|---|---|---|
| Negro | 9 % | 25 % |
| Blanco | 2 % | 45 % |

La diferencia es abismal. ¿Falsificaron los datos? No. Simplemente, una persona negra en el sur segregado, en plena guerra, frente a un entrevistador blanco, no va a decir algo que suene "desleal". Va a decir lo que cree que el entrevistador blanco quiere escuchar. El sesgo no está en los números — está en la dinámica humana de quién pregunta y quién responde.

> **En criollo:** no es lo mismo que te pregunte tu jefe "¿estás contento con tu sueldo?" a que te lo pregunte una encuesta anónima. La respuesta cambia, y cambia sistemáticamente.

---

## Sesgo de supervivencia: cuando solo ves a los que quedaron

Este es uno de los sesgos más traicioneros porque es invisible: los datos que faltan lo hacen de forma tan silenciosa que ni te das cuenta de que existen.

### Los aviones que no volvieron

Durante la Segunda Guerra Mundial, los ingenieros analizaban los aviones que regresaban de combate para decidir dónde reforzar el blindaje. Veían agujeros de bala en las alas y el fuselaje. Casi ninguno en el motor.

¿Conclusión obvia? Reforzar las alas. **Error.** Los aviones alcanzados en el motor no volvían. Los datos que tenían venían solo de los sobrevivientes. Un matemático llamado Abraham Wald señaló esto y recomendó blindar justamente donde **no** veían agujeros: ahí era donde los impactos eran letales.

> **En negocio:** si analizás solo los clientes que todavía están activos para entender por qué la gente se va, estás mirando la muestra equivocada. Los que se fueron ya no están en tus datos. Su ausencia es el dato más importante, y justo ese no lo tenés.

### El registro de cáncer que no era tal cosa

Los registros del Connecticut Tumor Registry parecían mostrar un aumento espectacular en la tasa de supervivencia al cáncer entre 1935 y 1941. Gran noticia... salvo que esos registros **empezaron** en 1941. Todo lo anterior se obtuvo rastreando hacia atrás. Muchos pacientes se habían ido de Connecticut, y no se sabía si habían vivido o muerto. Los casos "perdidos" —probablemente los que murieron— simplemente desaparecieron de la estadística. El sesgo de supervivencia fabricó una mejora que no existía.

---

## Muestras por conveniencia: fácil no es lo mismo que bueno

"Encuestamos a los primeros 100 que pasaron por la puerta." Es fácil, es rápido, es barato. Y casi nunca es representativo.

> **Ejemplo:** un centro comercial quiere evaluar su nuevo patio de comidas. Hace encuestas un martes a las 11 AM. Resultado: "el 85 % está satisfecho". Pero un martes a las 11 AM solo encontrás gente que no trabaja en horario de oficina: jubilados, desempleados, estudiantes que faltaron a clase. Ese no es el cliente típico.

O peor aún — una encuestadora que entrevista en una estación de tren porque "ahí se encuentra todo tipo de gente". ¿Todo tipo? Madres con hijos chicos, personas con movilidad reducida, gente que trabaja desde casa... todos subrepresentados.

> **Regla de oro:** si la selección de la muestra fue "lo que teníamos a mano", desconfiá.

---

## El fiasco del Literary Digest (1936)

El Literary Digest era una revista que había predicho correctamente las elecciones de 1920, 1924, 1928 y 1932 mediante encuestas por correo. En 1936, envió 10 millones de cuestionarios. Recibió 2.4 millones de respuestas. Su predicción: **Landon 370, Roosevelt 161** (votos electorales).

Resultado real: **Roosevelt 523, Landon 8**. El error más colosal en la historia de las encuestas.

**¿Qué pasó?** La muestra venía de dos fuentes: suscriptores de la revista y guías telefónicas. En 1936, en plena Gran Depresión, tener teléfono y suscripción a una revista era un lujo. La muestra estaba sesgada hacia los republicanos de mayor poder adquisitivo. El tamaño de la muestra (2.4 millones, enorme) **no compensó el sesgo**. Una muestra grande pero sesgada sigue siendo una mala muestra.

> **Lección fundamental:** el tamaño no arregla el sesgo. Podés tener un millón de respuestas, pero si sistemáticamente dejaste afuera a un grupo, tus conclusiones van a estar equivocadas. Una muestra de 1000 personas bien elegida al azar es mejor que 2 millones de personas mal elegidas.

---

## Sesgos que no se ven: el encuestador en la calle

Huff describe un problema cotidiano en el trabajo de campo. Supongamos que sos encuestador, parado en una esquina. Necesitás completar una cuota: hombre, mayor de 40, urbano. Ves dos candidatos. Uno está bien vestido, tiene pinta de amable. El otro está desaliñado y con cara de pocos amigos.

¿A cuál abordás? A cuál abordarían tus colegas en todo el país, todos los días, durante semanas. El resultado: la muestra se inclina sistemáticamente hacia personas de mejor apariencia, más educación, hábitos más convencionales. Nadie lo hizo a propósito. Pero el sesgo está ahí, automático, invisible, y distorsiona todo lo que sale de esa encuesta.

> **Esto explica por qué tantas encuestas subestiman candidatos "anti-sistema":** los encuestadores evitan instintivamente a la persona que parece "difícil", y esa persona es justamente la que vota distinto.

---

## Muestreo aleatorio estratificado: la solución que también tiene problemas

Para combatir el sesgo, los encuestadores serios usan **muestreo aleatorio estratificado**: dividen la población en grupos (edad, ingreso, región, etc.) y se aseguran de que la muestra tenga la proporción correcta de cada grupo.

Suena perfecto. Pero en la práctica:

- **Raza:** el encuestador juzga a ojo. La mayoría de las veces acierta, pero no siempre.
- **Ingreso:** mucho más difícil de determinar mirando a alguien en la calle.
- **Ocupación:** ¿cómo clasificás al que es agricultor medio tiempo y taxista medio tiempo?
- **Edad:** los encuestadores evitan a la gente que está en el límite entre dos categorías ("¿tendrá 38 o 42?") porque es más fácil elegir a alguien claramente joven o claramente mayor. Resultado: la franja de 35-45 años queda subrepresentada.

> **La batalla contra el sesgo nunca se gana del todo.** Las encuestadoras serias la pelean todo el tiempo, pero el lector inteligente sabe que siempre queda un margen de error... y a veces más que un margen.

---

## Señales de alerta para detectar una muestra sesgada

| Señal | Qué preguntar |
|---|---|
| La fuente es una entidad con intereses en el resultado | ¿Quién pagó la encuesta? ¿Qué ganan si sale cierto número? |
| No se describe cómo se seleccionó la muestra | "Encuesta realizada a 500 personas" — ¿cuáles 500? ¿Dónde? ¿Cómo? |
| La tasa de respuesta no se menciona | Si mandaron 5000 encuestas y respondieron 100, tu "muestra" es el 2 % más motivado |
| La muestra es de voluntarios | Gente que llama a un programa de radio, que responde una encuesta online, que opina en redes |
| El método de recolección excluye a ciertos grupos | Solo teléfonos fijos (excluye jóvenes), solo internet (excluye adultos mayores), solo horario diurno (excluye trabajadores) |

---

## El caso Kinsey: tres niveles de muestreo anidados

Huff señala que el famoso informe Kinsey sobre sexualidad tiene **tres niveles** de muestreo, y cada uno introduce su propio sesgo:

1. **Muestra de la población:** las personas entrevistadas no fueron seleccionadas al azar. Eran voluntarios, y ciertos grupos están sobrerrepresentados.
2. **Muestra de preguntas:** el cuestionario cubre ciertos temas y omite otros. Lo que se pregunta ya es una selección.
3. **Muestra de actitudes:** lo que una persona responde es solo una muestra de lo que realmente piensa, siente o hace. La respuesta está filtrada por vergüenza, deseo de agradar, memoria fallida.

Tres capas de posible sesgo. Y sin embargo los medios reportaron los resultados como verdad revelada.

---

> **En criollo:** "el 67 % de los estadounidenses está en contra de X". ¿67 % de *cuáles* estadounidenses? ¿Los que atienden el teléfono? ¿Los que responden encuestas online? ¿Los que pasan por la calle a las 3 PM? Siempre preguntate **quién quedó afuera** de esa muestra. Los que no están suelen ser la clave.

---
▶ [Siguiente: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md)

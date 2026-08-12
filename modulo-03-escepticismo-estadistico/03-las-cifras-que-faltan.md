# 3.3: Las cifras que faltan

A veces lo más importante en una estadística no es lo que dice... sino lo que **no** dice. Las omisiones no son accidentes: son la herramienta más elegante del manipulador estadístico. No miente — simplemente no te cuenta todo. Y lo que falta suele ser justamente lo que cambiaría tu conclusión.

> ⬅ [Anterior: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.4 Mucho ruido y pocas nueces](04-mucho-ruido-y-pocas-nueces.md)

---

## "Reduce las caries un 23 %" (con letra chica)

La publicidad lo anuncia con letra gigante: "Usuarios reportan 23 % menos caries con la pasta dental Doakes." Resultados de un "laboratorio independiente", certificado por un contador público. ¿Qué más podés pedir?

Letra chica: el grupo de prueba consistió en **doce personas**. Doce. Con una muestra de ese tamaño, cualquier resultado puede deberse al azar.

¿Cómo funciona el truco? Simple: Doakes agarra a doce personas, las pone a usar la pasta seis meses y mide las caries. Una de tres cosas va a pasar: más caries, menos caries, o igual. Si salen más o igual, archivan el resultado y prueban con otro grupo. Tarde o temprano, por pura casualidad, un grupo de doce va a mostrar una mejora enorme. Y ese es el que sale en el aviso.

> **Contraprueba casera:** tirá una moneda 10 veces. ¿Cuántas caras salieron? Si salieron 8, ¿"probaste" que la moneda sale cara el 80 % de las veces? No — simplemente tuviste una racha de suerte. Con 10 tiradas, resultados de 8/10 o incluso 9/10 son perfectamente normales por azar. Con 1000 tiradas, ese sesgo desaparece.

---

## El problema de la muestra chica

Huff cuenta la historia de una prueba de vacuna contra la polio en los años 50: 450 niños vacunados, 680 sin vacunar como grupo de control. Vino una epidemia. ¿Resultado? **Ningún** niño en **ningún** grupo contrajo polio. Cero casos en vacunados, cero en controles.

¿La vacuna era perfecta o inútil? **Ninguna de las dos.** Con la tasa normal de polio paralítica en ese momento, en un grupo de ese tamaño se esperaban solo 2 casos. La muestra era demasiado chica para detectar nada. Para tener un resultado significativo se necesitaban entre 15 y 25 veces más niños.

Pero el titular ya había salido: "Vacuna 100 % efectiva." La cifra que faltaba — el tamaño de muestra necesario para que el estudio tuviera sentido — no aparecía en ningún lado.

> **Regla de oro de la muestra chica:** con pocos datos, cualquier cosa parece un patrón. Cuatro clientes seguidos que cancelan en enero no significan una crisis de retención — pueden ser mala suerte puntual.

---

## Medidas de dispersión: el gran ausente

"El tiempo promedio de respuesta de nuestro servicio técnico es de 4 horas."

Suena razonable. Pero:

> **Servicio A:** Desviación estándar = 0.5 horas. Casi todos los clientes esperan entre 3 y 5 horas. **Predecible.**
> **Servicio B:** Desviación estándar = 15 horas. Algunos clientes son atendidos en 10 minutos; otros esperan 3 días. **Un caos.**
>
> Misma media de 4 horas. Experiencia completamente distinta. La desviación estándar — la cifra que falta — es la que te dice si el promedio describe una realidad consistente o si es una ficción matemática escondiendo una variabilidad salvaje.

### El clima "perfecto" que te congela

La temperatura media anual en el desierto de California es 61 °F (unos 16 °C). Agradable, ¿no? La de la isla de San Nicolás, también en California, es... 61 °F. Mismo promedio.

Pero en el desierto la temperatura oscila entre -9 °C y 40 °C. En San Nicolás, entre 8 °C y 30 °C. Elegir casa basándote solo en la media es como elegir esposo por la altura: omitiste todo lo relevante.

> **Regla:** nunca aceptes un promedio sin su medida de dispersión. Media sin desviación estándar es como un restaurante sin carta: no sabés lo que te van a servir.

---

## Porcentajes sin base

"Las ventas subieron un 150 % este mes."

¿De cuánto a cuánto?

- De $100 a $250: impresionante como porcentaje, insignificante como plata.
- De $1 millón a $2.5 millones: cambia las proyecciones del año.
- De 2 clientes a 5 clientes: la muestra es ridículamente chica; el porcentaje no significa nada.

Ningún porcentaje significa nada sin saber **el número absoluto del que parte.**

### La tasa impositiva que "se disparó"

Wheelan cuenta que vio un aviso: su tasa de impuestos para el distrito de tuberculosis iba a subir un **527 %**. A organizar una protesta, entonces. Hasta que investigó: el aumento representaba pasar de $1.15 a $6.00 por propietario. Menos que un sándwich.

> **Moraleja:** los porcentajes sobre bases chicas asustan gratis. "Creció 1000 %" puede significar "pasó de 1 a 10". Siempre preguntá: ¿de cuánto a cuánto en números reales?

---

## Decimales que no vienen al caso

"La edad promedio de nuestros clientes es 34.72 años."

Ese 0.72 sugiere una precisión quirúrgica. Pero si la desviación estándar es de 12 años, los decimales son ruido puro. Decir "unos 35 años" es más honesto — y más útil.

Huff lo lleva al extremo con Karl Marx, que en *El Capital* calculó la tasa de plusvalía con fracciones de hora ("trabajo necesario = 3 horas y 10/33"). El cálculo partía de supuestos como "asumimos un desperdicio del 6 %" y "la materia prima cuesta, en números redondos, £342". Marx empieza con aproximaciones gruesas y termina con fracciones de una precisión absurda. La precisión es cosmética: la fachada de exactitud esconde que los datos de entrada eran estimaciones gruesas.

---

## El tamaño de muestra omitido

"¡El 100 % de nuestros usuarios prefiere la nueva interfaz!"

¿Sobre cuántos usuarios? ¿5? ¿5000? La diferencia importa. Y lo sabés.

Huff cuenta un caso real: el Departamento de Trabajo de EE.UU. publicó que "el 4.9 % de las ofertas de empleo doméstico por horas en Washington D.C. durante cierto mes eran de $18 por semana". Un porcentaje con decimal y todo. ¿La base? **Dos casos** de un total de 41 ofertas. El 4.9 % de 41 es 2. Pero expresado como porcentaje con decimal suena a estudio serio.

---

## El rango omitido: las normas Gesell

Durante décadas, millones de padres consultaron las "normas Gesell" para ver si su bebé se desarrollaba bien: "un niño aprende a sentarse a los X meses". Si tu hijo no se sentaba para esa edad, entrabas en pánico: ¿estará retrasado?

Lo que las tablas populares omitían era el **rango normal**. La edad "promedio" para sentarse es un punto en una distribución. La mitad de los niños lo hace antes, la otra mitad después. Un bebé que se sienta un mes después está perfectamente dentro del rango normal. Pero la tabla — al dar solo el promedio — convertía una variación inofensiva en una fuente de angustia parental.

---

## Porcentajes que cambian de base a media oración

El *New York Times* publicó: "La depresión recibió un golpe. Plomeros, yeseros y carpinteros recibieron un aumento salarial del 5 %. Esto les devuelve una cuarta parte del recorte del 20 % que sufrieron el invierno pasado."

Parece razonable. Pero la matemática no cierra:
- Salario original: $1.00/hora
- Recorte del 20 %: baja a $0.80
- Aumento del 5 % sobre los nuevos $0.80: sube a $0.84
- La pérdida neta sigue siendo de $0.16, o sea **16 %** del original
- El aumento solo recuperó **un quinto** del recorte, no un cuarto

El truco: el recorte del 20 % se calculó sobre la base original; el aumento del 5 % se calculó sobre la base reducida. Cambiaron la base a mitad del argumento.

> **Regla:** para compensar un recorte del 50 % necesitás un aumento del 100 %. Las bases importan.

---

## Tabla resumen: lo que falta y cómo preguntarlo

| Lo que falta | Señal de alerta | Pregunta que hacer |
|---|---|---|
| Tamaño de muestra | Porcentajes con decimales, conclusiones tajantes | ¿Sobre cuántos casos? |
| Dispersión | Solo reportan la media | ¿Desviación estándar? ¿Rango? |
| Base del porcentaje | "Subió 200 %" | ¿De cuánto a cuánto? |
| Rango | "El valor normal es X" | ¿Entre qué valores se considera normal? |
| Nivel de significancia | "La vacuna fue 100 % efectiva" | ¿Cuál es el margen de error? ¿Era suficiente la muestra? |

---

> **En criollo:** las cifras que faltan son la herramienta del que quiere impresionar sin mentir. El analista no pregunta solo "¿es cierto?" — pregunta "¿qué no me están diciendo?". Porque lo que falta suele ser la diferencia entre una estadística que informa y una que manipula.

---
⬅ [Anterior: 3.2 El promedio bien elegido](02-el-promedio-bien-elegido.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.4 Mucho ruido y pocas nueces](04-mucho-ruido-y-pocas-nueces.md)

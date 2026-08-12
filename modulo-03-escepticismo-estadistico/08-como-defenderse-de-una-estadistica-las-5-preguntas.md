# 3.8: Cómo defenderse de una estadística — las 5 preguntas

Huff cierra su libro con una herramienta simple y devastadora: cinco preguntas. No necesitás ser estadístico para hacerlas. Solo necesitás escepticismo, sentido común y la voluntad de no tragar entero. Frente a cualquier estadística — ya sea un titular de diario, un gráfico corporativo, una afirmación política o tu propio análisis antes de entregarlo — hacete estas cinco preguntas en orden. Si alguna falla, la estadística es sospechosa. Si fallan dos, es basura.

```mermaid
flowchart TD
    EST["📰 Leés una estadística<br/>en un artículo o reporte"] --> Q1{"1️⃣ ¿Quién lo dice?<br/>¿Tiene sesgo? ¿Gana algo<br/>con que creas esto?"}
    Q1 -->|"sesgo evidente"| DESC1["🗑️ Descartar<br/>fuente no confiable"]
    Q1 -->|"parece neutral"| Q2{"2️⃣ ¿Cómo lo sabe?<br/>¿Método sólido? ¿Muestra<br/>representativa?"}
    Q2 -->|"método dudoso"| DESC2["🗑️ Descartar<br/>datos no confiables"]
    Q2 -->|"método sólido"| Q3{"3️⃣ ¿Qué falta?<br/>¿La cifra está en contexto?<br/>¿Falta el N, la dispersión?"}
    Q3 -->|"falta información clave"| PREC1["⚠️ Precaución<br/>no decidas sin los datos faltantes"]
    Q3 -->|"información completa"| Q4{"4️⃣ ¿Cambió el tema?<br/>¿La conclusión va más allá<br/>de lo que midieron?"}
    Q4 -->|"cambió el tema"| DESC3["🗑️ Descartar<br/>conclusión no respaldada"]
    Q4 -->|"no cambió"| Q5{"5️⃣ ¿Tiene sentido?<br/>¿Pasa la prueba<br/>del sentido común?"}
    Q5 -->|"no"| PREC2["⚠️ Precaución<br/>investigar más"]
    Q5 -->|"sí"| USA["✅ Podés usar esta estadística<br/>como insumo para decidir"]
```

> ⬅ [Anterior: 3.7 Cómo "estadisticular"](07-como-estadisticular.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.9 Práctica — cazadores de malas estadísticas](09-practica-cazadores-de-malas-estadisticas.md)

---

## Pregunta 1: ¿Quién lo dice? (*Who says so?*)

Toda estadística tiene un autor. Y el autor rara vez es neutral.

### Qué buscar

- **¿Quién pagó el estudio?** Un estudio sobre los beneficios del vino financiado por la industria vitivinícola no es necesariamente falso, pero exige un nivel de escrutinio más alto.
- **¿Qué gana la fuente si el número sale de cierta manera?** El agente inmobiliario que te dice que el ingreso promedio del barrio es \$15,000 tiene un interés directo en que compres.
- **¿La fuente tiene reputación de rigurosidad?** No es lo mismo la Oficina del Censo que una encuesta de Twitter.
- **¿Hay un sesgo institucional?** Un sindicato y una patronal pueden publicar estadísticas "correctas" sobre el mismo tema que no se parecen en nada. No es que uno mienta — es que eligieron distintos promedios, distintos períodos, distintas definiciones.

### Ejemplo

> "El consumo de cigarrillos no está relacionado con el cáncer de pulmón, según un estudio de..." — ¿quién pagó el estudio? En los años 50 y 60, la industria tabacalera financió investigaciones que convenientemente "no encontraban" la relación. El conflicto de intereses no invalida automáticamente el estudio, pero te obliga a mirar la letra chica.

---

## Pregunta 2: ¿Cómo lo sabe? (*How does he know?*)

Esta pregunta va al método. Una afirmación estadística es tan buena como el procedimiento que la generó. Si el método es opaco, incompleto o claramente sesgado, la conclusión no vale nada aunque los números sean correctos.

### Qué examinar

- **¿Cómo se recolectaron los datos?** ¿Encuesta telefónica? ¿Cuestionario online? ¿Datos administrativos? ¿Registros de un CRM? Cada método tiene sus sesgos.
- **¿La muestra es representativa?** ¿Quién quedó afuera? ¿Cuál fue la tasa de respuesta? ¿Se usó muestreo aleatorio o fue por conveniencia?
- **¿El tamaño de muestra es adecuado?** 12 personas no prueban nada sobre caries. 2.4 millones no salvaron al *Literary Digest* si todas eran de la misma clase social.
- **¿Las preguntas de la encuesta son neutrales?** "¿Apoya usted la iniciativa para proteger a los niños?" no es lo mismo que "¿Apoya usted el aumento de impuestos?". Las dos pueden referirse a la misma ley.
- **¿Quién hizo las entrevistas?** Recordá el caso de los entrevistadores blancos vs. negros: la identidad del entrevistador cambió las respuestas en hasta 40 puntos porcentuales.

### Ejemplo

> "El 73 % de los empleados está satisfecho con su salario." ¿Cómo se midió? Si la encuesta la hizo Recursos Humanos por correo electrónico, con el nombre del empleado visible y el gerente en copia, el 73 % probablemente significa "el 73 % tiene miedo de quejarse".

---

## Pregunta 3: ¿Qué falta? (*What's missing?*)

Es la pregunta más poderosa de las cinco, y la que cubre el mayor terreno. La mayoría de las estadísticas engañosas no mienten directamente — simplemente **omiten** el contexto que cambiaría tu interpretación.

### Lista de verificación

- **¿Falta la medida de dispersión?** Una media sin desviación estándar es una cáscara vacía.
- **¿Falta la mediana?** En ingresos, precios, tiempos de respuesta o cualquier variable asimétrica, la media sola es engañosa.
- **¿Falta la base del porcentaje?** "Aumentó 50 %" — ¿de cuánto a cuánto?
- **¿Falta el tamaño de muestra?** "El 100 % de los encuestados..." — ¿cuántos eran?
- **¿Falta el margen de error?** Dos números que difieren en 2 puntos con un margen de error de ±5 no son distintos.
- **¿Falta ajustar por inflación?** ¿Los dólares son nominales o reales?
- **¿Falta ajustar por población o tamaño?** Números absolutos vs. tasas.
- **¿Falta el rango?** El "valor normal" sin el rango normal es una fuente de ansiedad innecesaria.
- **¿Faltan los casos excluidos?** Los pacientes que murieron, los clientes que se fueron, los aviones que no volvieron — si los datos que faltan no son aleatorios, la conclusión está viciada.

### Ejemplo

> "Nuestra empresa creció un 20 % este año." ¿20 % en qué? ¿Ingresos? ¿Ganancias? ¿Clientes? ¿Empleados? ¿Y el año pasado había caído un 30 %? Porque si arrancaste en 100, caíste a 70, y ahora subiste a 84, técnicamente "creciste 20 % este año". Y sin embargo estás 16 % abajo del punto de partida.

---

## Pregunta 4: ¿Cambiaron de tema? (*Did somebody change the subject?*)

Esta pregunta atrapa a la **cifra semiadjunta** y al **post hoc**. El dato es real, lo que "prueba" es otra cosa.

### Señales

- **El dato y la conclusión no tienen relación lógica.** "Mata 31,108 gérmenes en un tubo de ensayo" → "Cura el resfriado". No hay conexión.
- **La conclusión va mucho más lejos que los datos.** "Los fumadores sacan peores notas" → "Fumar te hace más tonto". Los datos solo muestran correlación.
- **Se usó un indicador que no mide lo que dice medir.** "La escuela es excelente porque sus alumnos tienen altos puntajes en los tests de ingreso" — justamente, los seleccionaron por sus altos puntajes. Es como premiar al equipo de básquet por "producir" jugadores altos.
- **Se pasó de un dato agregado a una conclusión individual.** "La economía creció 3 %" → "A vos te está yendo mejor". La falacia ecológica: lo que vale para el promedio no vale para cada individuo.

### Ejemplo

> "El 70 % de los productos tuvo menos ventas este mes, pero el 80 % de los ingresos vino de productos con más ventas." Ambos datos pueden ser ciertos simultáneamente si los productos que bajaron son los de bajo volumen y los que subieron son los más vendidos. Dos conclusiones opuestas sobre la misma realidad. Las dos "correctas" según qué unidad de análisis elijas. Wheelan lo explica con el ejemplo de los políticos debatiendo sobre educación: uno habla de escuelas, el otro de estudiantes. Cambiaron de tema sin que te dieras cuenta.

---

## Pregunta 5: ¿Tiene sentido? (*Does it make sense?*)

La prueba de la realidad. Después de todo el análisis estadístico, confrontá el número con lo que sabés del mundo.

### Cómo aplicarla

- **¿Es plausible?** Si un número contradice todo lo que sabés por experiencia, puede que estés ante un descubrimiento revolucionario... o ante una estadística mal hecha. La mayoría de las veces es lo segundo.
- **¿Sobrevive a una verificación rápida?** Si una encuesta dice que el 90 % de la gente lava los platos inmediatamente después de comer, preguntate qué dirían tus amigos. ¿Conocés a alguien así?
- **¿Pasó el filtro del "olfato"?** Wheelan habla de la "prueba de la realidad" (*common sense check*): si algo suena demasiado bueno (o malo) para ser verdad, probablemente no lo es.
- **¿Las cifras son ridículas en el mundo real?** "Los precios bajaron entre un 14 % y un 220 %." (Ida Tarbell, *Historia de la Standard Oil*.) Un descuento del 220 % significaría que el vendedor te paga a vos por llevarte el producto. A menos que estemos en una liquidación sobrenatural, ese número no tiene sentido.

### El problema de la precisión que desafía el sentido común

Huff señala una trampa relacionada: los números redondos también pueden ser falsos. "Los números redondos siempre son falsos", citaba Samuel Johnson. Pero la precisión excesiva también lo es. Si alguien te dice que "el 34.72 % de los clientes prefiere el color azul", preguntate: ¿cómo midieron eso con tanta exactitud? ¿Qué encuesta de preferencias de color produce decimales confiables?

---

## Las 5 preguntas en acción

Veamos cómo aplicar las cinco preguntas juntas a un caso concreto.

### El caso: "El 73 % de los empleados apoya la nueva política de retorno a la oficina"

| # | Pregunta | Análisis |
|---|---|---|
| 1 | ¿Quién lo dice? | Recursos Humanos, por encargo de la gerencia. Tienen interés en mostrar apoyo. |
| 2 | ¿Cómo lo sabe? | Encuesta anónima online. Bien — pero la enviaron un viernes a las 5 PM. ¿Cuántos la vieron? |
| 3 | ¿Qué falta? | Tasa de respuesta: 18 %. El 82 % no contestó. ¿Los que no contestaron están de acuerdo, en desacuerdo o no les importa? No sabemos. El "73 %" es el 73 % del 18 % = 13 % del total de empleados. |
| 4 | ¿Cambiaron de tema? | La pregunta era "¿Preferís trabajar desde casa o en la oficina?" pero el comunicado habla de "apoyar la política". No es lo mismo preferir que apoyar. |
| 5 | ¿Tiene sentido? | En una empresa donde los empleados llevan 3 años remotos, con productividad récord, ¿el 73 % realmente quiere volver? Mi olfato dice que no. |

Resultado: el número es técnicamente correcto, pero la conclusión es basura. Sin mentir, sin falsear datos. Solo con omisiones estratégicas y un pequeño cambio de tema.

---

## Las 5 preguntas como hábito profesional

Huff no escribió estas preguntas solo para defenderse de estadísticas ajenas. También deberías aplicarlas a **tu propio trabajo** antes de entregarlo:

| Antes de publicar un análisis, preguntate... |
|---|
| 1. ¿Declaré claramente la fuente de los datos y sus limitaciones? |
| 2. ¿Documenté el método para que otro pueda replicarlo? |
| 3. ¿Incluí medidas de dispersión, tamaño de muestra y márgenes de error donde corresponde? |
| 4. ¿Mis conclusiones se siguen directamente de los datos, sin saltos lógicos? |
| 5. ¿Mis resultados tienen sentido confrontados con lo que sabemos del negocio? |

Si alguna de estas cinco preguntas te hace dudar, tu análisis no está listo para salir.

---

> **En criollo:** las cinco preguntas son tu chaleco antibalas. Frente a cualquier estadística — propia o ajena — parate, respirá y preguntá: ¿quién, cómo, qué falta, cambiaron de tema, tiene sentido? En ese orden. No necesitás un doctorado en estadística. Necesitás el coraje de preguntar lo que nadie está preguntando.

---
⬅ [Anterior: 3.7 Cómo "estadisticular"](07-como-estadisticular.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.9 Práctica — cazadores de malas estadísticas](09-practica-cazadores-de-malas-estadisticas.md)

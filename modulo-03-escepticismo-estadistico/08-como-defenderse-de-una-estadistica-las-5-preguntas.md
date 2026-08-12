# 3.8: Cómo defenderse de una estadística — las 5 preguntas

Frente a cualquier estadística, cinco preguntas simples y devastadoras. No necesitás ser estadístico para hacerlas. Solo necesitás escepticismo, sentido común y la voluntad de no tragar entero. Si alguna falla, la estadística es sospechosa. Si fallan dos, es basura.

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

- **¿Quién pagó el estudio?** Un estudio sobre los beneficios de la yerba mate financiado por la industria yerbatera no es necesariamente falso, pero exige un nivel de escrutinio más alto.
- **¿Qué gana la fuente si el número sale de cierta manera?** La agente inmobiliaria que te dice que el ingreso promedio del barrio es ₲ 28,000,000 tiene un interés directo en que compres.
- **¿La fuente tiene reputación de rigurosidad?** No es lo mismo el "Instituto Nacional de Estadística" que una encuesta de WhatsApp.
- **¿Hay un sesgo institucional?** Un sindicato y una cámara empresarial pueden publicar estadísticas "correctas" sobre el mismo tema que no se parecen en nada. No es que uno mienta — es que eligieron distintos promedios, distintos períodos, distintas definiciones.

### Ejemplo

> "El consumo de bebidas energizantes no está relacionado con trastornos del sueño, según un estudio de..." — ¿quién pagó el estudio? La "Asociación de Bebidas Refrescantes" financió investigaciones que convenientemente "no encontraban" la relación. El conflicto de intereses no invalida automáticamente el estudio, pero te obliga a mirar la letra chica.

---

## Pregunta 2: ¿Cómo lo sabe? (*How does he know?*)

Esta pregunta va al método. Una afirmación estadística es tan buena como el procedimiento que la generó. Si el método es opaco, incompleto o claramente sesgado, la conclusión no vale nada aunque los números sean correctos.

### Qué examinar

- **¿Cómo se recolectaron los datos?** ¿Encuesta telefónica? ¿Cuestionario online? ¿Datos administrativos? ¿Registros de un sistema de facturación? Cada método tiene sus sesgos.
- **¿La muestra es representativa?** ¿Quién quedó afuera? ¿Cuál fue la tasa de respuesta? ¿Se usó muestreo aleatorio o fue por conveniencia?
- **¿El tamaño de muestra es adecuado?** 12 personas no prueban nada sobre caries. 3,000 llamadas a teléfonos fijos no salvan una encuesta electoral si todos los jóvenes usan celular.
- **¿Las preguntas de la encuesta son neutrales?** "¿Apoya usted el programa de protección de la niñez?" no es lo mismo que "¿Apoya usted el aumento del IVA?". Las dos pueden referirse a la misma ley.
- **¿Quién hizo las entrevistas?** Recordá el caso de los encuestadores formales vs. informales: la apariencia del entrevistador cambió las respuestas en hasta 22 puntos porcentuales (Sección 3.1).

### Ejemplo

> "El 68 % de los empleados está satisfecho con su carga horaria." ¿Cómo se midió? Si la encuesta la hizo el Departamento de Personal por correo electrónico, con el nombre del empleado visible y el jefe en copia, el 68 % probablemente significa "el 68 % tiene miedo de quejarse".

---

## Pregunta 3: ¿Qué falta? (*What's missing?*)

Es la pregunta más poderosa de las cinco, y la que cubre el mayor terreno. La mayoría de las estadísticas engañosas no mienten directamente — simplemente **omiten** el contexto que cambiaría tu interpretación.

### Lista de verificación

- **¿Falta la medida de dispersión?** Una media sin desviación estándar es una cáscara vacía.
- **¿Falta la mediana?** En ingresos, precios, tiempos de respuesta o cualquier variable asimétrica, la media sola es engañosa.
- **¿Falta la base del porcentaje?** "Aumentó 60 %" — ¿de cuánto a cuánto?
- **¿Falta el tamaño de muestra?** "El 100 % de los encuestados..." — ¿cuántos eran?
- **¿Falta el margen de error?** Dos números que difieren en 3 puntos con un margen de error de ±6 no son distintos.
- **¿Falta ajustar por inflación?** ¿Los guaríes son nominales o reales?
- **¿Falta ajustar por población o tamaño?** Números absolutos vs. tasas.
- **¿Falta el rango?** El "valor normal" sin el rango normal es una fuente de ansiedad innecesaria.
- **¿Faltan los casos excluidos?** Los pacientes que murieron, los clientes que se fueron, los estudiantes que desertaron — si los datos que faltan no son aleatorios, la conclusión está viciada.

### Ejemplo

> "Nuestra empresa creció un 30 % este año." ¿30 % en qué? ¿Ingresos? ¿Ganancias? ¿Clientes? ¿Empleados? ¿Y el año pasado había caído un 40 %? Porque si arrancaste en 100, caíste a 60, y ahora subiste a 78, técnicamente "creciste 30 % este año". Y sin embargo estás 22 % abajo del punto de partida.

---

## Pregunta 4: ¿Cambiaron de tema? (*Did somebody change the subject?*)

Esta pregunta atrapa a la **cifra semiadjunta** y al **post hoc**. El dato es real, lo que "prueba" es otra cosa.

### Señales

- **El dato y la conclusión no tienen relación lógica.** "Elimina 47,520 bacterias en placa de Petri" → "Protege a tu familia de intoxicaciones". No hay conexión.
- **La conclusión va mucho más lejos que los datos.** "Los consumidores de energizantes sacan peores notas" → "Las bebidas energizantes te hacen menos inteligente". Los datos solo muestran correlación.
- **Se usó un indicador que no mide lo que dice medir.** "El colegio es excelente porque sus alumnos tienen altos puntajes en el examen de ingreso" — justamente, los seleccionaron por sus altos puntajes. Es como premiar a la selección de básquet por "producir" jugadores altos.
- **Se pasó de un dato agregado a una conclusión individual.** "La economía creció 4 %" → "A vos te está yendo mejor". La falacia ecológica: lo que vale para el promedio no vale para cada individuo.

### Ejemplo

> "El 60 % de los productos tuvo menos ventas este mes, pero el 75 % de los ingresos vino de productos con más ventas." Ambos datos pueden ser ciertos simultáneamente si los productos que bajaron son los de bajo volumen y los que subieron son los más vendidos. Dos conclusiones opuestas sobre la misma realidad. Las dos "correctas" según qué unidad de análisis elijas: uno habla de cantidad de productos, el otro de ingresos. Cambiaron de tema sin que te dieras cuenta.

---

## Pregunta 5: ¿Tiene sentido? (*Does it make sense?*)

La prueba de la realidad. Después de todo el análisis estadístico, confrontá el número con lo que sabés del mundo.

### Cómo aplicarla

- **¿Es plausible?** Si un número contradice todo lo que sabés por experiencia, puede que estés ante un descubrimiento revolucionario... o ante una estadística mal hecha. La mayoría de las veces es lo segundo.
- **¿Sobrevive a una verificación rápida?** Si una encuesta dice que el 95 % de la gente ordena su escritorio todos los días, preguntate qué dirían tus compañeros de trabajo. ¿Conocés a alguien así?
- **¿Pasó el filtro del "olfato"?** La "prueba de la realidad" (*common sense check*): si algo suena demasiado bueno (o malo) para ser verdad, probablemente no lo es.
- **¿Las cifras son ridículas en el mundo real?** "Los precios bajaron entre un 10 % y un 190 %." (Informe de la "Cámara de Comercio Regional" sobre cierta cadena de supermercados.) Un descuento del 190 % significaría que el vendedor te paga a vos por llevarte el producto. A menos que estemos en una liquidación sobrenatural, ese número no tiene sentido.

### El problema de la precisión que desafía el sentido común

Una trampa relacionada: los números redondos también pueden ser falsos. Pero la precisión excesiva también lo es. Si alguien te dice que "el 37.81 % de los clientes prefiere el color verde", preguntate: ¿cómo midieron eso con tanta exactitud? ¿Qué encuesta de preferencias de color produce decimales confiables?

---

## Las 5 preguntas en acción

Veamos cómo aplicar las cinco preguntas juntas a un caso concreto.

### El caso: "El 71 % de los empleados apoya la nueva política de trabajo híbrido en TechNova"

| # | Pregunta | Análisis |
|---|---|---|
| 1 | ¿Quién lo dice? | La Gerencia de Talento Humano, por encargo de la dirección. Tienen interés en mostrar consenso. |
| 2 | ¿Cómo lo sabe? | Encuesta anónima por la plataforma interna. Bien — pero la enviaron un viernes a las 6 PM. ¿Cuántos la vieron? |
| 3 | ¿Qué falta? | Tasa de respuesta: 14 %. El 86 % no contestó. ¿Los que no contestaron apoyan, rechazan o les da igual? No sabemos. El "71 %" es el 71 % del 14 % = 10 % del total de empleados. |
| 4 | ¿Cambiaron de tema? | La pregunta era "¿Preferís trabajar desde casa, en la oficina o una combinación?" pero el comunicado habla de "apoyar la política de trabajo híbrido". No es lo mismo preferir flexibilidad que apoyar una política específica. |
| 5 | ¿Tiene sentido? | En una empresa donde la productividad subió durante el trabajo remoto, con empleados que ahorran 2 horas diarias de traslado, ¿el 71 % realmente quiere una política que los obligue a ir ciertos días? Mi olfato dice que no. |

Resultado: el número es técnicamente correcto, pero la conclusión es basura. Sin mentir, sin falsear datos. Solo con omisiones estratégicas y un pequeño cambio de tema.

---

## Las 5 preguntas como hábito profesional

Estas cinco preguntas no son solo para defenderte de estadísticas ajenas. También deberías aplicarlas a **tu propio trabajo** antes de entregarlo:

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

# 7.6: Evaluación de programas e inferencia causal

Hasta ahora, todas las técnicas que vimos asumen que podés **experimentar**: tomás un grupo de personas, las dividís al azar, a unas les das el tratamiento y a otras no, y medís la diferencia.

¿Pero qué pasa cuando **no podés experimentar**? ¿Cuando la decisión ya fue tomada, el programa ya fue implementado, o simplemente no es ético ni práctico asignar gente al azar?

- ¿Ir a una universidad prestigiosa **causa** un mayor salario, o los que entran ya eran más capaces y habrían ganado más igual?
- ¿Un programa de capacitación laboral **causa** que los participantes consigan empleo, o los que se anotan ya estaban más motivados y lo habrían conseguido solos?
- ¿Una campaña de marketing **causó** el aumento de ventas, o las ventas ya venían subiendo?

Estas preguntas son el dominio de la **inferencia causal**: determinar si X causa Y, no solo si X está asociado con Y.

> ⬅ [Anterior: 7.5 A/B testing — experimentación controlada](05-ab-testing-experimentacion-controlada.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.7 Práctica — pruebas de hipótesis en Python](07-practica-pruebas-hipotesis-python.md)

---

## Correlación no es causalidad

Esto ya lo sabés del Módulo 3 (escepticismo estadístico) y lo vas a profundizar en el Módulo 8 (correlación y regresión). Pero vale la pena repetirlo porque es **el error más común** en el análisis de datos:

> Ver que dos cosas se mueven juntas no significa que una cause la otra.

Ejemplos clásicos:
- Las ventas de helado y los ahogamientos suben juntos en verano. ¿El helado causa ahogamientos? No: el calor causa ambos.
- Los países que consumen más chocolate ganan más premios Nobel. ¿El chocolate te hace más inteligente? No: los países ricos consumen más chocolate **y** invierten más en ciencia.
- Los bomberos que atienden incendios más grandes sufren más heridas. ¿Atender incendios grandes causa heridas? Sí, pero la correlación sola no prueba causalidad; podría haber otros factores (falta de equipo, entrenamiento).

---

## El problema fundamental de la inferencia causal

El desafío central se llama el **problema del contrafactual**. Para saber si un programa causó un efecto, necesitarías comparar:

- **Resultado con el programa** (lo que observaste)
  vs.
- **Resultado sin el programa** (lo que **habría pasado**)

Pero **nunca podés observar ambos para la misma persona**. Una persona fue a la universidad o no fue. Recibió el tratamiento o no lo recibió. No podés ver su vida en ambos universos paralelos.

Este es el **problema fundamental de la inferencia causal** (Holland, 1986). Toda la metodología de evaluación de programas es un intento de **estimar el contrafactual** de la manera más creíble posible.

---

## ¿Ir a Harvard cambia tu vida? — Wheelan y el desafío del contrafactual

Wheelan cuenta una anécdota reveladora. Alan Krueger y Stacy Berg Dale investigaron si asistir a una universidad de élite (como Harvard, Yale, Princeton) causa mayores ingresos a lo largo de la vida.

La respuesta naïve: los graduados de Harvard ganan en promedio 30-40% más que los graduados de universidades menos selectivas. Conclusión fácil: Harvard "te hace" ganar más.

Pero Dale y Krueger notaron algo: los estudiantes que **fueron admitidos** en universidades de élite pero **eligieron no asistir** (y fueron a una universidad menos prestigiosa) ganaban, veinte años después, **lo mismo** que los que sí asistieron a Harvard.

¿Qué significa esto? Que Harvard no **causa** mayores ingresos. El estudiante que es admitido en Harvard ya tiene características (inteligencia, disciplina, ambición, contactos familiares) que lo habrían llevado a ganar bien **sin importar a qué universidad fuera**. La universidad de élite es un **marcador**, no una **causa**.

Este es un ejemplo perfecto de **sesgo de selección**: los que van a Harvard son sistemáticamente distintos de los que no van. Comparar sus ingresos sin ajustar por esas diferencias previas atribuye a Harvard un mérito que no le corresponde.

---

## El estándar de oro: experimentos aleatorizados

El experimento controlado aleatorizado (*Randomized Controlled Trial*, RCT) resuelve el problema del contrafactual de un plumazo:

1. Tomás un grupo de personas elegibles.
2. Las dividís **al azar** en tratamiento y control.
3. Como la asignación es aleatoria, **ambos grupos son estadísticamente idénticos en todo** (características observables y no observables).
4. Cualquier diferencia en el resultado **solo puede atribuirse al tratamiento**.

El grupo de control **es** el contrafactual. No necesitás estimarlo: lo mediste.

Pero en el mundo real, los RCTs son caros, llevan tiempo, pueden ser poco éticos (no podés negarle educación a un niño para tener un grupo de control) y a veces simplemente no son viables (no podés aleatorizar quién va a Harvard).

---

## Métodos cuasi-experimentales: cuando no podés aleatorizar

Cuando no podés hacer un experimento, necesitás métodos que se aproximen. No son tan sólidos como un RCT, pero son mucho mejores que simplemente comparar promedios crudos.

### Método 1: Diferencias en diferencias (DiD)

**Diferencias en diferencias** compara el cambio en el grupo tratado con el cambio en un grupo de control no tratado, antes y después de la intervención.

```
Efecto = (Y_tratado_despues − Y_tratado_antes) − (Y_control_despues − Y_control_antes)
```

**Ejemplo.** Una provincia implementa un programa de capacitación laboral. Comparás el empleo en esa provincia antes y después del programa. Pero el empleo puede haber cambiado por la economía general, no por el programa. Entonces tomás una provincia vecina **similar** que **no** implementó el programa y medís su cambio en el mismo período:

| | Antes del programa | Después del programa | Cambio |
|---|---|---|---|
| Provincia con programa | 62% empleo | 68% empleo | **+6 pp** |
| Provincia sin programa (control) | 60% empleo | 63% empleo | **+3 pp** |
| **Diferencia en diferencias** | | | **+3 pp** |

La economía mejoró 3 pp para todos. El programa aportó 3 pp **adicionales**. Esa es tu estimación del efecto causal del programa.

**Supuesto clave de DiD: tendencias paralelas.** Asume que, sin el programa, ambos grupos habrían evolucionado igual. Si la provincia tratada ya venía mejorando más rápido que la de control antes del programa, el método sobreestima el efecto.

> **Contraejemplo — cuando las tendencias no son paralelas:** supongamos que revisás los datos de empleo de ambas provincias en los dos años **anteriores** al programa: la provincia que después recibió el programa venía creciendo 4 pp por año (una industria local en expansión), mientras que la de control crecía solo 1 pp por año. Si aplicás DiD igual, el cálculo de "+3 pp" de la tabla anterior te haría pensar que el programa funcionó. Pero esa provincia ya venía creciendo más rápido **antes** de que existiera el programa — la diferencia observada después bien podría ser la misma tendencia previa continuando, no un efecto causal del programa. Por eso, antes de confiar en un DiD, siempre graficá la evolución de ambos grupos en el período **previo** a la intervención: si las líneas no eran razonablemente paralelas antes, el método pierde credibilidad y necesitás buscar un grupo de control mejor o un método distinto (por ejemplo, variables instrumentales).

---

### Método 2: Variables instrumentales (VI)

Una **variable instrumental** es una variable que afecta si recibís el tratamiento pero **no** afecta directamente el resultado. Es como un experimento natural.

**Ejemplo clásico: servicio militar y salarios (Angrist, 1990).**

Pregunta: ¿el servicio militar reduce los ingresos futuros?
Problema: los que van al ejército son distintos de los que no van (más jóvenes, menos educados, etc.).

Solución de Angrist: usó el **número de lotería del servicio militar obligatorio** (draft lottery) durante la guerra de Vietnam. Los hombres con números bajos eran reclutados; los de números altos, no. El número de lotería:

- **Afecta** si fuiste reclutado (variable endógena).
- **No afecta** tus ingresos directamente excepto a través del reclutamiento.
- Fue asignado **al azar**.

Resultado: el servicio militar **causó** una reducción de aproximadamente 15% en los ingresos a largo plazo para los hombres blancos.

**¿Cómo encontrar una variable instrumental en tu negocio?** Buscá algo que determine quién recibe el "tratamiento" pero que sea esencialmente aleatorio con respecto al resultado. Ejemplos:

- Umbrales de aprobación de crédito (489 puntos de crédito vs. 491 puntos — esencialmente iguales pero uno recibe el préstamo y otro no).
- Disponibilidad geográfica de un servicio (vivir cerca o lejos de una sucursal).
- Aleatoriedad climática que afecta la operación pero no las preferencias del cliente.

---

### Método 3: Regresión discontinua (RDD)

Cuando la asignación al tratamiento depende de **cruzar un umbral** y comparás a los que están justo arriba con los que están justo abajo del umbral.

**Ejemplo.** Una beca escolar se otorga a estudiantes con promedio ≥ 85. Comparás a los que sacaron 84.9 (no becados) con los que sacaron 85.1 (becados). Estos dos grupos son prácticamente idénticos —la diferencia de 0.2 puntos es aleatoria. Cualquier diferencia en sus resultados universitarios puede atribuirse a la beca.

---

## El contrafactual en el día a día del analista

No hace falta ser economista para pensar causalmente. Como analista de datos, cada vez que alguien te pida "medir el impacto de X", preguntate:

1. **¿Hay un grupo de control?** Si no: ¿podemos construir uno creíble?
2. **¿Quiénes reciben el tratamiento?** ¿Se autoseleccionan? ¿Hay un criterio claro?
3. **¿Qué habría pasado sin el tratamiento?** Esa es la pregunta imposible, pero tenés que aproximar una respuesta.
4. **¿Hay variables de confusión?** ¿Algo que afecta tanto a quién recibe el tratamiento como al resultado?

**Ejemplo cotidiano.** La empresa lanzó un programa de fidelización hace 6 meses. El CEO quiere saber si funcionó. Los clientes que se anotaron compran más. Pero... ¿compran más **por el programa** o los que más compraban **fueron los que se anotaron**? Diferencia crucial.

**¿Qué podés hacer como analista?**
- Comparar el cambio en el gasto **antes y después** de anotarse vs. el cambio en el mismo período de clientes similares que no se anotaron (DiD).
- Buscar clientes que se anotaron en meses distintos: ¿el aumento del gasto coincide con la fecha de inscripción en cada caso?
- Si podés, proponé un piloto aleatorizado: a un subconjunto de clientes invitarlos al programa; al resto, no.

---

## Un mapa mental: ¿cómo ataco una pregunta causal?

```
¿Puedo hacer un experimento aleatorizado?
├── SÍ → Hacelo. Es el estándar de oro.
└── NO → ¿Hay un experimento natural?
         ├── SÍ → ¿Hay un umbral? → Regresión discontinua (RDD)
         │       ¿Hay una variable que afecta el tratamiento pero no el resultado? → Variables instrumentales (VI)
         └── NO → ¿Tengo datos antes/después con grupo de control?
                  ├── SÍ → Diferencias en diferencias (DiD)
                  └── NO → ¿Puedo construir un grupo de control creíble por matching?
                           ├── SÍ → Propensity score matching (fuera del alcance de este módulo)
                           └── NO → Reportá correlación con todas las advertencias del caso.
                                    No digas "X causa Y" si no podés defenderlo.
```

---

## Resumen

La inferencia causal es una de las habilidades más difíciles y más valiosas del analista. Requiere humildad intelectual: aceptar que la mayoría de las veces **no podemos probar causalidad** de forma definitiva, pero sí podemos acercarnos con métodos rigurosos y sobre todo con pensamiento claro sobre los mecanismos en juego.

Recordá las palabras de Wheelan:

> *"La diferencia entre correlación y causalidad no es solo un tecnicismo estadístico. Es una de las distinciones más importantes en la vida."*

---

En la próxima sección ponemos todo esto en práctica con **Python**: pruebas t, ANOVA, chi-cuadrado, test A/B simulado y cálculo de tamaño de muestra.

---
⬅ [Anterior: 7.5 A/B testing — experimentación controlada](05-ab-testing-experimentacion-controlada.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.7 Práctica — pruebas de hipótesis en Python](07-practica-pruebas-hipotesis-python.md)


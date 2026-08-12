# 3.7: Cómo "estadisticular"

Huff inventó el verbo *statisticulate* (que podemos traducir como **estadisticular**) para describir el arte de engañar con estadísticas. No es simplemente mentir — es usar datos reales y métodos que parecen legítimos para construir una mentira. Esta sección cataloga las técnicas más comunes del estadisticulador, para que puedas reconocerlas cuando te las cruces.

> ⬅ [Anterior: 3.6 La cifra semiadjunta y la falacia post hoc](06-la-cifra-semiadjunta-y-la-falacia-post-hoc.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.8 Cómo defenderse de una estadística — las 5 preguntas](08-como-defenderse-de-una-estadistica-las-5-preguntas.md)

---

## Técnica 1: Elegir la medida que favorece tu caso

Ya lo viste en la Sección 3.2, pero es el punto de partida de todo estadisticulador. Ante un mismo conjunto de datos, podés elegir:

- **Media** si los valores extremos te inflan el número hacia donde querés (ej: ingresos, para mostrar prosperidad).
- **Mediana** si los extremos te conviene ignorarlos (ej: "el recorte impositivo promedio fue de \$1,083" vs. la mediana de menos de \$100).
- **Moda** si querés decir que lo más frecuente es lo tuyo (ej: "la marca más elegida por los médicos").

O podés cambiar la **base de cálculo** a mitad de camino. La ganancia de una empresa puede expresarse como:

| Expresada como... | Suena... |
|---|---|
| 1 % de las ventas | "Apenas un centavo por dólar, pobrecitos" |
| 15 % de retorno sobre inversión | "Rentabilidad saludable" |
| Aumento del 40 % respecto al promedio 1935-39 | "¡Crecimiento explosivo!" |
| Caída del 60 % respecto al año pasado | "¡Desplome!" |

Misma empresa, misma realidad, cuatro narrativas distintas. Las cuatro "correctas".

---

## Técnica 2: Cambiar la definición a mitad del camino

Si la definición actual no te favorece, cambiá la definición. Wheelan documenta el caso de las escuelas de Houston bajo el superintendente Rod Paige (luego Secretario de Educación de Bush):

- Un alumno que abandonaba la escuela no era "desertor" — era "transferido a otra escuela", "regresó a su país de origen", o "se fue a estudiar para el GED".
- Con estas reclasificaciones, Houston reportó una **tasa de deserción del 1.5 %**. La investigación de *60 Minutes* encontró que la tasa real andaba entre el **25 % y el 50 %**.
- La estadística no era un error — era una definición creativa.

En tu trabajo como analista, cada vez que definas una métrica, preguntate: si alguien quisiera manipular esta métrica sin mejorar la realidad subyacente, ¿qué definición cambiaría? Blindá la definición contra eso.

---

## Técnica 3: Seleccionar los datos que confirman tu hipótesis

Esto es lo que en ciencia se llama **cherry-picking** (recolección selectiva). Huff lo describe como la técnica de la pasta dental: hacés muchas pruebas, descartás las que no funcionan y publicás solo las que sí.

En el mundo de los negocios y las noticias, toma formas más sutiles:

- **Elegir el período de comparación:** Wheelan cuenta que su profesor de estadística tenía "diapositivas republicanas" y "diapositivas demócratas" sobre el mismo gasto en defensa. Si arrancabas en 1981 (Reagan), el aumento era impresionante. Si arrancabas en 1977 (Carter), la tendencia alcista ya estaba en marcha y Reagan no era especial.

- **Elegir el punto de corte:** "La economía creció un 15 % desde que asumió el nuevo gobierno." ¿Y en los dos años anteriores? ¿Venía ya creciendo? ¿Se aceleró o desaceleró? Elegir el punto exacto donde arranca la comparación es la herramienta más poderosa del estadisticulador político.

- **Elegir qué variables incluir:** "Las acciones subieron un 8 % este año." ¿En dólares nominales? ¿Ajustadas por inflación? ¿Qué índice? ¿Incluyendo dividendos? Cada elección cambia el número.

---

## Técnica 4: Confundir correlación con causalidad a propósito

El estadisticulador sabe que correlación no implica causalidad. Pero también sabe que el público no.

> **Ejemplo de libro:** "Las ventas de helado aumentaron 30 %. Nuestra campaña de marketing fue un éxito." Fue el mes más caluroso en décadas. El clima causó el aumento. La campaña de marketing fue irrelevante. Pero la correlación (campaña → más ventas) ya quedó plantada en la mente del lector.

Variante más sutil: presentar dos curvas que suben juntas y **dejar que la audiencia saque sus propias conclusiones**. No hace falta decir "A causa B". Alcanza con mostrarlas juntas, en el mismo gráfico, con ejes convenientemente ajustados. El cerebro humano está cableado para ver causalidad donde hay mera coincidencia.

---

## Técnica 5: Extrapolar más allá de lo razonable

Si algo creció 10 % este año, ¿crecerá 10 % el año que viene? ¿Y dentro de 20 años? El estadisticulador dibuja la línea punteada hacia el futuro y la presenta como "proyección basada en datos". Pero la extrapolación supone que las condiciones se mantienen constantes, y casi nunca lo hacen.

Huff da el ejemplo de la lluvia y el maíz:

- Más lluvia → más maíz. Correlación positiva.
- ¿Muchísima más lluvia → muchísimo más maíz? No: eventualmente la lluvia excesiva arruina la cosecha. La correlación se vuelve negativa.

La relación no es lineal hasta el infinito. Pero la extrapolación lineal siempre lo asume.

---

## Técnica 6: Aprovechar los incentivos perversos

Wheelan dedica una sección entera a este fenómeno: cuando atás una decisión a una métrica, la gente optimiza **la métrica**, no necesariamente la realidad que la métrica intenta medir.

### Cirujanos cardíacos y mortalidad

El estado de Nueva York implementó "scorecards" públicos con la tasa de mortalidad de cada cirujano cardíaco. La intención era noble: transparencia para que los pacientes elijan mejor.

El resultado fue trágico: el 83 % de los cirujanos admitió que dejó de operar a los pacientes más graves para no "ensuciar" sus estadísticas. La métrica mejoró — menos muertes registradas — pero pacientes que podrían haberse beneficiado de la cirugía murieron sin recibirla. El "scorecard" mató gente.

### Escuelas y los tests estandarizados

Cuando las escuelas son evaluadas por los resultados en tests, la respuesta racional no siempre es "enseñar mejor". A veces es:
- Impedir que los peores alumnos lleguen al grado del examen (los hacen repetir noveno grado tres veces y después los promueven a undécimo, salteando el décimo donde está el test — caso real).
- Reclasificar a los desertores como "transferidos".
- Enseñar **para el test** en vez de enseñar la materia.

> **Ley de Goodhart:** "Cuando una medida se convierte en objetivo, deja de ser una buena medida."

---

## Técnica 7: El índice compuesto con pesos arbitrarios

Wheelan ilustra esto con el ranking de universidades de *U.S. News & World Report*. Dieciséis indicadores, cada uno con un peso. Pero:

- ¿Por qué "reputación académica" pesa más que ninguna otra cosa? ¿Y cómo se mide? Con encuestas a administradores de otras universidades y consejeros escolares.
- Malcolm Gladwell contó que un ex presidente de la Corte Suprema de Michigan mandó una encuesta a 100 abogados pidiéndoles que rankearan 10 facultades de derecho. Penn State quedó en la mitad. **Penn State no tenía facultad de derecho.**
- Un indicador es "recursos financieros por alumno". Las universidades que gastan más puntúan mejor... sin importar **en qué** gastan ni si lo gastan bien. La que gasta menos y cobra menos es penalizada.

El ranking se presenta como objetivo porque tiene números. Pero los pesos son **decisiones humanas** disfrazadas de precisión matemática. Cambiá los pesos y cambiás el ranking.

---

## Técnica 8: La precisión decimal como disfraz

"El ingreso promedio de la familia estadounidense es \$5,004." (Russell Sage Foundation, 1949)

¿Cómo llegaron a \$5,004? Dividieron el ingreso personal total de EE.UU. por 149 millones de habitantes → \$1,251 per cápita. Después multiplicaron por 4 ("familia de cuatro personas") → \$5,004.

Los problemas:
1. Usaron la **media**, no la mediana. En ingresos, la media siempre es mayor.
2. Asumieron que el ingreso familiar es **proporcional al tamaño de la familia**. Una familia de 4 no gana el doble que una de 2.
3. El resultado con decimales (\$5,004, no "\$5,000") sugiere una precisión que los datos de entrada no tienen. Es cosmética matemática.

---

## Técnica 9: Comparar sin ajustar

Es la trampa de las "manzanas con naranjas". Dos tipos principales:

### No ajustar por inflación

*Avatar* es "la película más taquillera de la historia" con \$2,900 millones. Pero ajustando por inflación, *Lo que el viento se llevó* (1939) recaudó el equivalente a \$3,700 millones en dólares actuales. Las entradas de 1939 costaban centavos.

En los rankings "reales" (ajustados), *Avatar* cae al puesto 14. *Shrek 2*, del puesto 5 al 31. Pero "Avatar rompe récord histórico" vende más entradas que "Avatar es la 14ª película más taquillera de todos los tiempos".

### No ajustar por población o tamaño

"California tiene más desempleados que Wyoming." Claro — California tiene 70 veces más habitantes. Lo relevante es la **tasa** de desempleo, no el número absoluto.

---

## Tabla: el kit del estadisticulador

| Técnica | Cómo funciona | Cómo detectarla |
|---|---|---|
| Elegir la medida conveniente | Media o mediana según convenga | Preguntá cuál se usó y por qué |
| Cambiar la definición | Reclasificar para que la métrica mejore | Auditá qué significan realmente las etiquetas |
| Cherry-picking | Elegir datos que confirman, descartar el resto | Preguntá qué período, qué variables y qué casos se excluyeron |
| Correlación = causalidad | Mostrar dos curvas juntas y sugerir | Preguntá por terceras variables y causalidad inversa |
| Extrapolar | Prolongar la tendencia lineal hasta el infinito | ¿Hay razones para creer que la tendencia continúa? |
| Incentivos perversos | La gente optimiza la métrica, no la realidad | ¿Qué haría yo si mi bono dependiera de esta métrica? |
| Pesos arbitrarios | Crear un índice donde los pesos son opiniones | ¿Quién decidió los pesos? ¿Qué pasa si los cambio? |
| Precisión cosmética | Decimales y fórmulas complejas para impresionar | ¿La precisión de salida es coherente con la de entrada? |
| No ajustar | Comparar dólares de 1950 con dólares de 2025 | ¿Nominal o real? ¿Absoluto o per cápita? ¿Tasa o total? |

---

> **En criollo:** *estadisticular* es mentir con la verdad. Es una forma de manipulación más peligrosa que la mentira directa porque es más difícil de detectar y de refutar. El analista que sabe estadística puede detectarla. El que no, la cita.

---
⬅ [Anterior: 3.6 La cifra semiadjunta y la falacia post hoc](06-la-cifra-semiadjunta-y-la-falacia-post-hoc.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.8 Cómo defenderse de una estadística — las 5 preguntas](08-como-defenderse-de-una-estadistica-las-5-preguntas.md)

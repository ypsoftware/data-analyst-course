# 2.7: Cómo las estadísticas descriptivas engañan

Las mismas herramientas que usás para entender datos pueden usarse para confundir. No hace falta mentir: alcanza con elegir la medida incorrecta, omitir información clave o presentar los datos de forma tendenciosa. Huff lo llamó "estadisticular" — mentir con estadística sin que te agarren.

Esta sección es un adelanto corto. Las trampas clásicas — muestras sesgadas, el promedio elegido a conveniencia, las cifras que faltan, el gráfico con el eje truncado, la precisión que disfraza la falta de exactitud, y las 5 preguntas de Huff para defenderte — las vas a ver **en profundidad y con muchos más casos** en el Módulo 3 (Escepticismo Estadístico), que es 100 % sobre esto. Acá solo dejamos dos trampas que no se repiten ahí, porque nacen específicamente de cómo resumís los datos con estadística descriptiva.

> ⬅ [Anterior: 2.6 Práctica — resúmenes estadísticos en Excel](06-practica-resumenes-estadisticos-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## El cambio de unidad de análisis

Dos afirmaciones contradictorias pueden ser simultáneamente verdaderas si cambiás la unidad de análisis sobre la que calculás tu resumen (media, porcentaje, etc.).

> **El ejemplo de las escuelas y los estudiantes (Wheelan, capítulo 3):**
> - Político A: "El 60 % de las **escuelas** del país empeoró sus resultados este año."
> - Político B: "El 80 % de los **estudiantes** del país mejoró sus notas este año."
>
> Ambos pueden tener razón. ¿Cómo? Si las escuelas que empeoraron son las más chicas (pocos alumnos) y las escuelas que mejoraron son las más grandes (muchos alumnos), el resultado se invierte según si contás escuelas o estudiantes. Ambos políticos dicen la verdad: uno usa los datos para alarmar, el otro para tranquilizar.

> **En negocio, igual de peligroso:**
> - Gerente de producto: "El 70 % de nuestros **productos** vendió menos este mes."
> - Gerente comercial: "El 80 % de nuestros **ingresos** vino de productos que aumentaron sus ventas este mes."
>
> Ambos ciertos. Los productos que vendieron menos eran los de menor ticket, los de nicho. Los productos estrella, que son pocos, empujaron el ingreso total hacia arriba. Contar productos da una historia; contar ingresos da la opuesta.

**Siempre preguntá cuál es la unidad de análisis** de un resumen estadístico (¿por escuela o por alumno? ¿por producto o por peso en ingresos?) y si cambiarla a otra unidad legítima contaría una historia distinta.

---

## Comparaciones sin ajustar (manzanas con naranjas)

### Inflación: el dólar de hoy no compra lo mismo que el dólar de ayer

> **La película más taquillera de la historia es Avatar (2009) con \$2,923 millones... o no.**
>
> Eso es en **dólares nominales**. Pero ajustado por inflación (dólares constantes), *Lo que el viento se llevó* (1939) recaudó el equivalente a más de \$3,700 millones en dólares de hoy. Comparar recaudaciones de 1939 y 2009 en dólares nominales es comparar peras con ladrillos.

> **En negocio:** si comparás ingresos de 2019 con ingresos de 2025 sin ajustar por inflación acumulada, una parte del "crecimiento" es solo ilusión monetaria. Siempre preguntá: ¿estos números están en **valores nominales** o en **valores reales** (ajustados por inflación)?

### Estacionalidad: diciembre no es como julio

> "Las ventas crecieron un 35 % en diciembre respecto a noviembre. ¡La nueva estrategia está funcionando!"
>
> ¿O es Navidad? Diciembre siempre vende más que noviembre en comercio minorista. La comparación correcta es **diciembre de este año contra diciembre del año anterior** (year-over-year). Si diciembre creció 2 % interanual, la nueva estrategia no movió la aguja.

| Comparación | Problema |
|---|---|
| Diciembre vs. Noviembre | Atribuye estacionalidad a performance |
| Q1 vs. Q4 (año fiscal) | Enero siempre es flojo después de las fiestas |
| Ventas de verano vs. invierno | Helados vs. chocolates calientes: productos distintos, temporadas distintas |
| Lunes vs. Sábado (ecommerce) | Días distintos, no estrategias distintas |

---

> **En criollo:** la estadística descriptiva no miente — la gente miente con estadística descriptiva. Tu trabajo como analista no termina cuando calculás el número correcto: empieza cuando revisás la unidad de análisis y el ajuste temporal antes de comparar nada. Para el catálogo completo de trampas — muestras sesgadas, promedios convenientes, cifras que faltan, gráficos engañosos y las 5 preguntas de Huff — segui al Módulo 3.

---
⬅ [Anterior: 2.6 Práctica — resúmenes estadísticos en Excel](06-practica-resumenes-estadisticos-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

# TEST — Módulo 7: Pruebas de hipótesis y experimentación

Elegí la mejor respuesta para cada pregunta. Solo una es correcta.

> ⬅ [Volver a 7.8 Práctica — pruebas en Excel](08-practica-pruebas-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

**1.** ¿Cuál de las siguientes describe correctamente la hipótesis nula (H₀) en una prueba de hipótesis?
A) La hipótesis que el investigador quiere demostrar.
B) La hipótesis de que existe una diferencia real entre los grupos.
C) La hipótesis de que el efecto observado se debe al azar, no a una diferencia real.
D) La hipótesis que se acepta cuando el p-valor es menor a 0.05.
> **Referencia:** Sección 7.1

**2.** Un analista obtiene un p-valor de 0.03 en una prueba con α = 0.05. ¿Cuál es la interpretación correcta?
A) La probabilidad de que H₀ sea verdadera es del 3%.
B) Si H₀ fuera verdadera, hay un 3% de probabilidad de obtener un resultado tan extremo como el observado.
C) La probabilidad de que H₁ sea verdadera es del 97%.
D) El tamaño del efecto es del 3%.
> **Referencia:** Sección 7.1

**3.** ¿Qué tipo de error se comete cuando se rechaza la hipótesis nula pero en realidad es verdadera?
A) Error tipo II.
B) Error de medición.
C) Falso negativo.
D) Error tipo I (falso positivo).
> **Referencia:** Sección 7.1

**4.** La potencia estadística de una prueba es:
A) La probabilidad de no rechazar H₀ cuando H₀ es verdadera.
B) La probabilidad de rechazar H₀ cuando H₀ es falsa (detectar un efecto real).
C) El complemento del nivel de significancia α.
D) La probabilidad de cometer un error tipo I.
> **Referencia:** Sección 7.1

**5.** En una prueba de permutación, ¿qué simulamos al mezclar aleatoriamente las etiquetas de grupo?
A) La distribución de los datos bajo la hipótesis alternativa (H₁).
B) La distribución del estadístico bajo la hipótesis nula (H₀).
C) La distribución normal de los residuos.
D) El intervalo de confianza del 95%.
> **Referencia:** Sección 7.2

**6.** ¿Cuál es la diferencia principal entre una prueba de permutación y bootstrap?
A) La permutación remuestrea con reemplazo; bootstrap, sin reemplazo.
B) Bootstrap estima la variabilidad de un estadístico; la permutación prueba una hipótesis simulando H₀.
C) Bootstrap solo funciona con muestras grandes; la permutación con cualquier tamaño.
D) Son exactamente lo mismo con distinto nombre.
> **Referencia:** Sección 7.2

**7.** ¿Cuándo se usa una prueba t para muestras pareadas en lugar de la independiente?
A) Cuando los dos grupos tienen tamaños de muestra muy distintos.
B) Cuando los datos no siguen una distribución normal.
C) Cuando cada observación en un grupo está naturalmente emparejada con una observación del otro (ej. antes/después).
D) Cuando queremos comparar más de dos grupos.
> **Referencia:** Sección 7.3

**8.** Un ANOVA de una vía resulta significativo (p < 0.05) para comparar 4 grupos. ¿Qué nos dice esto?
A) Todos los grupos tienen medias significativamente distintas entre sí.
B) Al menos un grupo tiene una media distinta a los demás, pero no sabemos cuál.
C) Los 4 grupos son iguales.
D) La diferencia entre el grupo más alto y el más bajo es significativa.
> **Referencia:** Sección 7.3

**9.** ¿Qué mide el estadístico F en un ANOVA?
A) La diferencia entre la media más alta y la más baja.
B) La razón entre la variabilidad entre grupos y la variabilidad dentro de los grupos.
C) La correlación entre los grupos.
D) La desviación estándar combinada de todos los grupos.
> **Referencia:** Sección 7.3

**10.** ¿Para qué tipo de variables se usa la prueba chi-cuadrado de independencia?
A) Una variable numérica y una categórica.
B) Dos variables numéricas.
C) Dos variables categóricas.
D) Una variable numérica contra un valor de referencia.
> **Referencia:** Sección 7.3

**11.** Si realizás 20 pruebas de hipótesis independientes con α = 0.05 cada una, ¿cuál es la probabilidad aproximada de obtener al menos un falso positivo?
A) 5%
B) 20%
C) 64%
D) 95%
> **Referencia:** Sección 7.4

**12.** ¿Cuál es la principal desventaja de la corrección de Bonferroni?
A) Es difícil de calcular.
B) No funciona con pruebas t.
C) Es muy conservadora y reduce la potencia estadística, especialmente con muchas pruebas.
D) Solo se puede aplicar a pruebas chi-cuadrado.
> **Referencia:** Sección 7.4

**13.** La tasa de falso descubrimiento (FDR) controlada por Benjamini-Hochberg, ¿qué controla exactamente?
A) La probabilidad de cometer al menos un error tipo I en todas las pruebas.
B) La proporción esperada de falsos positivos entre todos los hallazgos declarados significativos.
C) El número absoluto de errores tipo II cometidos.
D) La potencia estadística de cada prueba individual.
> **Referencia:** Sección 7.4

**14.** ¿Por qué es fundamental la asignación aleatoria en un test A/B?
A) Porque garantiza que ambos grupos tengan exactamente el mismo tamaño.
B) Porque elimina el sesgo de selección: en valor esperado, los grupos son idénticos en todas las características excepto el tratamiento.
C) Porque impide que los participantes sepan a qué grupo pertenecen.
D) Porque hace que los datos sigan una distribución normal.
> **Referencia:** Sección 7.5

**15.** ¿Qué es un test A/A?
A) Un test donde ambos grupos reciben exactamente el mismo tratamiento, usado para validar que el sistema de experimentación funciona correctamente.
B) Un test donde se comparan dos variantes contra un tercer grupo de control.
C) Un test con nivel de significancia α = 0.01 en lugar de 0.05.
D) Un test que solo mide métricas de awareness y adquisición.
> **Referencia:** Sección 7.5

**16.** La ley de Twyman establece que:
A) Todo resultado significativo debe ser validado con un segundo experimento.
B) Cualquier cifra que parece interesante o diferente probablemente sea un error.
C) Las muestras pequeñas siempre producen resultados engañosos.
D) La aleatorización garantiza resultados correctos.
> **Referencia:** Sección 7.5

**17.** ¿Qué significa que un resultado sea estadísticamente significativo pero no prácticamente significativo?
A) Que la diferencia observada es grande pero el p-valor es alto.
B) Que la diferencia observada es real (no azar) pero demasiado pequeña para justificar un cambio en el negocio.
C) Que el tamaño de muestra fue insuficiente.
D) Que se usó la prueba estadística incorrecta.
> **Referencia:** Sección 7.5

**18.** ¿Qué problema resuelve el método de diferencias en diferencias (DiD)?
A) La falta de aleatorización, al comparar el cambio antes/después en el grupo tratado con el cambio en un grupo de control.
B) La multicolinealidad en regresiones.
C) La falta de normalidad en los datos.
D) El problema de las pruebas múltiples.
> **Referencia:** Sección 7.6

**19.** El problema fundamental de la inferencia causal es:
A) Que nunca tenemos suficientes datos.
B) Que no podemos observar simultáneamente el resultado de una persona con y sin el tratamiento (el contrafactual).
C) Que los experimentos son siempre demasiado caros.
D) Que el p-valor nunca es exacto.
> **Referencia:** Sección 7.6

**20.** ¿Qué es una variable instrumental?
A) Una variable que mide el resultado del experimento.
B) Una variable que se usa en lugar del tratamiento cuando este no está disponible.
C) Una variable que afecta si se recibe el tratamiento pero no afecta directamente el resultado, usada para estimar efectos causales.
D) Cualquier variable que tenga una correlación alta con la variable dependiente.
> **Referencia:** Sección 7.6

---
⬅ [Volver a 7.8 Práctica — pruebas en Excel](08-practica-pruebas-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)


# RESPUESTAS — Módulo 8: Correlación y Regresión

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-correlacion-en-profundidad.md)

---

### Pregunta 1 — **B**
La covarianza depende de las unidades de las variables (cambia si medís en centímetros o metros); Pearson estandariza dividiendo por las desviaciones estándar y siempre cae entre −1 y +1.

### Pregunta 2 — **B**
Pearson mide solo relación *lineal*. Una r cercana a 0 no descarta una relación fuerte pero no lineal (ej: una U o U invertida). Spearman, al trabajar con rangos, puede detectar relaciones monótonas no lineales.

### Pregunta 3 — **B**
Spearman usa rangos en vez de valores, lo que lo hace robusto a outliers y capaz de detectar relaciones monótonas (siempre crecientes o siempre decrecientes, aunque no sean rectas). La opción A es falsa porque Pearson también maneja distintas unidades.

### Pregunta 4 — **B**
Es una correlación espuria clásica: países más ricos consumen más chocolate *y* también invierten más en ciencia y educación, produciendo más premios Nobel. El chocolate no causa Nobel; la riqueza del país afecta ambas.

### Pregunta 5 — **C**
3.5 es la pendiente (β₁): el cambio esperado en Ŷ por cada unidad adicional de X. La opción A describe el intercepto (β₀ = 20). La B describe R². La D es incorrecta porque la pendiente no es la correlación (β₁ = r × s_y / s_x).

### Pregunta 6 — **C**
OLS minimiza la suma de los residuos al cuadrado (SCE). No minimiza valores absolutos (eso sería regresión LAD) ni maximiza correlación.

### Pregunta 7 — **C**
R² es la proporción de variabilidad de Y explicada por X. Con R² = 0.81, la correlación r = √0.81 = 0.9 (no 0.81). R² no dice nada sobre la probabilidad de que el modelo sea "correcto".

### Pregunta 8 — **B**
Ceteris paribus: "manteniendo las demás constantes". Es la interpretación estándar en regresión múltiple y lo que le da su poder para aislar efectos.

### Pregunta 9 — **B**
Las variables dummy (0/1) permiten incorporar categorías (sexo, región, canal de venta) en un modelo que solo entiende números.

### Pregunta 10 — **B**
"Educación" y "escolaridad" miden casi lo mismo. Su correlación será altísima, produciendo multicolinealidad: los errores estándar se inflan y ninguna de las dos sale significativa aunque el concepto subyacente sí importe.

### Pregunta 11 — **B**
Un confounder afecta tanto a X como a Y. Si no lo incluís en el modelo, el coeficiente de X captura el efecto de X *más* parte del efecto del confounder, sesgando la estimación.

### Pregunta 12 — **B**
El patrón de embudo es el signo visual clásico de heterocedasticidad: la varianza de los residuos no es constante a lo largo del rango de predicción.

### Pregunta 13 — **C**
Cook's D mide la influencia: cuánto cambiarían todos los coeficientes si elimináramos esa observación. Combina el tamaño del residuo con el leverage de la observación.

### Pregunta 14 — **C**
El modelo de regresión OLS NO asume que los predictores sigan una distribución normal. Los supuestos son: linealidad, independencia, homocedasticidad y normalidad de los *residuos* (no de las X).

### Pregunta 15 — **C**
Sesgo por variable omitida. Las mujeres que tomaban estrógeno diferían sistemáticamente de las que no: tenían mejor acceso a salud, mejor dieta, más ejercicio. La regresión no logró controlar adecuadamente por esas diferencias, atribuyendo al estrógeno efectos que venían de otras causas.

### Pregunta 16 — **C**
Extrapolación. El modelo se construyó con adultos (rango de edad ~25−90 años). Aplicarlo a un recién nacido (edad 0, altura 21") es usar el modelo muy fuera de su dominio de entrenamiento.

### Pregunta 17 — **B**
Con 40 variables y α = 0.05, en promedio 2 saldrán "significativas" por puro azar aunque sean ruido. Elegir la que salió significativa y construir una historia post-hoc es data mining / p-hacking.

### Pregunta 18 — **C**
Regresión a la media. Un rendimiento excepcional es en parte habilidad y en parte condiciones favorables aleatorias. Esas condiciones no se repiten, así que el rendimiento "rebota" hacia el promedio. No es que los elogios los relajen; es estadística pura.

### Pregunta 19 — **B**
Huff llama "cifra semiadjunta" a usar un dato real que no prueba lo que se afirma. "4 de 5 dentistas recomiendan" puede ser cierto, pero si la muestra era de 5 dentistas pagados por la empresa, la cifra no significa nada. Siempre preguntar: ¿quién, cuántos, cómo se eligieron, qué significa exactamente "recomendar"?

### Pregunta 20 — **A**
Post hoc ergo propter hoc. La correlación es real (universitarios ganan más) pero la causalidad no está probada. Las personas que van a la universidad difieren en múltiples dimensiones (inteligencia, disciplina, contactos familiares) que también afectan los ingresos. Podrían haber ganado más incluso sin el título.

### Pregunta 21 — **B**
Cuando dos predictores tienen correlación muy alta (|r| > 0.8), la solución más práctica es eliminar uno o combinarlos en una variable compuesta (ej: promedio). Aumentar el tamaño de muestra NO elimina la multicolinealidad (aunque puede reducir su impacto en la precisión de las estimaciones).

### Pregunta 22 — **B**
El R² común nunca baja al agregar variables (incluso ruido aleatorio). El R² ajustado descuenta una penalización por cada predictor adicional, así que solo sube si la variable nueva aporta más poder explicativo del que se esperaría por azar. Es la métrica preferida para comparar modelos con distinto número de predictores.

---
⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-correlacion-en-profundidad.md)


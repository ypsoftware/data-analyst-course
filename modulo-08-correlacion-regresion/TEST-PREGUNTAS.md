# TEST — Módulo 8: Correlación y Regresión

## Instrucciones

- **22 preguntas** de selección múltiple.
- Una sola respuesta correcta por pregunta.
- Cada pregunta indica la sección de referencia entre paréntesis.
- Resolvé sin mirar los apuntes primero. Después contrastá con `TEST-RESPUESTAS.md`.
- Si fallás una pregunta, volvé a la sección indicada antes de avanzar al Módulo 9.

> ⬅ [Volver a 8.7 Práctica — correlación y regresión en Excel](07-practica-correlacion-regresion-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

### Pregunta 1 (Sección 8.1)
¿Cuál es la principal diferencia entre la covarianza y el coeficiente de correlación de Pearson?

A) La covarianza mide relaciones no lineales y Pearson solo lineales.  
B) La covarianza depende de las unidades de las variables; Pearson es adimensional y siempre está entre −1 y +1.  
C) Pearson solo funciona con muestras grandes; la covarianza con cualquier tamaño.  
D) La covarianza detecta causalidad; Pearson solo correlación.

---

### Pregunta 2 (Sección 8.1)
Un analista calcula r = 0.03 entre dos variables y concluye que "no hay ninguna relación entre ellas". ¿Qué error podría estar cometiendo?

A) No hay error; r ≈ 0 siempre significa ausencia total de relación.  
B) Olvidó calcular Spearman: podría existir una relación no lineal que Pearson no detecta.  
C) r positivo, por más pequeño que sea, siempre indica relación causal.  
D) r = 0.03 es imposible; Pearson siempre da valores mayores a 0.1.

---

### Pregunta 3 (Sección 8.1)
¿En qué situación conviene usar la correlación de Spearman en lugar de Pearson?

A) Cuando las variables están medidas en distintas unidades.  
B) Cuando la relación es monótona pero no lineal, o hay outliers que distorsionarían Pearson.  
C) Cuando se necesita un valor entre 0 y 1 en vez de entre −1 y +1.  
D) Cuando la muestra tiene más de 1000 observaciones.

---

### Pregunta 4 (Sección 8.1)
En un país se observa una fuerte correlación positiva entre el consumo de chocolate per cápita y la cantidad de premios Nobel ganados por ese país. ¿Qué fenómeno describe mejor esta correlación?

A) Causalidad directa: el chocolate estimula la inteligencia.  
B) Correlación espuria: una tercera variable (riqueza del país, inversión en educación) afecta ambas.  
C) Causalidad inversa: ganar premios Nobel hace que la gente coma más chocolate.  
D) Es un caso de falacia ecológica.

---

### Pregunta 5 (Sección 8.2)
En la ecuación de regresión lineal simple Ŷ = 20 + 3.5·X, ¿qué significa el coeficiente 3.5?

A) El valor predicho de Y cuando X = 0.  
B) La proporción de variabilidad explicada por el modelo.  
C) Por cada unidad que aumenta X, Y predicho aumenta en promedio 3.5 unidades.  
D) La correlación entre X e Y.

---

### Pregunta 6 (Sección 8.2)
El método de mínimos cuadrados ordinarios (OLS) elige la recta de regresión que:

A) Pasa exactamente por todos los puntos del dataset.  
B) Minimiza la suma de los valores absolutos de los residuos.  
C) Minimiza la suma de los residuos al cuadrado.  
D) Maximiza el coeficiente de correlación de Spearman.

---

### Pregunta 7 (Sección 8.2)
Un modelo de regresión simple tiene R² = 0.81. ¿Cuál de las siguientes afirmaciones es correcta?

A) El 81% de los puntos caen exactamente sobre la recta de regresión.  
B) La correlación entre X e Y es r = 0.81.  
C) El 81% de la variabilidad de Y es explicada por X.  
D) El modelo tiene un 81% de probabilidad de ser correcto.

---

### Pregunta 8 (Sección 8.3)
En una regresión múltiple, el coeficiente β₁ de la variable X₁ se interpreta como:

A) El cambio en Y cuando X₁ aumenta una unidad, sin importar qué pase con las demás variables.  
B) El cambio en Y por cada unidad de X₁, manteniendo todas las demás variables constantes.  
C) La correlación entre X₁ e Y controlando por multicolinealidad.  
D) El porcentaje de la variabilidad de Y que X₁ explica por sí sola.

---

### Pregunta 9 (Sección 8.3)
¿Cuál es la función de una variable dummy en una regresión?

A) Eliminar la multicolinealidad entre predictores numéricos.  
B) Incorporar variables categóricas al modelo codificándolas como 0 y 1.  
C) Aumentar artificialmente el R² del modelo.  
D) Corregir la heterocedasticidad.

---

### Pregunta 10 (Sección 8.3)
Un investigador modela el salario incluyendo "años de educación" y "años de escolaridad" como dos predictores separados. ¿Qué problema es más probable que enfrente?

A) Heterocedasticidad severa.  
B) Multicolinealidad: ambas variables miden casi lo mismo, inflando los errores estándar.  
C) R² negativo.  
D) Regresión a la media.

---

### Pregunta 11 (Sección 8.3)
¿Qué es una variable de confusión (confounder)?

A) Una variable que hace que el R² baje al agregarla al modelo.  
B) Una tercera variable que afecta tanto a X como a Y y cuya omisión sesga la estimación del efecto de X sobre Y.  
C) Una variable que no tiene correlación con ninguna otra variable del modelo.  
D) El término de error de la regresión.

---

### Pregunta 12 (Sección 8.4)
En el gráfico de residuos vs. valores ajustados, un patrón en forma de embudo (los residuos se dispersan más para valores predichos altos) indica:

A) Que el modelo tiene un R² demasiado alto.  
B) Heterocedasticidad: la varianza de los errores no es constante.  
C) Multicolinealidad perfecta entre los predictores.  
D) Que los residuos siguen una distribución normal.

---

### Pregunta 13 (Sección 8.4)
¿Qué mide la distancia de Cook (Cook's Distance)?

A) Qué tan lejos está cada observación del centroide de los datos.  
B) La correlación entre dos predictores del modelo.  
C) Cuánto cambiarían los coeficientes de la regresión si se eliminara una observación específica.  
D) La diferencia entre el R² y el R² ajustado.

---

### Pregunta 14 (Sección 8.4)
¿Cuál de los siguientes NO es un supuesto del modelo de regresión lineal clásico (OLS)?

A) Linealidad: la relación entre predictores y respuesta es lineal.  
B) Homocedasticidad: la varianza de los errores es constante.  
C) Normalidad de los predictores: las X deben seguir una distribución normal.  
D) Independencia: las observaciones son independientes entre sí.

---

### Pregunta 15 (Sección 8.5)
El estudio Nurses' Health Study encontró que mujeres tomando estrógeno tenían menos ataques cardíacos. Ensayos clínicos posteriores mostraron que el estrógeno en realidad aumentaba el riesgo. ¿Qué error de regresión ilustra este caso?

A) Multicolinealidad.  
B) Extrapolación más allá de los datos.  
C) Sesgo por variable omitida: las mujeres que tomaban estrógeno eran sistemáticamente más sanas por otras razones.  
D) Usar regresión lineal en vez de regresión polinómica.

---

### Pregunta 16 (Sección 8.5)
Un modelo predice el peso de adultos usando altura, edad y sexo. Un gerente lo usa para predecir el peso de un recién nacido y obtiene −19 libras. ¿Qué error se cometió?

A) Data mining: se incluyeron demasiadas variables predictoras.  
B) Causalidad inversa.  
C) Extrapolación: el modelo se entrenó con adultos y se aplicó a una población completamente distinta.  
D) Falacia ecológica.

---

### Pregunta 17 (Sección 8.5)
Un analista prueba 40 variables predictoras distintas para explicar las ventas y encuentra que "consumo de queso per cápita en Francia" es significativo al 5%. Publica un informe afirmando que el queso francés impulsa las ventas. ¿Qué error probablemente cometió?

A) No linealidad.  
B) Data mining / dragado de datos: con 40 variables, por puro azar una va a salir significativa.  
C) Error de medición en la variable dependiente.  
D) Usar Spearman en vez de Pearson.

---

### Pregunta 18 (Sección 8.5)
Los mejores vendedores de un mes casi siempre venden menos al mes siguiente. Un gerente concluye que "se relajaron porque los felicité". ¿Qué fenómeno estadístico explica mejor la caída?

A) Heterocedasticidad.  
B) Multicolinealidad.  
C) Regresión a la media: el rendimiento excepcional combina habilidad y suerte, y la suerte no se repite.  
D) Error tipo II.

---

### Pregunta 19 (Sección 8.5 — Huff cap. 7)
Un anuncio dice: "4 de cada 5 dentistas recomiendan nuestra pasta dental". Asumiendo que el dato es real, ¿qué pregunta deberías hacer para evaluar si es una cifra semiadjunta?

A) ¿Cuál es el coeficiente de correlación de Pearson entre ser dentista y recomendar la pasta?  
B) ¿Cuántos dentistas fueron encuestados, cómo se eligieron, y "recomendar" significa preferirla sobre todas las demás o solo considerarla aceptable?  
C) ¿La distribución de los dentistas encuestados es normal?  
D) ¿Se usó regresión lineal o logística para llegar a esa cifra?

---

### Pregunta 20 (Sección 8.5 — Huff cap. 8)
Un diario publica: "Las personas que fueron a la universidad ganan en promedio el doble que quienes no fueron. Por lo tanto, ir a la universidad causa mayores ingresos." ¿Cuál es el problema con esta conclusión?

A) Confunde correlación con causalidad (post hoc): podría ser que las personas que habrían ganado más de todos modos son las que fueron a la universidad.  
B) El coeficiente de correlación es negativo, no positivo.  
C) Hay multicolinealidad entre universidad e ingresos.  
D) Se usó Spearman cuando debió usarse Pearson.

---

### Pregunta 21 (Sección 8.3)
En un modelo de regresión múltiple, si dos predictores tienen r = 0.92 entre sí, ¿qué medida correctiva es la más razonable?

A) Agregar más variables para diluir la correlación.  
B) Eliminar una de las dos variables o crear una variable compuesta.  
C) Aumentar el tamaño de la muestra, porque la multicolinealidad desaparece con muestras grandes.  
D) Cambiar la variable dependiente por otra distinta.

---

### Pregunta 22 (Sección 8.2 y 8.3)
¿Cuál es la diferencia fundamental entre el R² y el R² ajustado?

A) El R² mide correlación; el R² ajustado mide causalidad.  
B) El R² ajustado penaliza la inclusión de variables predictoras innecesarias; el R² común nunca baja al agregar variables, aunque sean ruido.  
C) El R² siempre es mayor que el R² ajustado en exactamente 0.05.  
D) El R² solo se usa en regresión simple; el R² ajustado en regresión múltiple.

---
⬅ [Volver a 8.7 Práctica — correlación y regresión en Excel](07-practica-correlacion-regresion-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)


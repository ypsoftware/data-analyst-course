# TEST — Módulo 6: Muestreo, distribuciones, probabilidad y el teorema de Bayes

## Instrucciones

- **25 preguntas** de selección múltiple.
- Una sola respuesta correcta por pregunta.
- Cada pregunta indica la sección de referencia entre paréntesis.
- Resolvé sin mirar los apuntes primero. Después contrastá con `TEST-RESPUESTAS.md`.
- Si fallás una pregunta, volvé a la sección indicada antes de avanzar al Módulo 7.

> ⬅ [Volver a 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

### Pregunta 1 (Sección 6.1)
¿Cuál es la diferencia principal entre un **parámetro** y un **estadístico**?

A) El parámetro se calcula sobre la muestra; el estadístico sobre la población.
B) El parámetro describe la población (generalmente desconocido); el estadístico describe la muestra.
C) El parámetro es siempre mayor que el estadístico.
D) Son sinónimos; no hay diferencia.

---

### Pregunta 2 (Sección 6.1)
En 1936, la revista *Literary Digest* encuestó a 10 millones de personas y predijo mal al ganador de las elecciones presidenciales de EE.UU. Mientras tanto, George Gallup acertó con solo 2000 encuestados. ¿Qué falló en la encuesta del *Literary Digest*?

A) El tamaño de muestra era insuficiente.
B) La muestra era grande pero **sesgada**: encuestaron mayormente a gente de clase media-alta con teléfono y auto.
C) Usaron un nivel de confianza demasiado bajo.
D) Calcularon mal el error estándar.

---

### Pregunta 3 (Sección 6.1)
Un jugador de béisbol gana el premio al "Novato del Año" con números extraordinarios. Al año siguiente su rendimiento baja y los fanáticos hablan de "maldición". ¿Cuál es la explicación estadística más probable?

A) El jugador se volvió menos habilidoso por la presión mediática.
B) Los pitchers estudiaron sus debilidades y se adaptaron.
C) **Regresión a la media**: su primer año fue una combinación de talento real + buena suerte; la suerte no se repitió.
D) La ley de los grandes números predice que todo jugador tiende al promedio de la liga.

---

### Pregunta 4 (Sección 6.2)
Una empresa lanza 20 fondos de inversión. Después de 3 años cierra los 15 que rindieron mal y anuncia: "¡Nuestros 5 fondos activos superan consistentemente al mercado!". ¿Qué sesgo está operando aquí?

A) Sesgo de autoselección.
B) Sesgo de publicación.
C) Sesgo de supervivencia (*survivorship bias*).
D) Sesgo de recuerdo (*recall bias*).

---

### Pregunta 5 (Sección 6.2)
¿Cuál de las siguientes afirmaciones sobre el sesgo de muestreo es **correcta**?

A) Una muestra muy grande siempre es representativa, sin importar cómo se seleccionó.
B) El tamaño de muestra puede compensar el sesgo de selección.
C) Una muestra chica pero representativa puede ser más confiable que una muestra enorme pero sesgada.
D) El sesgo de selección solo ocurre en encuestas, no en datos transaccionales.

---

### Pregunta 6 (Sección 6.2)
Personas que toman vitaminas regularmente muestran mejor salud que las que no. ¿Por qué esto NO prueba que las vitaminas causen mejor salud?

A) Porque el tamaño de muestra de estos estudios es insuficiente.
B) Por **healthy user bias**: quienes toman vitaminas tienden a tener otros hábitos saludables (ejercicio, dieta) que también afectan la salud.
C) Porque la correlación entre vitaminas y salud es negativa.
D) Porque los estudios no usan un nivel de significancia adecuado.

---

### Pregunta 7 (Sección 6.3)
¿Qué describe la **distribución muestral** de la media?

A) Cómo se distribuyen los valores individuales en una muestra.
B) Cómo varía la media calculada si tomáramos muchas muestras distintas de la misma población.
C) La diferencia entre la media y la mediana en una población asimétrica.
D) La distribución de los residuos en un modelo de regresión.

---

### Pregunta 8 (Sección 6.3)
¿Qué afirma el **teorema central del límite** (CLT)?

A) Que cualquier variable aleatoria sigue una distribución normal.
B) Que la distribución de las medias muestrales se aproxima a una normal cuando el tamaño de muestra es suficientemente grande, **sin importar la forma de la distribución original**.
C) Que la media muestral es siempre igual a la media poblacional.
D) Que la desviación estándar muestral es igual al error estándar.

---

### Pregunta 9 (Sección 6.3)
El error estándar de la media se calcula como s/√n. ¿Qué pasa con el error estándar si **cuadruplicás** el tamaño de muestra?

A) Se reduce a la mitad.
B) Se reduce a la cuarta parte.
C) Se duplica.
D) Se mantiene igual.

---

### Pregunta 10 (Sección 6.3)
¿Cuál de las siguientes **NO** es una condición necesaria para que el CLT se aplique?

A) Las observaciones deben ser independientes entre sí.
B) La muestra debe ser suficientemente grande (n ≥ 30 como regla general).
C) **Los datos originales deben tener distribución normal.**
D) La población debe tener varianza finita.

---

### Pregunta 11 (Sección 6.5)
Convertiste las notas de un examen a puntuaciones z (z-scores). Un alumno tiene z = 2.0. ¿Qué significa esto?

A) Su nota está 2 puntos por encima de la media en la escala original.
B) Su nota está 2 **desviaciones estándar** por encima de la media.
C) Su nota está en el percentil 2.
D) Su nota es el doble de la media.

---

### Pregunta 12 (Sección 6.5)
¿Para qué sirve un **QQ-Plot**?

A) Para comparar las medias de dos grupos.
B) Para visualizar si una muestra se aproxima a una distribución teórica (ej. la normal).
C) Para detectar outliers en un diagrama de caja.
D) Para graficar series temporales.

---

### Pregunta 13 (Sección 6.5)
En una distribución binomial con n = 100 ensayos y p = 0,1, ¿cuál es el **valor esperado** de éxitos?

A) 1
B) 10
C) 50
D) 90

---

### Pregunta 14 (Sección 6.5)
Un call center recibe en promedio 8 llamadas por hora. ¿Qué distribución es la más adecuada para modelar el número de llamadas que entrarán en la próxima hora?

A) Normal.
B) Binomial.
C) **Poisson.**
D) Exponencial.

---

### Pregunta 15 (Sección 6.6)
¿Qué es un **intervalo de confianza del 95 %** para la media?

A) El rango donde está el 95 % de los datos individuales de la muestra.
B) Un rango que, si repitiéramos el estudio 100 veces con nuevas muestras aleatorias, contendría el verdadero valor del parámetro en ≈95 de esos intervalos.
C) La probabilidad de que la media muestral esté dentro del intervalo es 0,95.
D) El rango entre el percentil 5 y el percentil 95 de los datos.

---

### Pregunta 16 (Sección 6.6)
¿En qué consiste el **bootstrap**?

A) En tomar nuevas muestras aleatorias de la población original.
B) En remuestrear **con reemplazo** a partir de la muestra observada para estimar la distribución de un estadístico.
C) En aplicar una transformación logarítmica a los datos para normalizarlos.
D) En eliminar outliers antes de calcular la media.

---

### Pregunta 17 (Sección 6.6)
¿Cuál de las siguientes afirmaciones sobre el bootstrap es **FALSA**?

A) El bootstrap no requiere supuestos sobre la distribución de los datos.
B) El bootstrap puede aplicarse a estadísticos para los que no existe una fórmula teórica de error estándar.
C) **El bootstrap corrige el sesgo de muestreo y crea datos nuevos donde no los hay.**
D) El bootstrap permite construir intervalos de confianza por percentiles.

---

### Pregunta 18 (Sección 6.4)
Dos eventos A y B son **independientes**. ¿Cuál es P(A y B)?

A) P(A) + P(B)
B) P(A) × P(B)
C) P(A) + P(B) − P(A) × P(B)
D) P(A\|B) × P(B\|A)

---

### Pregunta 19 (Sección 6.4)
En la ruleta, el negro salió 8 veces seguidas. Un jugador apuesta todo al rojo porque "ya toca". ¿Qué falacia está cometiendo?

A) Falacia del fiscal (*prosecutor's fallacy*).
B) Falacia ecológica.
C) **Falacia del jugador** (*gambler's fallacy*).
D) Falacia post hoc.

---

### Pregunta 20 (Sección 6.4)
Un juego cuesta $10 por jugar. Tirás un dado: si sacás 6 ganás $50; cualquier otro número, no ganás nada. ¿Cuál es el **valor esperado** de la ganancia neta (ganancia − costo)?

A) −$10,00
B) −$1,67
C) +$8,33
D) +$50,00

---

### Pregunta 21 (Sección 6.7)
En el teorema de Bayes, ¿qué representa el **prior** P(A)?

A) La probabilidad de la evidencia dado que A es verdadero.
B) La probabilidad de A **antes** de observar la evidencia.
C) La probabilidad de A después de observar la evidencia.
D) La probabilidad de que la evidencia sea incorrecta.

---

### Pregunta 22 (Sección 6.7)
Una enfermedad afecta al 1 % de la población. Un test tiene 95 % de sensibilidad (P(positivo\|enfermo) = 0,95) y 90 % de especificidad (P(negativo\|sano) = 0,90). Si una persona obtiene un resultado positivo, ¿la probabilidad de que realmente tenga la enfermedad es...?

A) 95 % — porque esa es la sensibilidad del test.
B) 90 % — porque esa es la especificidad del test.
C) 50 % — porque el test acierta la mitad de las veces.
D) **Mucho menor que 95 %** — porque la enfermedad es rara (prior bajo) y los falsos positivos, aunque pocos en porcentaje, superan en número a los verdaderos positivos.

---

### Pregunta 23 (Sección 6.7)
En el problema de Monty Hall, el conductor **siempre** abre una puerta que no tiene el auto después de que vos elegiste. ¿Conviene cambiar de puerta?

A) No, da igual: cambiar o no cambiar tienen la misma probabilidad (50 %).
B) No, conviene quedarse con la elección original (mayor probabilidad).
C) **Sí, cambiar duplica la probabilidad de ganar** (de 1/3 a 2/3).
D) Depende de qué puerta abra el conductor.

---

### Pregunta 24 (Sección 6.8)
Al hacer bootstrap de la media con R = 10 000 remuestras, ¿cómo obtenés un intervalo de confianza del 95 %?

A) Media ± 1,96 × (s/√n).
B) Tomando los percentiles 2,5 y 97,5 de las 10 000 medias bootstrap.
C) Tomando la media de las remuestras ± 2 desviaciones estándar de las remuestras.
D) Usando la distribución t de Student con n − 1 grados de libertad.

---

### Pregunta 25 (Secciones 6.4 y 6.7)
Un sistema antifraude marca el 0,5 % de las transacciones como sospechosas. Solo el 0,01 % de las transacciones son realmente fraude. El sistema detecta correctamente el 99 % de los fraudes. Aproximadamente, ¿qué porcentaje de las transacciones **marcadas** son realmente fraude?

A) 99 %
B) 50 %
C) ~2 %
D) ~20 %

---
⬅ [Volver a 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)


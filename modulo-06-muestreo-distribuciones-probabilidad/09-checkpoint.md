# 6.9: 🔧 Checkpoint de salida

**Concepto:** las herramientas del Módulo 6 (distribuciones muestrales, CLT, bootstrap, intervalos de confianza, Bayes) son la base de todo lo que viene. Antes de entrar al Módulo 7 (pruebas de hipótesis), asegurate de que estos conceptos no son solo "algo que leíste" sino algo que podés explicar sin mirar los apuntes.

> ⬅ [Anterior: 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## Antes de empezar

Este checkpoint **no es un test con puntaje**. Es una verificación honesta con vos mismo: ¿entendiste los conceptos que M7 va a dar por sentados?

**Reglas del juego:**
- No mires las secciones 6.1 a 6.8 mientras respondés estas preguntas.
- Si necesitás consultar algo, anotalo. Esa es tu señal de que esa sección necesita refuerzo.
- No hay código. Las respuestas son texto, razonamientos y sketches.
- Al final de esta sección hay una guía de verificación. **No la mires** hasta haber respondido todo.

---

## Preguntas de verificación conceptual

### 1. El CLT con tus palabras (sección 6.3)

Explicá el **teorema central del límite** como si se lo contaras a un gerente que no hizo estadística. Tu explicación debe incluir las tres ideas clave:

1. ¿Qué es una distribución muestral?
2. ¿Qué forma toma cuando la muestra es grande?
3. ¿Por qué esto es importante para el trabajo del día a día?

---

### 2. Bootstrap vs. fórmula teórica (sección 6.6)

Un gerente te pregunta: "¿por qué harías bootstrap si hay una fórmula para calcular el intervalo de confianza de la media?". Respondé en 3-4 líneas mencionando al menos una situación concreta donde bootstrap es la única opción.

---

### 3. El error del tamaño de muestra (secciones 6.1 y 6.2)

Te piden "una encuesta rápida" con 30 respuestas de seguidores de la cuenta de Instagram de la empresa. ¿Es representativa? Identificá al menos dos sesgos presentes y explicá por qué *duplicar* el tamaño de muestra no los resolvería.

---

### 4. Interpretar un intervalo de confianza (sección 6.6)

Un colega dice: "calculé el intervalo de confianza del 95% para el gasto promedio mensual de nuestros clientes y me dio [\$142, \$158]. Eso significa que hay un 95% de probabilidad de que el verdadero promedio esté entre \$142 y \$158."

¿Es correcta esa interpretación? Si no lo es, reescribila correctamente.

---

### 5. Normal no es sinónimo de "común" (sección 6.5)

Nombrá al menos dos situaciones de negocio donde los datos **no** siguen una distribución normal y explicá por qué asumir normalidad en esos casos te llevaría a conclusiones equivocadas.

---

### 6. Bayes: actualizar una creencia (sección 6.7)

Trabajás en una fintech. El 2% de las transacciones son fraudulentas. El modelo de detección de fraude tiene 95% de sensibilidad (detecta el 95% de los fraudes reales) y 90% de especificidad (marca como legítimas el 90% de las transacciones legítimas).

Si el modelo dispara una alerta, ¿la probabilidad de que la transacción sea realmente fraudulenta está más cerca del 95% o del 16%? Explicá el razonamiento sin necesidad de calcular el número exacto.

---

### 7. De M6 a M7: el puente conceptual

El Módulo 7 (pruebas de hipótesis) asume que ya entendés estos tres conceptos del Módulo 6. Para cada uno, explicá **en una frase** qué es y **en una frase** cómo se conecta con las pruebas de hipótesis:

| Concepto de M6 | ¿Qué es? | ¿Cómo se conecta con M7? |
|---|---|---|
| Distribución muestral | | |
| Bootstrap | | |
| Distribución normal | | |

---

## ¿Pasaste el checkpoint?

| Situación | Acción |
|---|---|
| **Respondiste las 7 preguntas sin mirar las secciones y tus respuestas coinciden con la guía de abajo.** | Excelente. Pasá al test de autoevaluación y después al Módulo 7. |
| **Respondiste la mayoría pero dos o más te costaron.** | Normal. Volvé a las secciones involucradas durante la semana y repetí este checkpoint sin ayuda. M7 asume estos conceptos como base: si llegás flojo, la vas a remar. |
| **Te trabaste en más de la mitad.** | No sigas a M7 todavía. Este módulo es denso y es normal que lleve tiempo. Releé las secciones donde te perdiste y rehacé los ejercicios de verificación de cada una. |

---

## Guía de verificación

No mires esto hasta haber respondido las 7 preguntas por tu cuenta. En serio.

### Pregunta 1 — El CLT con tus palabras

Tu respuesta debería incluir, en algún orden:

- La distribución muestral es lo que obtenés si tomás muchas muestras del mismo tamaño, calculás un estadístico (como la media) en cada una, y mirás cómo se distribuyen esos estadísticos.
- El CLT dice que esa distribución se aproxima a una **normal**, sin importar la forma de los datos originales, siempre que el tamaño de muestra sea suficientemente grande.
- Es importante porque nos permite hacer inferencia (intervalos de confianza, pruebas de hipótesis) sin saber la distribución de la población. Sin el CLT, cada problema requeriría una fórmula distinta.

### Pregunta 2 — Bootstrap vs. fórmula teórica

Bootstrao es necesario cuando:

- El estadístico de interés no es la media (por ejemplo, la mediana, el percentil 95, o una razón entre dos cantidades) y no existe una fórmula sencilla para su error estándar.
- Los datos no cumplen los supuestos de la fórmula clásica (por ejemplo, normalidad para intervalos de la varianza).
- Querés un intervalo de confianza para una métrica custom del negocio (como el "customer lifetime value") para la cual no hay fórmula estándar.

### Pregunta 3 — El error del tamaño de muestra

Sesgos presentes:

1. **Sesgo de autoselección:** solo responden los seguidores de Instagram. Si la empresa vende seguros de retiro, por ejemplo, su audiencia de Instagram probablemente sea más joven que su base real de clientes.
2. **Sesgo de cobertura:** la encuesta excluye sistemáticamente a clientes que no usan Instagram (personas mayores, clientes institucionales, etc.).
3. **Sesgo de voluntariedad:** dentro de los seguidores, solo responden los más motivados (enojados o fans), no el cliente promedio.

Duplicar el tamaño de muestra no resuelve ninguno de estos sesgos porque los 60 respondentes seguirían saliendo del mismo grupo distorsionado. Lo que hace falta es cambiar el **método de muestreo** (por ejemplo, muestreo aleatorio de la base de clientes completa), no agrandar la muestra sesgada.

### Pregunta 4 — Interpretar un intervalo de confianza

La interpretación de tu colega **no es correcta**. La interpretación correcta:

"Si repitiéramos este proceso muchas veces (tomar una muestra, calcular el intervalo), el 95% de los intervalos construidos contendrían el verdadero valor del parámetro. No podemos decir nada sobre la probabilidad de que este intervalo en particular lo contenga."

O más simple: "Tenemos 95% de confianza en que el intervalo [\$142, \$158] captura el verdadero gasto promedio. La confianza es sobre el **método**, no sobre este intervalo específico."

### Pregunta 5 — Normal no es sinónimo de "común"

Ejemplos de datos no normales en negocio:

1. **Ingresos de clientes:** suelen tener cola larga a la derecha (pocos clientes concentran la mayoría del ingreso). Asumir normalidad subestimaría la contribución de esos pocos clientes grandes.
2. **Tiempo de resolución de tickets de soporte:** cola larga (la mayoría se resuelve rápido, pero unos pocos casos complejos tardan días o semanas). Asumir normalidad te haría subestimar los recursos necesarios para el peor caso.
3. **Número de compras por cliente por mes:** suele tener muchos ceros (clientes inactivos) y cola larga. No es ni simétrica ni acampanada.

En todos estos casos, asumir normalidad llevaría a intervalos de confianza demasiado optimistas (subestiman la probabilidad de valores extremos) y decisiones mal calibradas.

### Pregunta 6 — Bayes: actualizar una creencia

La probabilidad está más cerca del **16%** que del 95%.

Razonamiento (sin números exactos): de cada 10.000 transacciones, ~200 son fraudulentas (2%). El modelo detecta 190 de esas 200 (95% de sensibilidad). Pero también dispara falsas alarmas en 980 de las 9.800 legítimas (10% de falsos positivos). Entonces cuando suena la alarma, hay 190 fraudes reales y 980 falsas alarmas. La probabilidad de que sea fraude real es 190 / (190 + 980) ≈ 16%.

Moraleja: incluso con un modelo de sensibilidad alta, si el evento es raro (2%), la mayoría de las alertas van a ser falsas alarmas. Esto es contraintuitivo y por eso Bayes es tan importante.

### Pregunta 7 — De M6 a M7

| Concepto de M6 | ¿Qué es? | ¿Cómo se conecta con M7? |
|---|---|---|
| Distribución muestral | La distribución de un estadístico (media, proporción) si tomáramos muchas muestras | Las pruebas de hipótesis comparan el estadístico observado contra su distribución muestral bajo H₀. Sin este concepto, el p-valor no tiene sentido. |
| Bootstrap | Remuestreo con reemplazo para estimar la variabilidad de cualquier estadístico | Las pruebas de permutación (M7.2) son el análogo del bootstrap para pruebas de hipótesis: simulan la distribución bajo H₀ reasignando etiquetas. |
| Distribución normal | Curva en forma de campana que describe muchos fenómenos naturales y, gracias al CLT, la distribución de muchas medias muestrales | Las pruebas clásicas (t-test, z-test, ANOVA en M7.3) asumen que los datos o sus medias muestrales son aproximadamente normales. Si no entendés la normal, no entendés de dónde salen los valores críticos de estas pruebas. |

---

## Lo que viene: Módulo 7

Acabás de construir los cimientos de la estadística inferencial. En el Módulo 7 vas a usar todo esto para **tomar decisiones con datos**:

- Vas a plantear hipótesis y calcular **p-valores** para decidir si un efecto es real o fruto del azar (sección 7.1).
- Vas a usar **bootstrap y permutaciones** para hacer pruebas sin depender de fórmulas teóricas (sección 7.2).
- Vas a aplicar las **pruebas clásicas** (t-test, chi-cuadrado, ANOVA) que todo analista debe conocer (sección 7.3).
- Vas a entender por qué **probar muchas hipótesis a la vez** infla tus falsos positivos y cómo corregirlo (sección 7.4).
- Vas a diseñar **tests A/B** como los que usan Amazon, Netflix y cualquier empresa que se tome en serio la experimentación (sección 7.5).
- Vas a aprender la diferencia entre **correlación y causalidad** y cómo los experimentos controlados te acercan a la segunda (sección 7.6).

Todo eso asume que lo del Módulo 6 está firme. Si el checkpoint te dejó dudas, es el momento de repasar. M7 no se pone más fácil; **vos te ponés más fuerte en M6**.

---

⬅ [Anterior: 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

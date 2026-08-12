# 8.2: Regresión lineal simple

En la sección anterior aprendiste a medir si dos variables están relacionadas y qué tan fuerte es esa relación. Ahora vamos un paso más allá: **predecir una variable a partir de la otra**. Si sabemos las horas de estudio de un alumno, ¿podemos predecir su nota? Si sabemos el precio de un producto, ¿podemos estimar cuántas unidades vamos a vender?

La **regresión lineal simple** es la herramienta que responde esas preguntas. Es "simple" porque usa una sola variable predictora (X) para explicar una variable respuesta (Y). Es "lineal" porque asume que la relación se puede describir con... una línea recta.

> ⬅ [Anterior: 8.1 Correlación en profundidad](01-correlacion-en-profundidad.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.3 Regresión lineal múltiple](03-regresion-lineal-multiple.md)

---

## La recta que mejor se ajusta: mínimos cuadrados ordinarios (OLS)

Volvamos al ejemplo de horas de estudio y nota del examen:

| Horas estudiadas (X) | Nota (Y) |
|---|---|
| 2 | 55 |
| 3 | 60 |
| 5 | 68 |
| 7 | 75 |
| 9 | 82 |

Si graficamos estos puntos en un scatterplot, vemos una nube con tendencia creciente. Podríamos dibujar **muchas** rectas que pasen razonablemente cerca de los puntos. ¿Cuál es la mejor?

El criterio estándar se llama **mínimos cuadrados ordinarios** (OLS por sus siglas en inglés: *Ordinary Least Squares*). La idea es simple:

1. Para cada punto, medí la distancia vertical entre el punto real (Y) y lo que la recta predice (Ŷ, se lee "Y gorro").
2. Esa distancia se llama **residuo**: eᵢ = Yᵢ − Ŷᵢ.
3. Elevá cada residuo al cuadrado (para que los errores positivos y negativos no se cancelen y para penalizar más los errores grandes).
4. Sumá todos los residuos al cuadrado: **SCE** (Suma de Cuadrados de los Errores).
5. La **mejor recta es la que minimiza esa suma**.

$$SCE = \sum_{i=1}^{n} (Y_i - \hat{Y}_i)^2$$

**¿Por qué elevar al cuadrado y no usar valor absoluto?** Dos razones: (1) matemáticamente es más fácil de optimizar (derivar un cuadrado es simple; derivar un valor absoluto no tanto), y (2) penaliza más los errores grandes — una desviación de 10 aporta 100 al SCE, mientras que diez desviaciones de 1 aportan solo 10. OLS prefiere muchos errores chicos antes que unos pocos errores grandes.

---

## La ecuación de la recta

Toda recta en un plano se describe con dos números:

$$\hat{Y} = \beta_0 + \beta_1 \cdot X$$

Donde:
- **Ŷ** (Y gorro): el valor **predicho** de Y para un X dado.
- **β₀** (beta cero): el **intercepto** — el valor de Y cuando X = 0. Es donde la recta cruza el eje Y.
- **β₁** (beta uno): la **pendiente** — cuánto cambia Y por cada unidad que aumenta X.
- **X**: el valor de la variable predictora.

Para nuestro ejemplo de estudio y notas:

$$\hat{Y} = 47.3 + 3.87 \cdot X$$

**Interpretación:**
- **β₀ = 47.3:** Un alumno que estudia 0 horas obtendría (en teoría) 47.3 puntos. Ojo: esto es una extrapolación — nadie en nuestros datos estudió 0 horas, así que tomalo con pinzas.
- **β₁ = 3.87:** Por cada hora adicional de estudio, la nota predicha aumenta 3.87 puntos. Si estudiás 2 horas más, esperás subir unos 7.74 puntos.

**Predicción concreta.** ¿Qué nota esperamos para alguien que estudia 6 horas?

$$\hat{Y} = 47.3 + 3.87 \times 6 = 47.3 + 23.22 = 70.52$$

Esperamos aproximadamente 70.5 puntos.

---

## Cómo se calculan β₀ y β₁

No necesitás calcularlos a mano nunca — Python, R o Excel lo hacen en milisegundos — pero entender las fórmulas te da intuición.

La pendiente β₁ se calcula como:

$$\beta_1 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^{n} (x_i - \bar{x})^2} = r \cdot \frac{s_y}{s_x}$$

Fijate que el numerador es esencialmente la covarianza. La pendiente es la correlación r multiplicada por el cociente de desviaciones estándar. Esto revela algo importante: **si r = 0, la pendiente β₁ también es 0**. Sin correlación, la mejor predicción de Y es simplemente la media de Y, sin importar X.

El intercepto β₀ se calcula como:

$$\beta_0 = \bar{y} - \beta_1 \cdot \bar{x}$$

Esto asegura que la recta pase por el punto (x̄, ȳ), el "centro de gravedad" de los datos.

---

## Valores ajustados y residuos

Para cada observación en tus datos, podés calcular:

- **Valor ajustado (Ŷᵢ):** lo que el modelo predice para esa observación.
- **Residuo (eᵢ):** la diferencia entre el valor real y el predicho: eᵢ = Yᵢ − Ŷᵢ.

Para nuestro ejemplo:

| Horas (X) | Nota real (Y) | Nota predicha (Ŷ) | Residuo (e) |
|---|---|---|---|
| 2 | 55 | 47.3 + 3.87×2 = 55.04 | −0.04 |
| 3 | 60 | 47.3 + 3.87×3 = 58.91 | +1.09 |
| 5 | 68 | 47.3 + 3.87×5 = 66.65 | +1.35 |
| 7 | 75 | 47.3 + 3.87×7 = 74.39 | +0.61 |
| 9 | 82 | 47.3 + 3.87×9 = 82.13 | −0.13 |

Los residuos son chicos y no muestran un patrón obvio (positivos y negativos se alternan). Eso es buena señal: el modelo lineal captura bien la relación.

**Propiedades importantes de los residuos en OLS:**
- La suma de los residuos siempre es cero (por construcción, los errores positivos y negativos se compensan).
- La recta de regresión siempre pasa por el punto (x̄, ȳ).

---

## R²: el coeficiente de determinación

La correlación r te dice si hay relación. Pero **R²** (r cuadrado, el coeficiente de determinación) te dice algo más útil: **¿qué porcentaje de la variabilidad de Y es explicada por X?**

R² siempre está entre 0 y 1 (o 0% y 100%):

- **R² = 0:** X no explica nada de la variación de Y. Saber X no ayuda a predecir Y mejor que simplemente usar la media ȳ.
- **R² = 0.5:** X explica la mitad de la variación de Y.
- **R² = 1:** X explica perfectamente Y. Todos los puntos caen exactamente sobre la recta.

**La fórmula conceptual:**

$$R^2 = 1 - \frac{\text{Variación no explicada}}{\text{Variación total}} = 1 - \frac{\sum (Y_i - \hat{Y}_i)^2}{\sum (Y_i - \bar{Y})^2}$$

Donde:
- **Variación no explicada** = SCE (suma de cuadrados de los errores, qué tan lejos están los puntos de la recta).
- **Variación total** = SCT (suma de cuadrados totales, qué tan lejos están los puntos de la media ȳ).

**Ejemplo con altura y peso.** En el estudio Changing Lives (3,537 adultos estadounidenses), la altura sola explica un 25% de la variación en el peso. O sea, R² = 0.25. El 75% restante se debe a otros factores: edad, sexo, dieta, genética, ejercicio...

Esto es clave: **R² bajo no significa que el modelo sea malo**. Significa que el fenómeno que estás estudiando tiene muchas causas. En ciencias sociales, R² de 0.3 ya puede ser considerado respetable.

Para datos de estudio y notas, r = 0.997, así que R² = 0.997² = 0.994. El 99.4% de la variación en notas se explica por las horas de estudio. (Con solo 5 puntos, esto es esperable; con más datos reales, R² sería menor.)

---

## Predicción vs. explicación (profiling)

La regresión lineal se usa para dos cosas muy distintas:

| Objetivo | Pregunta | Qué importa |
|---|---|---|
| **Predicción** | ¿Cuánto va a valer Y dado un X nuevo? | Ŷ, el valor predicho, y su precisión |
| **Explicación** | ¿Cómo afecta X a Y? ¿Cuál es la relación? | β₁, su magnitud y significancia |

**Ejemplo de predicción.** Una concesionaria de autos en Quebec quiere pronosticar la demanda de vehículos para el próximo trimestre. Usa la tendencia histórica de ventas mensuales para predecir. Le importa el número predicho, no tanto *por qué* la gente compra autos.

**Ejemplo de explicación.** Los investigadores del estudio Whitehall (servidores públicos británicos) querían saber si tener poco control sobre tu trabajo **causa** enfermedades cardíacas. Usaron regresión para aislar el efecto del "control laboral" manteniendo constantes otros factores (tabaquismo, dieta, altura — que es proxy de nutrición infantil). Les importa β₁ y su significancia, no predecir cuándo se va a morir un empleado específico.

---

## Ejemplo completo de negocio: predecir ventas con publicidad

Imaginá que trabajás en marketing. Tenés datos de los últimos 12 meses:

| Mes | Gasto en publicidad (miles $) | Ventas (miles $) |
|---|---|---|
| Ene | 5.0 | 42 |
| Feb | 5.5 | 44 |
| Mar | 6.0 | 48 |
| Abr | 6.5 | 50 |
| May | 7.0 | 55 |
| Jun | 7.5 | 57 |
| Jul | 8.0 | 60 |
| Ago | 8.5 | 63 |
| Sep | 9.0 | 66 |
| Oct | 9.5 | 69 |
| Nov | 10.0 | 72 |
| Dic | 10.5 | 74 |

Al correr una regresión obtenemos:

$$\text{Ventas} = 20.1 + 5.23 \times \text{Publicidad}$$

**Interpretaciones de negocio:**
- **β₁ = 5.23:** Cada $1,000 adicionales invertidos en publicidad se asocian con unos $5,230 adicionales en ventas. Es el **retorno marginal** estimado de la publicidad.
- **β₀ = 20.1:** Con $0 de publicidad, las ventas base estimadas son $20,100 (ventas orgánicas, boca a boca, etc.).
- **R² ≈ 0.99:** La publicidad explica casi toda la variación en ventas. Esto es sospechosamente alto para datos reales (probablemente los datos son demasiado "perfectos"), pero sirve para ilustrar.

**Predicción:** Si el próximo mes invertimos $11,000 en publicidad:

$$\text{Ventas} = 20.1 + 5.23 \times 11 = 20.1 + 57.53 = 77.63$$

Esperamos ~$77,630 en ventas.

**Advertencia:** Estamos prediciendo apenas un poco fuera del rango observado (fuimos de 5.0 a 10.5; predecimos en 11.0). Esto es extrapolación leve y suele ser aceptable. Pero predecir con X = 50 sería un disparate porque no sabemos si la relación se mantiene lineal a ese nivel.

---

## Resumen: de la correlación a la regresión

| Concepto | Lo que mide | Resultado |
|---|---|---|
| **Correlación (r)** | Fuerza y dirección de la relación | Número entre −1 y +1 |
| **Pendiente (β₁)** | Cuánto cambia Y por unidad de X | Número en unidades de Y por unidad de X |
| **Intercepto (β₀)** | Valor de Y cuando X = 0 | Número en unidades de Y |
| **R²** | Proporción de variabilidad explicada | Porcentaje entre 0% y 100% |

La correlación te dice *si* dos variables están relacionadas. La regresión te dice *cómo* se relacionan y te permite *predecir*.

---

En la próxima sección, expandimos el modelo: ¿qué pasa cuando Y no depende de una sola X sino de muchas? Ahí entra la **regresión lineal múltiple**, la verdadera navaja suiza del analista.

---
⬅ [Anterior: 8.1 Correlación en profundidad](01-correlacion-en-profundidad.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.3 Regresión lineal múltiple](03-regresion-lineal-multiple.md)


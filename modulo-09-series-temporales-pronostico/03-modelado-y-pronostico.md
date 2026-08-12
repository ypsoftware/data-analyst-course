# 9.3: Modelado y pronóstico

Ya sabés explorar, limpiar y descomponer una serie temporal. Ahora viene la pregunta que todo gerente te va a hacer: **"¿y cuánto vamos a vender el mes que viene?"**. Pronosticar es el arte de extender lo que sabemos del pasado hacia el futuro.

En esta sección vas a construir modelos de pronóstico usando **regresión**, que ya conocés de la [sección 8.2 (regresión lineal simple)](../modulo-08-correlacion-regresion/02-regresion-lineal-simple.md). Lo nuevo es cómo adaptar la regresión para capturar tendencia y estacionalidad simultáneamente, y cómo medir si tu pronóstico sirve o no.

> ⬅ [Anterior: 9.2 Descomposición de series temporales](02-descomposicion-de-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.4 Introducción a datos de panel](04-introduccion-a-datos-de-panel.md)

---

## Modelar la tendencia con regresión lineal

El modelo más simple de pronóstico trata el tiempo como único predictor. La intuición: el tiempo avanza de a un período, y las ventas crecen en una cantidad constante cada período.

Usando nuestra columna `periodo` (que creamos en la sección 9.1), la ecuación es:

$$\hat{Y}_t = \beta_0 + \beta_1 \cdot t$$

Donde t es el número de período (0, 1, 2, ..., 107). Esto es exactamente una regresión lineal simple, como las que viste en la [sección 8.2](../modulo-08-correlacion-regresion/02-regresion-lineal-simple.md), pero ahora el predictor es el tiempo.

**Ejemplo con datos reales.** Para las ventas de autos en Quebec:

```python
from sklearn.linear_model import LinearRegression
import numpy as np

X = df[["periodo"]]   # sklearn espera 2D
y = df["sales"]

modelo = LinearRegression()
modelo.fit(X, y)

print(f"Intercepto (β₀): {modelo.intercept_:.0f}")
print(f"Pendiente (β₁):  {modelo.coef_[0]:.0f}")
```

Resultado:

```
Intercepto (β₀): 10251
Pendiente (β₁):  81
```

La ecuación es: **ventas = 10,251 + 81 × periodo**.

**Interpretación de negocio:**
- En el período 0 (enero de 1960), las ventas base eran aproximadamente 10,250 autos por mes.
- Cada mes que pasa, las ventas crecen en promedio 81 autos.
- En 9 años (108 meses), eso representa un crecimiento estimado de 81 × 108 ≈ 8,750 autos por mes.
- Las ventas pasaron de ~10,250 a ~19,000 — casi se duplicaron en una década.

Este modelo es útil como **primera aproximación**. Es fácil de explicar a un gerente ("vendemos 81 autos más cada mes") y captura la dirección general del negocio. Pero peca de simplista: ignora completamente la estacionalidad. Un modelo que solo modela tendencia va a predecir lo mismo para enero que para julio, y en nuestro negocio eso es un error grosero.

---

## Métricas de error para pronóstico

Antes de mejorar el modelo, necesitamos poder medir qué tan bien — o mal — predice. Las dos métricas más usadas en pronóstico son MAE y RMSE, que ya viste en el Módulo 8. Pero en el contexto de pronóstico tienen una interpretación específica.

### MAE: Error Absoluto Medio

$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |Y_i - \hat{Y}_i|$$

El MAE te dice, **en promedio, cuántas unidades te equivocás**. Un MAE de 3,150 significa "nuestras predicciones están erradas por unos 3,150 autos, para arriba o para abajo".

**Ventaja del MAE:** está en las mismas unidades que la variable original. Si vendés autos, el MAE se mide en autos. Es directamente interpretable por cualquier persona de negocio.

### RMSE: Raíz del Error Cuadrático Medio

$$\text{RMSE} = \sqrt{\frac{1}{n} \sum_{i=1}^{n} (Y_i - \hat{Y}_i)^2}$$

El RMSE penaliza más los errores grandes. Un error de 10,000 aporta 100 millones al cómputo, mientras que diez errores de 1,000 aportan solo 10 millones. El RMSE es más grande o igual que el MAE, y la diferencia entre ambos te dice cuántos errores grandes estás cometiendo.

**Si RMSE ≈ MAE:** tus errores son parejos, sin sorpresas grandes.
**Si RMSE >> MAE:** tenés algunos errores muy groseros que el MAE disimula pero el RMSE te cobra.

En pronóstico de negocio, el RMSE suele ser más relevante: una predicción errada por 20,000 autos puede significar un problema de inventario grave, y preferimos un modelo que evite esos errores catastróficos aunque tenga un MAE un poco más alto.

### Calculando MAE y RMSE

```python
from sklearn.metrics import mean_absolute_error, mean_squared_error

predichos = modelo.predict(X)
mae = mean_absolute_error(y, predichos)
rmse = np.sqrt(mean_squared_error(y, predichos))

print(f"MAE:  {mae:.0f} autos")
print(f"RMSE: {rmse:.0f} autos")
```

Para el modelo de solo tendencia sobre nuestros 108 meses:

```
MAE:  3154 autos
RMSE: 3725 autos
```

En promedio, nos equivocamos por 3,154 autos. No está mal para un modelo de dos números, pero la diferencia entre MAE y RMSE (3,154 vs. 3,725) indica que hay algunos meses donde el error es considerablemente más grande que el promedio — justamente los meses donde la estacionalidad pega fuerte y el modelo de solo tendencia no la ve.

---

## Capturar la estacionalidad con términos trigonométricos

Para mejorar el pronóstico, necesitamos que el modelo **aprenda** que las ventas suben en verano y bajan en invierno. Y que lo haga automáticamente, sin que tengamos que decirle manualmente "este mes es julio, sumale 3,000".

La clave está en dos funciones matemáticas que describen ondas perfectas: **seno y coseno**. Si tu ciclo es de 12 meses, creás dos nuevas columnas:

```python
import math

df["sin_mes"] = df["periodo"].apply(lambda x: math.sin(x * 2 * math.pi / 12))
df["cos_mes"] = df["periodo"].apply(lambda x: math.cos(x * 2 * math.pi / 12))
```

¿Qué hace esto? Para cada valor de `periodo` (0, 1, 2, ...), calcula el seno y el coseno de un ángulo que da una vuelta completa (2π) cada 12 períodos. Los valores de seno y coseno oscilan entre −1 y +1 con ritmo anual.

**Intuición visual.** Pensá en un reloj de 12 horas, pero en vez de horas tenemos meses:
- El período 0 (enero) está en el ángulo 0.
- El período 3 (abril) está en el ángulo 3 × 2π/12 = π/2 (90 grados, seno = 1).
- El período 6 (julio) está en el ángulo π (180 grados, seno = 0 de vuelta, coseno = −1).
- El período 9 (octubre) está en el ángulo 3π/2 (270 grados, seno = −1).

El seno y el coseno están desfasados 90 grados entre sí: cuando uno vale 0, el otro vale ±1. Usando los dos juntos, la regresión puede **reconstruir una onda con cualquier fase** (es decir, el pico puede caer en cualquier mes, no solo enero). La combinación de seno y coseno le da al modelo la flexibilidad de desplazar la onda al mes que los datos indiquen.

### El modelo con tendencia y estacionalidad

Ahora nuestro modelo tiene tres predictores:

$$\hat{Y}_t = \beta_0 + \beta_1 \cdot t + \beta_2 \cdot \sin\left(\frac{2\pi t}{12}\right) + \beta_3 \cdot \cos\left(\frac{2\pi t}{12}\right)$$

- β₀: nivel base.
- β₁·t: tendencia lineal.
- β₂·sin + β₃·cos: onda estacional con ciclo de 12 meses.

En código:

```python
X = df[["periodo", "sin_mes", "cos_mes"]]
y = df["sales"]

modelo_est = LinearRegression()
modelo_est.fit(X, y)

print(f"Intercepto:  {modelo_est.intercept_:.0f}")
print(f"Periodo:     {modelo_est.coef_[0]:.0f}")
print(f"Sin(mes):    {modelo_est.coef_[1]:.0f}")
print(f"Cos(mes):    {modelo_est.coef_[2]:.0f}")
```

Resultado típico para nuestra serie:

```
Intercepto:  11433
Periodo:     82
Sin(mes):    1759
Cos(mes):    -1643
```

**Interpretación:** las ventas base son 11,433 autos, creciendo 82 por mes, con una oscilación estacional que suma o resta hasta aproximadamente √(1759² + 1643²) ≈ 2,400 autos según la época del año. La combinación de seno y coseno determina cuánto se suma en cada mes.

### Comparación visual

Si graficamos la serie real contra el modelo simple (solo tendencia) y el modelo con estacionalidad, la diferencia es notoria:

- **Modelo simple:** una recta que cruza por el medio de la nube de puntos. Buena dirección general, ignora los picos y valles.
- **Modelo con trigonometría:** una recta que ondula, persiguiendo los picos de verano y hundiéndose en los valles de invierno. **Se parece mucho más a la serie real.**

Las métricas lo confirman:

| Modelo | MAE (autos) | RMSE (autos) |
|---|---|---|
| Solo tendencia | 3,154 | 3,725 |
| Tendencia + estacionalidad | ~2,200 | ~2,681 |

Agregar dos variables trigonométricas redujo el RMSE en casi 30%. Esa es la diferencia entre ignorar la estacionalidad y modelarla. Para una decisión de inventario donde cada auto cuenta, 1,000 unidades de error menos por mes es mucho dinero.

---

## El peligro de evaluar con los mismos datos de entrenamiento

Hasta ahora calculamos el error sobre los mismos 108 meses que usamos para entrenar el modelo. Eso tiene un problema: el modelo "ya vio" esos datos. Es como tomar un examen con las respuestas adelante: la nota va a ser buena pero no te dice nada sobre tu verdadero conocimiento.

**Un modelo más complejo casi siempre va a tener menor error en entrenamiento.** Si agregás suficientes variables, eventualmente vas a memorizar hasta el ruido aleatorio. Pero ese modelo no va a predecir bien datos nuevos. A esto se le llama **sobreajuste** (*overfitting*), y es el enemigo número uno de cualquier modelo predictivo.

Veamos un ejemplo dramático. Construimos un modelo con 9 predictores: periodo, log(periodo), seno, coseno, raíz cuadrada del periodo, exponencial, cuadrático, cúbico y una interacción:

| Modelo | RMSE en entrenamiento |
|---|---|
| Solo tendencia (1 predictor) | 3,725 |
| Tendencia + estacional (3 predictores) | 2,681 |
| Modelo complejo (9 predictores) | 2,610 |

El modelo complejo tiene el RMSE más bajo... sobre los datos que ya vio. ¿Sirve para pronosticar?

---

## División temporal: entrenamiento y prueba

En datos transversales, partimos el dataset aleatoriamente. En series temporales **no se puede hacer aleatorio**: si mezclás filas, el modelo "ve" el futuro durante el entrenamiento, que es justamente lo que no va a tener cuando necesite pronosticar.

La división correcta para series temporales es **cronológica**:

```
[  Entrenamiento (pasado)  |  Prueba (futuro)  ]
  t=0 ................ t=T  t=T+1 ........ t=N
```

Entrenamos con los datos hasta un cierto punto T, y evaluamos el error en los datos de T+1 en adelante. Esto simula exactamente lo que va a pasar en la vida real: construís tu modelo hoy con datos hasta hoy, y mañana lo usás para predecir lo que todavía no pasó.

Para nuestra serie de 108 meses, podemos usar los primeros 81 (75%) para entrenar y los últimos 27 (25%) para probar:

```python
corte = 81  # 75% de 108 meses

train = df.iloc[:corte]
test = df.iloc[corte:]

X_train = train[["periodo", "sin_mes", "cos_mes"]]
y_train = train["sales"]
X_test = test[["periodo", "sin_mes", "cos_mes"]]
y_test = test["sales"]

modelo_est.fit(X_train, y_train)
pred_test = modelo_est.predict(X_test)

rmse_test = np.sqrt(mean_squared_error(y_test, pred_test))
```

Ahora comparemos los tres modelos, evaluados honestamente sobre datos **que no vieron durante el entrenamiento**:

| Modelo | RMSE entrenamiento | RMSE prueba |
|---|---|---|
| Solo tendencia | 3,725 | 4,116 |
| Tendencia + estacional | 2,681 | 3,461 |
| Modelo complejo (9 vars) | 2,610 | **6,006** |

¡Sorpresa! El modelo complejo, que parecía el mejor durante el entrenamiento, es desastroso prediciendo el futuro. ¿Por qué? Porque memorizó ruido. Cada variable extra le dio al modelo la capacidad de "dibujar" una curva que pasaba por los puntos de entrenamiento, incluidas las fluctuaciones aleatorias. Pero esas fluctuaciones no se repitieron en el período de prueba, y el modelo complejo predijo cualquier cosa.

Este es quizás el concepto más importante de todo el módulo: **el error en datos de prueba es lo que importa**. Cualquier otra métrica es un espejismo.

---

## Cómo elegir el mejor modelo

Con la división temporal clara, el criterio es simple:

1. Entrená cada modelo candidato **solo con datos de entrenamiento**.
2. Evaluá cada modelo **solo sobre datos de prueba**.
3. **Elegí el que tenga menor RMSE (o MAE) en prueba.**
4. Una vez elegido, reentrenalo con **todos los datos** (entrenamiento + prueba) para el pronóstico final a futuro. Ya sabés que es el mejor; ahora usá toda la información disponible para la predicción definitiva.

En nuestro ejemplo, el modelo trigonométrico (tendencia + seno + coseno) es el ganador claro, con RMSE de prueba de 3,461 vs. 4,116 del modelo simple y 6,006 del modelo complejo.

---

## Pronosticar el futuro

Una vez que elegiste el modelo ganador, lo reentrenás con todos los datos y lo usás para pronosticar:

```python
# Reentrenar con todos los datos
X_full = df[["periodo", "sin_mes", "cos_mes"]]
y_full = df["sales"]
modelo_est.fit(X_full, y_full)

# Crear datos de los próximos 12 meses
ultimo_periodo = df["periodo"].iloc[-1]
futuros_periodos = np.arange(ultimo_periodo + 1, ultimo_periodo + 13).reshape(-1, 1)

X_futuro = pd.DataFrame({
    "periodo": futuros_periodos.flatten(),
    "sin_mes": [math.sin(p * 2 * math.pi / 12) for p in futuros_periodos.flatten()],
    "cos_mes": [math.cos(p * 2 * math.pi / 12) for p in futuros_periodos.flatten()]
})

pronostico = modelo_est.predict(X_futuro)
```

**Cuidado con interpretar el pronóstico.** El modelo te da un solo número para cada mes futuro. Pero ese número es el valor **esperado** — el centro de una distribución de posibles resultados. En la realidad, el valor va a estar alrededor de ese número, con una dispersión que podés aproximar usando el RMSE de prueba como estimación de la incertidumbre:

- El 68% de los valores futuros deberían caer dentro de pronóstico ± RMSE.
- El 95% deberían caer dentro de pronóstico ± 2×RMSE.

Si tu RMSE de prueba es 3,461 y pronosticás 22,000 autos para julio del próximo año, la realidad probablemente esté entre 18,500 y 25,500. **Comunicá siempre el rango, no solo el punto.**

---

## Limitaciones del pronóstico con regresión

La regresión es poderosa pero tiene límites claros que tenés que conocer:

### 1. Asume que el futuro se parece al pasado

La regresión extiende patrones históricos. Si mañana estalla una guerra, se declara una pandemia, o aparece un competidor disruptivo, tu modelo — entrenado con datos de "tiempos normales" — va a fallar estrepitosamente. **Un modelo estadístico no puede predecir eventos estructurales que nunca ocurrieron en sus datos de entrenamiento.**

### 2. Extrapolación peligrosa

Cuanto más lejos pronostiques, más incierto es el resultado. La regresión te da una recta (u onda) que se extiende indefinidamente, pero el mundo real tiene límites. Predecir 12 meses hacia adelante es razonable. Predecir 10 años con una regresión entrenada con 9 años de datos es temerario.

Regla práctica: no pronostiques más allá de un tercio de la longitud de tus datos históricos. Si tenés 108 meses de historia, 36 meses hacia adelante es tu horizonte máximo prudente.

### 3. Relaciones no lineales

Si el crecimiento no es lineal — por ejemplo, las ventas crecen cada vez más rápido (crecimiento exponencial) — la regresión lineal simple se va a quedar corta. Podés agregar términos cuadráticos (`periodo^2`) para capturar curvatura, pero cada término extra aumenta el riesgo de sobreajuste.

### 4. Cambios estructurales no detectados

Si en junio de 1965 la concesionaria abrió una segunda sucursal y duplicó su capacidad, la serie tiene un **quiebre estructural**. El modelo, que trata a todos los meses como iguales, no lo sabe. Las predicciones para los meses posteriores al quiebre van a estar sistemáticamente equivocadas. En estos casos, se necesitan técnicas más avanzadas (variables dummy para el cambio, o modelos separados antes y después del quiebre).

---

## Más allá de la regresión: otras familias de modelos

La regresión con términos trigonométricos es el enfoque más simple y más interpretable. Pero existen otras familias que vale la pena conocer:

| Método | Idea central | Cuándo usarlo |
|---|---|---|
| **Suavizado exponencial (Holt-Winters)** | Promedio ponderado de observaciones pasadas, donde las más recientes pesan más | Series con tendencia y estacionalidad, cuando querés un método rápido y sin supuestos rígidos |
| **ARIMA / SARIMA** | Modela la autocorrelación de la serie (cuánto se parece a sí misma desplazada) | Series estacionarias o que se vuelven estacionarias al diferenciarlas |
| **Prophet (Facebook)** | Descompone la serie aditivamente y modela cada pieza por separado; maneja vacaciones y quiebres | Datos de negocio con múltiples estacionalidades, feriados y eventos especiales |

Estos métodos están fuera del alcance de este curso de analista, pero es bueno que sepas que existen. La regresión te da el 80% del valor de pronóstico con el 20% de la complejidad.

---

## Resumen

1. La regresión lineal sobre el tiempo captura la **tendencia**. Es simple e interpretable, pero ignora la estacionalidad.
2. Los términos **seno y coseno** agregan la estacionalidad al modelo, siempre y cuando conozcas la longitud del ciclo (por ejemplo, 12 para datos mensuales).
3. **MAE y RMSE** miden el error de pronóstico en las mismas unidades que la variable original. RMSE penaliza más los errores grandes.
4. **Dividir en entrenamiento y prueba por tiempo** (no aleatoriamente) es obligatorio para evaluar honestamente un modelo de pronóstico.
5. **El error en prueba es la única métrica que importa.** El error en entrenamiento es engañoso.
6. El modelo más simple que tenga buen desempeño en prueba es el mejor. Agregar variables innecesarias solo sobreajusta.
7. Comunicá siempre el **rango de incertidumbre** de tus pronósticos (pronóstico ± RMSE), no solo el punto central.

En la próxima sección, cambiamos de perspectiva: en vez de observar una sola serie, miramos **muchas unidades a lo largo del tiempo**. Eso se llama datos de panel.

---
⬅ [Anterior: 9.2 Descomposición de series temporales](02-descomposicion-de-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.4 Introducción a datos de panel](04-introduccion-a-datos-de-panel.md)


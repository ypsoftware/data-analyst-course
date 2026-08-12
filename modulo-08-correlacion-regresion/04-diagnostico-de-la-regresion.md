# 8.4: Diagnóstico de la regresión

Correr una regresión es fácil. Dos líneas de código en Python y ya tenés coeficientes, p-valores y R². Pero **¿es válido tu modelo?** Un modelo de regresión hace ciertos supuestos sobre los datos. Si esos supuestos no se cumplen, tus conclusiones pueden ser engañosas o directamente incorrectas. Peor aún: la computadora no te avisa. Te da resultados felices con datos que violan todos los supuestos.

El **diagnóstico de regresión** es el conjunto de herramientas visuales y numéricas para verificar que tu modelo es confiable. Es lo que separa al analista que "aprieta botones" del que entiende lo que hace.

> ⬅ [Anterior: 8.3 Regresión lineal múltiple](03-regresion-lineal-multiple.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.5 Errores comunes en regresión](05-errores-comunes-en-regresion.md)

---

## Los cuatro supuestos del modelo lineal

El modelo de regresión lineal clásico (OLS) asume cuatro cosas:

| Supuesto | Qué significa | Cómo se verifica |
|---|---|---|
| **1. Linealidad** | La relación entre cada X y la Y es lineal | Scatterplots, gráficos de residuos parciales |
| **2. Independencia** | Las observaciones son independientes entre sí | Conocimiento del dominio, gráfico de residuos vs. orden |
| **3. Homocedasticidad** | La varianza de los residuos es constante en todo el rango de predicción | Gráfico de residuos vs. valores ajustados |
| **4. Normalidad de residuos** | Los residuos siguen una distribución normal | QQ-plot, histograma de residuos |

```mermaid
mindmap
  root((Supuestos OLS))
    Linealidad
      Scatterplot Y vs X
      Residuos vs ajustados
      Patrón = problema
    Independencia
      Durbin-Watson
      Residuos vs orden
      Datos temporales
    Homocedasticidad
      Residuos vs ajustados
      Forma de embudo
      Varianza constante
    Normalidad
      QQ-plot
      Histograma de residuos
      Shapiro-Wilk
```

Vamos uno por uno con ejemplos concretos.

---

## Supuesto 1: Linealidad

**Qué asume:** La relación entre cada variable predictora y la variable respuesta es **lineal**. Esto no significa que Y tenga que ser una función lineal de cada X *ignorando las demás*, sino que el modelo aditivo lineal es adecuado.

**Cómo detectar violaciones:**

- **Gráfico de residuos vs. valores ajustados (el más importante de todos):** En el eje X ponés los valores predichos Ŷ y en el Y los residuos (Y − Ŷ). Si el supuesto de linealidad se cumple, los residuos deben estar **esparcidos aleatoriamente alrededor de cero**, sin ningún patrón.

- **Patrón sospechoso N° 1 — Forma de U o U invertida:** Los residuos son negativos en los extremos y positivos en el centro (o viceversa). Esto sugiere que la relación es **curva** y necesitás agregar un término cuadrático (X²) o una transformación.

- **Patrón sospechoso N° 2 — Tendencia:** Los residuos muestran una inclinación general (suben o bajan sistemáticamente). Algo no lineal está pasando.

- **Gráfico de residuos parciales (partial residual plot):** Para cada predictor Xⱼ, graficás los residuos más el componente de ese predictor contra Xⱼ. Si la nube de puntos no es una recta, la relación entre Xⱼ e Y no es lineal y necesitás transformar la variable o usar un término polinómico.

**Ejemplo.** Estás modelando el precio de autos usados con la variable "kilometraje". El gráfico de residuos parciales muestra una curva: la depreciación es muy rápida los primeros 20,000 km y después se aplana. Solución: agregar log(kilometraje) en vez de kilometraje crudo, o agregar un término cuadrático.

---

## Supuesto 2: Independencia

**Qué asume:** Los errores de cada observación son independientes de los de las demás. La observación i no te da información sobre el error de la observación i+1.

**Cuándo se viola típicamente:**
- **Datos temporales:** El valor de hoy depende del valor de ayer (autocorrelación). Una regresión de ventas mensuales sin modelar la tendencia temporal va a tener residuos autocorrelacionados.
- **Datos agrupados:** Observaciones de una misma tienda, un mismo paciente a lo largo del tiempo, un mismo empleado.
- **Datos espaciales:** Casas en el mismo barrio comparten características no medidas.

**Cómo detectarlo:**
- **Gráfico de residuos vs. orden de observación:** Si los datos tienen un orden natural (ej: fila 1 es enero, fila 2 febrero), graficá los residuos en secuencia. Un patrón ondulante sugiere autocorrelación.
- **Estadístico de Durbin-Watson:** Mide autocorrelación de primer orden. Va de 0 a 4. Valor ≈ 2 indica no autocorrelación. Valor < 1 o > 3 es preocupante.

**Ejemplo.** Modelás ventas diarias de un café en función del clima y el día de la semana. Si no incluís una variable de tendencia temporal, los residuos van a mostrar autocorrelación positiva (varios días seguidos con residuos del mismo signo) porque las ventas tienen inercia.

---

## Supuesto 3: Homocedasticidad

**Qué asume:** La varianza de los residuos es **constante** en todo el rango de valores predichos. Esto se llama **homocedasticidad**. Su violación se llama **heterocedasticidad**.

**La intuición:** La recta de regresión debería ser igual de precisa (misma dispersión de errores) tanto para valores bajos de X como para valores altos.

**Cómo detectarlo:**
- **Gráfico de residuos vs. valores ajustados:** Buscás forma de embudo o cono:
  - **Embudo abriéndose a la derecha** (residuos más dispersos para Ŷ grandes): la varianza crece con Y. Común en datos de ingresos/gastos.
  - **Embudo cerrándose a la derecha:** la varianza decrece con Y.

**Ejemplo clásico: ingresos.** Modelás ingresos en función de educación y experiencia. Las personas con baja educación tienen ingresos bajos con poca variabilidad (casi todos ganan parecido). Las personas con alta educación tienen ingresos altos pero con enorme variabilidad (algunos ganan fortunas, otros apenas más que el promedio). Los residuos muestran un embudo: heterocedasticidad.

**¿Qué problema causa la heterocedasticidad?**
- Los coeficientes de regresión **siguen siendo insesgados** (en promedio, correctos).
- Pero los **errores estándar están mal calculados** (generalmente subestimados). Esto hace que los p-valores no sean confiables y puedas declarar significancia donde no la hay.

**Soluciones:**
- Transformar Y (logaritmo, raíz cuadrada) para estabilizar la varianza. El logaritmo es particularmente útil para datos monetarios.
- Usar errores estándar robustos (método de White/Huber) que corrigen la heterocedasticidad sin cambiar los coeficientes.
- Mínimos cuadrados ponderados (WLS): darle menos peso a las observaciones con alta varianza.

---

## Supuesto 4: Normalidad de los residuos

**Qué asume:** Los residuos del modelo siguen una distribución normal (campana de Gauss).

**Atención:** Este es el supuesto **menos crítico** de los cuatro, especialmente con muestras grandes (n > 100). El teorema central del límite nos protege: aunque los errores no sean normales, los coeficientes y sus errores estándar tienden a serlo con tamaños de muestra razonables.

**Cuándo preocuparse:** Solo cuando la no-normalidad es **extrema** (colas muy pesadas, asimetría severa) y la muestra es chica.

**Cómo detectarlo:**

1. **QQ-plot (gráfico cuantil-cuantil):** Graficás los cuantiles teóricos de una distribución normal (eje X) contra los cuantiles observados de tus residuos (eje Y). Si los residuos son normales, los puntos deben caer aproximadamente sobre la diagonal.
   - Puntos que se desvían hacia arriba en el extremo derecho: cola derecha más pesada de lo normal.
   - Puntos que se desvían hacia abajo en el extremo izquierdo: cola izquierda más pesada.
   - Curvatura en S: problema de asimetría.

2. **Histograma de residuos:** Superponer una curva normal teórica. Buscás asimetría obvia o bimodalidad.

**¿Qué causa no-normalidad?**
- **Outliers** en Y (errores muy grandes en magnitud).
- Una variable importante omitida que tiene distribución no normal.
- La verdadera relación no es lineal.

**Soluciones:**
- Transformar Y (log, raíz cuadrada) puede normalizar los residuos.
- Con muestras grandes (>100), la no-normalidad moderada no es un problema grave gracias al TCL.

---

## Outliers y valores influyentes

No todos los puntos "raros" son iguales. Hay que distinguir:

### Outliers (valores atípicos)

Un **outlier** es una observación cuyo valor de Y está muy lejos de lo que el modelo predice. Tiene un **residuo grande**. En el gráfico de residuos estandarizados, un punto con |residuo estandarizado| > 3 es sospechoso.

Los outliers pueden deberse a:
- Error de medición (alguien tipeó 1000 en vez de 100).
- Un evento excepcional (una venta anormalmente alta por un pedido especial).
- Que el modelo no capture bien ese punto porque la relación verdadera no es lineal.

### Valores influyentes

Un **valor influyente** es una observación que, si la eliminás, **cambia sustancialmente los coeficientes de la regresión**. Puede no tener un residuo particularmente grande, pero tiene valores extremos en alguna X que "apalancan" la recta.

**Distancia de Cook (Cook's Distance):** Es la métrica estándar para detectar valores influyentes. Combina el tamaño del residuo con el **leverage** (apalancamiento, qué tan extremo es el punto en el espacio de las X). Una regla común: un punto con distancia de Cook > 4/n merece investigación (donde n es el número de observaciones).

**Leverage (hat-value):** Mide qué tan lejos está una observación del centro de los datos en el espacio de las X. Puntos con alto leverage tienen el potencial de ser muy influyentes, aunque su residuo sea chico. Se detectan con la matriz hat: valores > 2(k+1)/n son altos (donde k es el número de predictores).

**Ejemplo concreto.** Imaginate 10 datos de altura y peso de estudiantes de secundaria, más un dato de un jugador de la NBA (2.16 m, 120 kg). El jugador tiene:
- **Alto leverage:** su altura está muy lejos de la media del grupo.
- **Residuo chico:** su peso es aproximadamente lo que el modelo con él incluido predice para alguien de 2.16 m.
- Pero es **altamente influyente:** si lo sacás, la pendiente de altura cambia drásticamente. Sin él, la relación altura-peso en adolescentes es más plana; con él, la recta se inclina hacia arriba.

### ¿Qué hacer con outliers e influyentes?

1. **Verificar si es un error de datos.** Si el valor es imposible (altura negativa, edad 200 años), corregilo o eliminalo (documentando la decisión).
2. **Analizar si es un evento legítimo pero excepcional.** Si una venta récord es real, el dato se queda. Podés correr la regresión con y sin el punto para ver cuánto cambian las conclusiones (análisis de sensibilidad).
3. **Si hay varios outliers en la misma dirección**, probablemente el modelo está mal especificado (falta una variable o la relación no es lineal).

---

## Gráficos de residuos parciales (partial residual plots)

Cuando tenés múltiples predictores, el gráfico simple de Xⱼ vs. Y no sirve para evaluar linealidad porque no controla por las otras variables. Ahí entran los **gráficos de residuos parciales**.

La idea: para cada predictor Xⱼ, calculás:

$$\text{ResiduoParcial} = \text{Residuo} + \beta_j \cdot X_j$$

Es decir, tomás el residuo del modelo completo y le "devolvés" el componente lineal de Xⱼ. Luego graficás ResiduoParcial contra Xⱼ.

**Interpretación:**
- Si la nube de puntos se aproxima a una recta, la relación es lineal.
- Si muestra una curva (U, S, etc.), necesitás transformar Xⱼ o agregar términos no lineales.
- Si la pendiente de la nube es cero, Xⱼ no aporta al modelo.

Este gráfico es mucho más informativo que mirar solo el scatterplot Xⱼ vs. Y.

---

## Ejemplo integrador de diagnóstico

Supongamos que modelamos el precio de casas vendidas (en miles de $) con: superficie (m²), antigüedad (años), dormitorios y dummy de piscina. Corremos la regresión y hacemos el diagnóstico:

**1. Gráfico de residuos vs. ajustados:**
- Vemos forma de embudo: los residuos son más dispersos para casas caras. **Heterocedasticidad detectada.**
- No hay curvatura obvia (buena linealidad general).
- Solución: usamos log(Precio) como variable dependiente.

**2. QQ-plot de residuos:**
- Con log(Precio) los residuos son aproximadamente normales. Sin transformación, la cola derecha era pesada.

**3. Distancia de Cook:**
- Dos propiedades tienen Cook's D > 4/1000 = 0.004. Ambas son mansiones (superficie > 500 m², precio > $2M). Las analizamos: los datos son correctos, son propiedades legítimas pero atípicas.
- Corremos la regresión sin ellas y los coeficientes no cambian sustancialmente. Decisión: las dejamos pero anotamos su presencia en el informe.

**4. VIF para multicolinealidad:**
- Superficie y dormitorios tienen VIF ≈ 3 (correlación moderada, aceptable).
- Baños tiene VIF = 6 (atención: está correlacionado con superficie).
- Decisión: eliminamos "baños" del modelo porque superficie ya captura el tamaño de la casa.

**5. Residuos parciales de antigüedad:**
- La nube muestra una ligera curvatura: casas muy viejas (>50 años) se deprecian más lento que la tendencia lineal. Agregamos antigüedad² como predictor adicional y el ajuste mejora.

**Conclusión del diagnóstico:** el modelo con log(Precio), sin baños, con antigüedad² es sustancialmente más confiable que la versión inicial ingenua.

---

## Resumen: checklist de diagnóstico

Antes de presentar cualquier resultado de regresión, verificá:

| Paso | Qué mirar | Gráfico o métrica |
|---|---|---|
| 1 | ¿Los residuos vs. ajustados no muestran patrón? | Residuos vs. Ŷ |
| 2 | ¿La varianza de residuos es constante? | Residuos vs. Ŷ (forma de embudo = problema) |
| 3 | ¿Los residuos son aproximadamente normales? | QQ-plot, histograma |
| 4 | ¿Hay observaciones con distancia de Cook alta? | Gráfico de Cook's D |
| 5 | ¿Hay predictores con VIF alto (>10)? | Matriz de correlación, VIF |
| 6 | ¿Cada predictor tiene relación lineal con Y? | Gráfico de residuos parciales |

Regla de oro: **nunca confíes en una regresión que no miraste visualmente.**

---
⬅ [Anterior: 8.3 Regresión lineal múltiple](03-regresion-lineal-multiple.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.5 Errores comunes en regresión](05-errores-comunes-en-regresion.md)


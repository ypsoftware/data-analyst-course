# 8.3: Regresión lineal múltiple

En la vida real, pocas cosas dependen de una sola variable. Tu salario no depende solamente de tus años de educación; también importan tu experiencia, tu industria, tu ubicación geográfica, tu género, tu capacidad de negociación... El peso de una persona no depende solo de su altura; también importan su edad, su sexo, su alimentación, su nivel de actividad física. Las ventas de un producto no dependen solo del gasto en publicidad; también importan el precio, la estacionalidad, las acciones de la competencia.

La **regresión lineal múltiple** extiende la regresión simple para manejar **múltiples predictores simultáneamente**. La ecuación ahora es:

$$\hat{Y} = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_k X_k$$

Donde tenés k variables predictoras (X₁, X₂, ..., Xₖ) y k coeficientes (β₁, β₂, ..., βₖ).

> ⬅ [Anterior: 8.2 Regresión lineal simple](02-regresion-lineal-simple.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.4 Diagnóstico de la regresión](04-diagnostico-de-la-regresion.md)

---

## El poder de "manteniendo lo demás constante"

La magia de la regresión múltiple está en la interpretación de cada coeficiente:

> **βⱼ es el cambio esperado en Y por cada unidad que aumenta Xⱼ, *manteniendo todas las demás variables constantes*.**

Esta frase — "manteniendo las demás constantes" o en latín ***ceteris paribus*** — es lo que hace poderosa a la regresión múltiple. Permite **aislar el efecto** de una variable, separándolo de los efectos de las otras.

**Ejemplo concreto con datos del estudio Changing Lives (3,537 adultos):**

Empecemos con una regresión simple: peso explicado solo por altura.

$$\text{PESO} = -135 + 4.5 \times \text{ALTURA (pulgadas)}$$

R² = 0.25. Cada pulgada adicional de altura se asocia con 4.5 libras más de peso, en promedio.

Ahora agreguemos más variables:

### Paso 1: Agregamos edad

$$\text{PESO} = -145 + 4.6 \times \text{ALTURA} + 0.1 \times \text{EDAD}$$

**Interpretación:** Entre personas de la misma altura, cada año adicional de edad se asocia con 0.1 libras más de peso. O sea, diez años más de edad → una libra más, *para personas igual de altas*.

### Paso 2: Agregamos sexo (variable binaria)

Para meter una variable categórica como "sexo" en la regresión, usamos una **variable dummy** (o indicadora): codificamos Mujer = 1, Hombre = 0.

$$\text{PESO} = -118 + 4.3 \times \text{ALTURA} + 0.12 \times \text{EDAD} - 4.8 \times \text{MUJER}$$

**Interpretación:**
- **Altura (β = 4.3):** Entre personas del mismo sexo y edad, cada pulgada extra de altura suma 4.3 libras.
- **Edad (β = 0.12):** Entre personas de la misma altura y sexo, un año más suma 0.12 libras.
- **Mujer (β = −4.8):** Entre personas de la misma altura y edad, las mujeres pesan en promedio 4.8 libras menos que los hombres.

Fijate cómo cambió el coeficiente de altura de 4.5 a 4.3 al agregar más variables. Esto es normal: al controlar por otros factores, la estimación del efecto "puro" de la altura se ajusta.

### Paso 3: Agregamos educación, ejercicio, pobreza y raza

El estudio Changing Lives incluye variables de nivel socioeconómico. Al agregarlas, el R² sube de 0.25 a 0.29. Sigue siendo modesto — el 71% del peso no lo explican estas variables observables — pero cada coeficiente cuenta una historia:

| Variable | Coeficiente | Interpretación (ceteris paribus) |
|---|---|---|
| Altura (pulgadas) | ~4.3 | A igual edad, sexo, educación, ejercicio y pobreza, cada pulgada suma 4.3 lb |
| Edad (años) | ~0.1 | A igual altura, sexo, etc., un año más suma 0.1 lb |
| Mujer | −4.8 | A igual altura, edad, etc., ser mujer resta 4.8 lb |
| Educación (años) | −0.7 | A igualdad de otras condiciones, cada año de educación resta 0.7 lb |
| Poca actividad física (quintil inferior) | +3.7 | Sedentarios pesan 3.7 lb más que el resto, ceteris paribus |
| Recibe cupones de alimentos (proxy de pobreza) | +5.6 | Pobres pesan 5.6 lb más, ceteris paribus |
| Afroamericano no hispano | +10.0 | Afroamericanos pesan ~10 lb más, controlando por todas las demás variables |

Ese coeficiente de +10 libras para afroamericanos es el más grande de todos. Su p-valor es ~0.000 — altamente significativo. ¿Qué significa? No que "la raza causa más peso" biológicamente, sino que hay factores no medidos asociados a la raza en EE.UU. que afectan el peso (segregación residencial, "desiertos alimentarios" sin acceso a frutas y verduras frescas, estrés crónico, etc.). La regresión no te da la respuesta, te da la **pregunta correcta para investigar**.

---

## Variables dummy: metiendo categorías en la regresión

La regresión lineal trabaja con números. ¿Cómo metemos variables categóricas como "región", "canal de venta" o "nivel educativo"? Con **variables dummy** (también llamadas indicadoras o one-hot).

**Regla:** Si una variable categórica tiene N categorías, creás N−1 variables dummy y dejás una como **categoría de referencia**. Si creás las N, caés en la **trampa de la variable dummy** (multicolinealidad perfecta).

**Ejemplo: región de ventas (Norte, Sur, Este, Oeste).**

| Región original | Dummy_Sur | Dummy_Este | Dummy_Oeste |
|---|---|---|---|
| Norte (referencia) | 0 | 0 | 0 |
| Sur | 1 | 0 | 0 |
| Este | 0 | 1 | 0 |
| Oeste | 0 | 0 | 1 |

La regresión produce:

$$\text{Ventas} = 1000 + 200 \times \text{Dummy\_Sur} - 150 \times \text{Dummy\_Este} + 50 \times \text{Dummy\_Oeste}$$

**Interpretación:**
- El intercepto (1000) es la venta promedio en el Norte (categoría de referencia).
- Sur vende 200 más que el Norte en promedio.
- Este vende 150 menos que el Norte en promedio.
- Oeste vende 50 más que el Norte en promedio.

---

## Variables de confusión (confounding)

Una **variable de confusión** (confounder) es una tercera variable que afecta tanto a X como a Y, creando una asociación espuria entre ellas si no la controlás.

**Ejemplo clásico: gasto en educación y resultados escolares.**

Si hacés una regresión simple de puntuaciones de exámenes (Y) contra gasto por alumno (X), probablemente encuentres un coeficiente positivo y significativo: a más gasto, mejores notas. Conclusión tentadora: *"invirtamos más dinero en escuelas"*.

**Pero falta una variable clave: educación de los padres (Z).**

- Padres más educados (Z↑) → viven en zonas con escuelas que gastan más (X↑) **y** tienen hijos con mejores notas (Y↑).
- Padres menos educados (Z↓) → viven en zonas con escuelas que gastan menos (X↓) **y** tienen hijos con peores notas (Y↓).

Si no incluís "educación de los padres" en el modelo, el coeficiente de "gasto por alumno" está **inflado**: está capturando el efecto del gasto **más** el efecto de tener padres educados. Estás atribuyéndole al dinero escolar algo que en realidad viene de casa.

Cuando agregás la variable de confusión al modelo, el coeficiente de X se "corrige" y refleja mejor el efecto causal (si es que lo hay).

---

## Multicolinealidad

La **multicolinealidad** ocurre cuando dos o más variables predictoras están **altamente correlacionadas entre sí**. Esto no sesga los coeficientes, pero **infla sus errores estándar**, haciendo que sea más difícil detectar significancia estadística. Los coeficientes se vuelven inestables: pequeños cambios en los datos producen grandes cambios en las estimaciones.

**Ejemplo extremo.** Imaginá que intentás predecir el salario con dos variables: "años de educación" y "años de escolaridad". Son esencialmente lo mismo. La regresión no sabe a cuál de las dos atribuirle el efecto y termina repartiéndolo de forma arbitraria y con errores estándar enormes.

**Ejemplo más sutil.** Intentás predecir la nota del SAT incluyendo "ingreso familiar" y "valor de la vivienda". Están correlacionadas (r ≈ 0.7) pero no son lo mismo. La multicolinealidad moderada infla los errores estándar de ambas pero el modelo sigue siendo útil.

**Cómo detectar multicolinealidad:**

- **Matriz de correlación entre predictores:** si dos predictores tienen |r| > 0.8, hay problema.
- **VIF (Variance Inflation Factor):** mide cuánto se infla la varianza de cada coeficiente por la multicolinealidad. Regla general: VIF > 10 es preocupante; VIF > 5 merece atención.

**Cómo tratarla:**

1. **Eliminá una de las variables correlacionadas.**
2. **Creá una variable compuesta** (ej: promedio de ingreso y valor de vivienda).
3. **Usá regularización** (Ridge/Lasso, técnicas más avanzadas fuera del alcance de este curso).
4. **No hagas nada** si solo te interesa predecir y no interpretar coeficientes individuales.

---

## Interacciones entre variables

A veces el efecto de una variable X₁ sobre Y **depende del valor** de otra variable X₂. Eso es una **interacción**.

**Ejemplo de negocio.** El efecto del gasto en publicidad sobre las ventas depende de si es temporada alta o baja:
- En temporada baja, $1,000 extra en publicidad generan $3,000 en ventas.
- En temporada alta, $1,000 extra en publicidad generan $8,000 en ventas.

El efecto **no es constante**, depende de la temporada.

Para modelar esto, agregás un **término de interacción**, que es simplemente el producto de las dos variables:

$$Y = \beta_0 + \beta_1 \cdot \text{Publicidad} + \beta_2 \cdot \text{TemporadaAlta} + \beta_3 \cdot (\text{Publicidad} \times \text{TemporadaAlta})$$

Donde TemporadaAlta es una dummy: 1 = alta, 0 = baja.

- En temporada **baja** (TemporadaAlta = 0): Y = β₀ + β₁·Publicidad. El efecto de la publicidad es β₁.
- En temporada **alta** (TemporadaAlta = 1): Y = (β₀ + β₂) + (β₁ + β₃)·Publicidad. El efecto de la publicidad es β₁ + β₃.

Si β₃ es positivo y significativo, confirmás que el retorno de la publicidad es mayor en temporada alta.

**Otro ejemplo: efecto de la experiencia laboral sobre el salario.** El efecto de un año extra de experiencia no es el mismo para alguien con estudios secundarios que para alguien con un posgrado. Incluir la interacción `Experiencia × Educación` captura esa diferencia.

---

## Ejemplo completo de negocio: predecir precio de una casa

Trabajás en una inmobiliaria y querés entender qué determina el precio de las casas. Tenés datos de 1000 propiedades vendidas:

| Variable | Tipo | Descripción |
|---|---|---|
| Precio | Y (respuesta) | Precio en miles de dólares |
| Metros² | X₁ (numérica) | Superficie construida |
| Dormitorios | X₂ (discreta) | Cantidad de dormitorios |
| Baños | X₃ (discreta) | Cantidad de baños |
| Antigüedad | X₄ (numérica) | Años desde construcción |
| Piscina | X₅ (dummy) | 1 = tiene piscina |
| Zona_A, Zona_B, Zona_C | X₆−X₈ (dummies) | Zona de la ciudad (ref: Zona_D) |

Ecuación estimada (coeficientes redondeados):

$$\text{Precio} = 50 + 3.2 \times \text{Metros}^2 + 15 \times \text{Dormitorios} + 22 \times \text{Baños} - 2.1 \times \text{Antigüedad} + 40 \times \text{Piscina}$$

**Interpretaciones para el negocio:**

| Variable | Coef. | Interpretación |
|---|---|---|
| Metros² | 3.2 | Cada m² adicional suma $3,200 al precio, ceteris paribus |
| Dormitorio | 15 | Un dormitorio extra suma $15,000, a igualdad de superficie y demás |
| Baño | 22 | Un baño extra suma $22,000 (más valioso que un dormitorio) |
| Antigüedad | −2.1 | Cada año de antigüedad descuenta $2,100 |
| Piscina | 40 | Tener piscina suma $40,000 al precio, ceteris paribus |

---

## Significancia estadística en regresión múltiple

Cada coeficiente βⱼ viene con su propio **error estándar**, **estadístico t** y **p-valor**. La hipótesis nula para cada coeficiente es:

> **H₀: βⱼ = 0** (esta variable no tiene efecto sobre Y, una vez controladas las demás).

Si el p-valor < 0.05, rechazás H₀ y concluís que la variable sí tiene un efecto significativo.

**Regla práctica:** el coeficiente debe ser al menos el doble de su error estándar para ser significativo al 5% en muestras grandes (esto es una aproximación; el umbral exacto usa la distribución t).

**Ejemplo.** Si el coeficiente de Piscina es 40 con error estándar 5, entonces t = 40/5 = 8, y el p-valor será muy bajo (significativo). Si el coeficiente fuera 40 con error estándar 35, t = 1.14, y el p-valor sería ~0.25 (no significativo): no hay evidencia suficiente para afirmar que la piscina afecte el precio, una vez controlado todo lo demás.

---

## El R² ajustado

En regresión múltiple, cada variable adicional **siempre** hace que el R² suba (o al menos no baje), aunque la variable sea puro ruido aleatorio. Esto es un problema: podés inflar artificialmente el R² agregando basura.

El **R² ajustado** penaliza la inclusión de variables innecesarias:

$$R^2_{ajustado} = 1 - \left( \frac{(1 - R^2)(n - 1)}{n - k - 1} \right)$$

Donde n es el número de observaciones y k el número de predictores. Si agregás un predictor inútil, el R² ajustado **baja**. Por eso es mejor métrica para comparar modelos con distinto número de variables.

**Ejemplo numérico.** Volvamos al modelo de precio de casas, con n = 1000 observaciones. Empezamos con 4 predictores (metros², dormitorios, baños, antigüedad) y R² = 0.780:

$$R^2_{ajustado} = 1 - \frac{(1 - 0.780)(1000 - 1)}{1000 - 4 - 1} = 1 - \frac{0.220 \times 999}{995} = 1 - 0.2210 = 0.779$$

Ahora un colega agrega una variable irrelevante — por ejemplo, el número de letras del nombre del vendedor. El R² sube apenas, a 0.781 (siempre sube o se mantiene igual, nunca baja), pero ahora k = 5:

$$R^2_{ajustado} = 1 - \frac{(1 - 0.781)(999)}{994} = 1 - 0.2203 = 0.780$$

Fijate que el R² normal subió (de 0.780 a 0.781) pero el R² ajustado prácticamente no se movió — la penalización por la variable extra casi canceló la mejora cosmética. Si en cambio agregás una variable realmente útil (por ejemplo, la zona), el R² sube más — digamos a 0.815 — y el R² ajustado sube también, a 0.813: ahí sí valió la pena el predictor adicional. La regla práctica: si el R² ajustado baja al agregar una variable, esa variable no está ganándose su lugar en el modelo.

---

## Resumen: ¿cuándo usar regresión simple vs. múltiple?

| Situación | Regresión simple | Regresión múltiple |
|---|---|---|
| Solo te interesa la relación entre X e Y, sin confusores | ✔️ OK | ❌ Innecesaria |
| Sospechás que hay variables de confusión | ❌ Riesgo de sesgo | ✔️ Controlá por ellas |
| Querés predecir Y con máxima precisión | ❌ Limitada | ✔️ Usá todos los predictores relevantes |
| Querés aislar el efecto "puro" de una variable | ❌ Imposible | ✔️ Ceteris paribus |
| Tenés muchas variables correlacionadas | — | ⚠️ Chequeá multicolinealidad |

---

En la próxima sección aprendemos a diagnosticar si nuestro modelo de regresión cumple con los supuestos necesarios para ser confiable. Porque correr una regresión es fácil; saber si es válida es lo difícil.

---
⬅ [Anterior: 8.2 Regresión lineal simple](02-regresion-lineal-simple.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.4 Diagnóstico de la regresión](04-diagnostico-de-la-regresion.md)


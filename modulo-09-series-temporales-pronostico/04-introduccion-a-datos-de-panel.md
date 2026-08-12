# 9.4: Introducción a datos de panel

Hasta ahora en este módulo trabajamos con una sola serie temporal: las ventas de una concesionaria a lo largo del tiempo. Pero en la vida real, rara vez tenés una sola serie. Lo normal es tener **muchas unidades** — clientes, productos, sucursales, países — observadas durante **varios períodos**. Esa estructura de datos se llama **datos de panel** o **datos longitudinales**.

En esta sección vas a aprender qué son los datos de panel, por qué son más útiles que las series de tiempo puras o los datos transversales puros, y qué problemas especiales hay que resolver para analizarlos correctamente.

> ⬅ [Anterior: 9.3 Modelado y pronóstico](03-modelado-y-pronostico.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.5 Práctica — series temporales en Python y Excel](05-practica-series-temporales-python-excel.md)

---

## ¿Qué son los datos de panel?

Un panel es un conjunto de datos donde **las mismas unidades se miden repetidamente** en múltiples momentos del tiempo. La estructura tiene dos dimensiones:

- **Dimensión transversal:** N unidades (personas, empresas, productos, países).
- **Dimensión temporal:** T períodos (años, trimestres, meses).

**Ejemplos de datos de panel en el mundo real:**

| Contexto | Unidades (N) | Períodos (T) |
|---|---|---|
| Encuesta electoral | 1,500 votantes | 3 olas (antes, durante, después de la elección) |
| Análisis de clientes | 50,000 clientes | 24 meses de historial de compras |
| Comparación de países | 35 países de la OCDE | 10 años de datos anuales |
| Evaluación de empleados | 200 empleados | 4 trimestres de métricas de desempeño |
| Estudio médico | 300 pacientes | 5 visitas de seguimiento |

La diferencia clave con una serie de tiempo pura es que en el panel **tenés muchas unidades**. Y la diferencia con datos transversales puros (una foto en un momento) es que en el panel **cada unidad se sigue a lo largo del tiempo**.

---

## ¿Por qué son tan valiosos los datos de panel?

Los paneles ofrecen ventajas que ni los datos transversales ni las series de tiempo pueden ofrecer por sí solos:

### 1. Controlar características no observables

Supongamos que querés saber si un programa de capacitación mejora la productividad de los empleados. Tenés datos de 200 empleados durante 4 trimestres.

Con **datos transversales** (solo el último trimestre), comparás empleados capacitados contra no capacitados. Pero los empleados que reciben capacitación quizás son los más motivados de entrada — la diferencia en productividad que ves podría deberse a la motivación, no a la capacitación.

Con **datos de panel**, podés ver la trayectoria **de cada empleado antes y después** de la capacitación. Si un empleado producía 50 unidades por trimestre y después de la capacitación produce 62, la mejora de 12 unidades es atribuible a la capacitación — porque las características personales (motivación, inteligencia, experiencia) que afectaban su productividad **ya estaban presentes** antes de la capacitación y no cambiaron.

**Cada unidad actúa como su propio control.** Esto es imposible con datos de una sola medición.

### 2. Más información, más precisión

Un panel de 500 individuos × 5 años te da 2,500 observaciones. Eso te permite:
- Estimar efectos con menor margen de error.
- Detectar cambios que serían invisibles en una sola medición.
- Distinguir entre efectos de edad, de período y de cohorte (que en un corte transversal están confundidos).

### 3. Separar cambio real de diferencias preexistentes

Volviendo al ejemplo de la capacitación: en el corte transversal, la diferencia entre capacitados y no capacitados es una mezcla de efecto real de la capacitación + diferencias preexistentes entre los grupos. El panel permite **separarlas** usando la línea de base de cada persona.

---

## Datos de panel vs. series de tiempo: una distinción práctica

| Característica | Serie de tiempo | Panel de datos |
|---|---|---|
| Unidades | 1 (o un agregado) | Muchas (N) |
| Períodos | Muchos (T grande) | Pocos (T chico, típicamente ≤ 10) |
| Objetivo | Pronosticar el futuro de la serie | Explicar diferencias entre unidades y cambios a lo largo del tiempo |
| Variable clave | El tiempo | Las características de las unidades + el tiempo |
| Modelo típico | Regresión sobre el tiempo | Regresión con variables dummy por unidad o con estructura de error compuesta |

---

## La trampa del puntaje de cambio

Uno de los errores más comunes — y más graves — al analizar datos de panel es usar **puntajes de cambio simple** como variable dependiente. Veamos por qué es un error.

Imaginemos que queremos estudiar el efecto del servicio militar sobre la confianza en las instituciones políticas. Tenemos dos mediciones (1965 y 1973) para 1,348 personas. De ellas, 328 hicieron el servicio militar entre ambas fechas.

Un analista inexperto podría pensar: "voy a calcular el cambio en confianza entre 1965 y 1973 para cada persona, y comparar el promedio de los que hicieron el servicio militar contra los que no."

$$\Delta \text{Confianza} = \text{Confianza}_{1973} - \text{Confianza}_{1965}$$

**Esto es incorrecto.** ¿Por qué? Por un fenómeno que ya viste en el Módulo 8: **regresión a la media**. El cambio (ΔY) está negativamente correlacionado con el valor inicial (Y₁). Las personas que empezaron con confianza muy alta tienden a bajar; las que empezaron con confianza muy baja tienden a subir. Esto es un artefacto estadístico, no un efecto real del servicio militar.

Si los veteranos empezaron con una confianza más alta que los no veteranos en 1965, la regresión a la media haría que su confianza "baje" más entre 1965 y 1973 **incluso si el servicio militar no tuvo ningún efecto real**. Llegarías a la conclusión opuesta a la verdad.

### La solución correcta

En lugar de usar el cambio como variable dependiente, usá la medición final controlando por la medición inicial:

$$\text{Confianza}_{1973} = \beta_0 + \beta_1 \cdot \text{Confianza}_{1965} + \beta_2 \cdot \text{Militar} + \varepsilon$$

Donde `Militar` es 1 si la persona hizo el servicio militar, 0 si no. Esto es simplemente una **regresión múltiple** como las del Módulo 8, pero con un predictor que es el valor inicial de la misma variable.

**¿Qué ganamos?**
- β₁ captura la estabilidad natural de la confianza (cuánto del valor de 1973 se explica por el valor de 1965).
- β₂ captura el efecto **puro** del servicio militar, habiendo controlado por el nivel inicial.
- La regresión a la media deja de ser un problema porque el modelo ya ajusta por Y₁.

Este enfoque — medir Y en t+1 controlando por Y en t — es la base del análisis de datos de panel con variables continuas. El puntaje de cambio (ΔY) es simplemente un caso especial donde forzás β₁ = 1.0, y casi nunca hay razón para hacer eso.

---

## Efectos fijos: la idea intuitiva

Una de las técnicas centrales del análisis de datos de panel son los **modelos de efectos fijos**. La intuición es simple y poderosa.

Volviendo al ejemplo de la capacitación de empleados: cada empleado tiene características que no cambian en el tiempo — su inteligencia innata, su ética de trabajo, su personalidad. Estas características **afectan** su productividad, pero **no las podemos medir** directamente.

Un modelo de efectos fijos resuelve esto incluyendo una variable dummy (0/1) **para cada empleado** (menos uno, para evitar la trampa de la multicolinealidad perfecta):

$$\text{Productividad}_{it} = \beta_1 \cdot \text{Capacitacion}_{it} + \alpha_i + \varepsilon_{it}$$

Donde αᵢ es el "efecto fijo" del empleado i — un número que captura todo lo que hace que ese empleado sea consistentemente más o menos productivo, independientemente del tiempo o la capacitación.

**La magia:** al incluir αᵢ, cualquier característica invariable del empleado (motivación, inteligencia, personalidad) es absorbida por ese término. El coeficiente β₁ ahora mide el efecto **puro** de la capacitación, limpio de diferencias preexistentes entre empleados.

En la práctica, ni siquiera necesitás crear las variables dummy manualmente. Podés "demeanear" los datos — restar a cada valor de cada empleado el promedio de ese empleado a lo largo del tiempo — y correr una regresión normal sobre los datos transformados. Matemáticamente es equivalente.

**Limitación de los efectos fijos:** solo podés estimar el efecto de variables **que cambian en el tiempo**. No podés incluir el género, la educación o el país de origen como predictores en un modelo de efectos fijos, porque son constantes para cada unidad y quedan absorbidas en αᵢ.

### Ejemplo numérico: por qué la regresión ingenua se equivoca de signo

Este es el punto donde más analistas se confunden, así que vale la pena verlo con números chiquitos y concretos.

Tenés dos empleados en dos trimestres:

| Empleado | Trimestre | Capacitación | Productividad |
|---|---|---|---|
| Carla (senior) | Q1 | 0 | 80 |
| Carla (senior) | Q2 | 0 | 82 |
| Diego (junior) | Q1 | 0 | 50 |
| Diego (junior) | Q2 | 1 | 60 |

**Regresión ingenua (pooled, sin efectos fijos):** comparás el promedio de productividad cuando `Capacitación = 1` contra cuando `Capacitación = 0`.

- Observaciones con capacitación = 1: solo Diego en Q2 → 60.
- Observaciones con capacitación = 0: Carla Q1 (80), Carla Q2 (82), Diego Q1 (50) → promedio = 70.7.

El coeficiente sale **negativo**: parece que la capacitación *reduce* la productividad en casi 11 puntos. Pero esto es un artefacto: Carla es simplemente más productiva que Diego en general (es senior), y como Carla nunca se capacitó, "arrastra hacia arriba" el grupo sin capacitación. La comparación mezcla el efecto de la capacitación con la diferencia de nivel entre personas.

**Con efectos fijos (demeaneando cada empleado):** a cada observación le restás el promedio de *su propio* empleado.

- Carla: media = 81 → Q1 queda en −1, Q2 queda en +1.
- Diego: media = 55 → Q1 queda en −5, Q2 queda en +5.

La variable capacitación también se demeanea. Para Diego (media de capacitación = 0.5): Q1 queda en −0.5, Q2 queda en +0.5. Para Carla, que nunca se capacitó, la variable demeaneada es 0 en ambos trimestres — no aporta información sobre la pendiente.

Con los puntos demeaneados de Diego, la pendiente es:

$$\beta_1 = \frac{5 - (-5)}{0.5 - (-0.5)} = \frac{10}{1} = 10$$

Ahora el coeficiente da **positivo**: controlando por el nivel base de cada empleado (su αᵢ), la capacitación aumenta la productividad en 10 unidades. Es el resultado opuesto al de la regresión ingenua, y es el correcto: la comparación ahora es "Diego contra sí mismo antes y después", no "Diego contra Carla".

---

## Efectos aleatorios: una alternativa

Los **modelos de efectos aleatorios** tratan las diferencias entre unidades no como parámetros fijos a estimar (αᵢ), sino como variables aleatorias con una cierta distribución.

En lugar de "el empleado #37 tiene un efecto fijo de +5.2 unidades", el modelo dice "los efectos individuales provienen de una distribución normal con media 0 y varianza σ²_α".

**¿Cuándo usar efectos fijos vs. aleatorios?**

| Usá efectos fijos cuando... | Usá efectos aleatorios cuando... |
|---|---|
| Las unidades **no son** una muestra aleatoria de una población (ej: los 35 países de la OCDE) | Las unidades **sí son** una muestra aleatoria (ej: 500 personas elegidas al azar) |
| Sospechás que las características no observables están correlacionadas con los predictores | Confiás en que las características no observables son independientes de los predictores |
| Solo te interesan los efectos de variables que cambian en el tiempo | También querés estimar el efecto de variables constantes (género, educación) |
| Tenés pocas unidades y muchos períodos (N chico, T grande) | Tenés muchas unidades y pocos períodos (N grande, T chico) |

En la práctica, los efectos fijos son la opción más común — y más segura — en análisis aplicado, porque rara vez podés garantizar que las características no observables sean independientes de los predictores.

### Contraejemplo: cuando efectos aleatorios te engaña

Imaginá que analizás las 10 sucursales de una cadena de farmacias para ver si la inversión en marketing local aumenta las ventas. Las 10 sucursales **no son una muestra aleatoria** — son las 10 que existen, elegidas históricamente por ubicación estratégica: las sucursales de zonas más pudientes reciben más inversión en marketing (porque generan más retorno) *y* también tienen ventas naturalmente más altas por el poder adquisitivo del barrio.

Si usás un modelo de **efectos aleatorios**, estás asumiendo que esas características no observadas de cada sucursal (el nivel socioeconómico del barrio) son independientes del marketing invertido. Acá no lo son: barrios pudientes → más marketing y más ventas de base. El modelo de efectos aleatorios va a atribuirle al marketing parte del efecto que en realidad viene del barrio, **inflando el coeficiente**.

Con **efectos fijos**, cada sucursal es su propio control: el modelo compara la sucursal del Barrio X consigo misma en distintos meses, así que el nivel socioeconómico (constante en el tiempo) queda absorbido en αᵢ y no contamina el coeficiente del marketing.

**Regla práctica para decidir:** si sospechás (como en este caso) que las características no observadas de las unidades están correlacionadas con tus predictores, usá efectos fijos. Existe una prueba formal para esto — el **test de Hausman** — que compara las estimaciones de ambos modelos: si difieren mucho, es señal de que efectos aleatorios está sesgado y deberías quedarte con efectos fijos.

---

## Autocorrelación: el problema silencioso de los datos de panel

En la sección 9.2 vimos que las series temporales tienen observaciones autocorrelacionadas: el valor de hoy se parece al de ayer. En datos de panel, este problema no desaparece — solo se vuelve más complejo.

Cuando corrés una regresión con datos de panel y tus errores están autocorrelacionados, pasan dos cosas:

### 1. Si tu modelo NO incluye la variable dependiente rezagada

El error estándar de tus coeficientes está **mal calculado** (generalmente subestimado). Esto significa que:
- Tu R² parece más alto de lo que realmente es.
- Tus pruebas t y F sugieren significancia donde no la hay.
- **Atribuís importancia a variables que en realidad no son relevantes.**

### 2. Si tu modelo SÍ incluye la variable dependiente rezagada

El caso más común en paneles. Por ejemplo:

$$Y_{it} = \beta_0 + \beta_1 \cdot Y_{i,t-1} + \beta_2 \cdot X_{it} + \varepsilon_{it}$$

Si los errores ε están autocorrelacionados **y además incluiste Y rezagada como predictor**, la regresión por mínimos cuadrados (OLS) es **sesgada sin importar el tamaño de la muestra**. El coeficiente β₁ va a estar sistemáticamente equivocado. Con autocorrelación positiva, β₁ se infla. Con autocorrelación negativa (que suele indicar error de medición), β₁ se subestima.

**¿Cómo se resuelve?** Con variables instrumentales (2SLS). La idea: encontrá una variable Z que esté correlacionada con Y_{t-1} pero no con el error ε_t, y usala como "instrumento" para estimar β₁ correctamente. Esto está en el territorio de la econometría avanzada y no lo profundizamos en este curso.

**Ejemplo intuitivo del sesgo.** Supongamos que modelás el gasto mensual de un cliente en función de su gasto del mes anterior: `Gasto_t = β₀ + β₁·Gasto_{t-1} + ε_t`. Si un cliente tuvo un mes excepcionalmente alto de gasto por una razón que persiste varios meses (por ejemplo, se mudó y está equipando su casa nueva), ese "impulso" queda en el error ε de varios meses consecutivos — el error está autocorrelacionado positivamente. Como `Gasto_{t-1}` ya está inflado por ese mismo impulso, y el error del período actual también lo está, el modelo confunde parte de la persistencia real con el coeficiente β₁, que sale **más alto** de lo que debería (por ejemplo, estimás β₁ = 0.85 cuando el verdadero valor es 0.60). El modelo te hace creer que el gasto es más "pegajoso" mes a mes de lo que realmente es, porque le está atribuyendo a la inercia del gasto algo que en realidad es un evento temporal que se está desvaneciendo.

**Lo que sí necesitás saber como analista:**
1. Si tus residuos muestran patrones (no son ruido blanco), tu modelo tiene problemas.
2. Si usás la variable dependiente rezagada como predictor, los errores estándar de OLS son sospechosos.
3. Ante la duda, compará tus resultados con un modelo más simple y verificá que las conclusiones de negocio no cambien radicalmente. Si un coeficiente pasa de significativo a no significativo según el método, ese hallazgo es frágil y no deberías tomar decisiones basadas en él.

---

## Error de medición en datos de panel

Otro problema clásico: las variables que medimos no son perfectas. Toda medición tiene error. En datos de panel, esto es particularmente grave porque:

$$x_{\text{observado}} = X_{\text{verdadero}} + \varepsilon$$

Donde ε es el error de medición, ruido aleatorio que se suma al valor real.

**Consecuencia para la regresión:** si una variable predictora tiene error de medición, el coeficiente estimado por OLS sufre **sesgo hacia cero** (*attenuation bias*). El efecto estimado es más chico (en valor absoluto) que el efecto real. Cuanto más ruidosa es la medición, más se atenúa el coeficiente.

**Ejemplo.** Querés medir el efecto de las horas de estudio sobre la nota. Pero las horas de estudio las reportan los alumnos de memoria, y se equivocan. Si el error de medición es grande (los alumnos reportan cualquier cosa), podrías concluir que estudiar no afecta la nota, cuando en realidad sí afecta — solo que mediste mal la variable.

**En el contexto de datos de negocio**, esto es relevante cuando usás encuestas de clientes (NPS, satisfacción), datos auto-reportados (horas trabajadas en una planilla), o cualquier variable que provenga de un proceso de medición imperfecto.

---

## La ecuación fundamental de la confiabilidad

En medición, la **confiabilidad** ρ de una variable es:

$$\rho = \frac{\text{Varianza del valor verdadero}}{\text{Varianza del valor observado}} = \frac{\sigma^2_X}{\sigma^2_X + \sigma^2_\varepsilon}$$

Cuanto más error de medición (σ²_ε grande), menor es la confiabilidad. La confiabilidad máxima es 1 (medición perfecta) y la mínima es 0 (todo es ruido).

En datos de panel, si medís la misma variable tres veces (tres olas), podés **estimar la confiabilidad** usando el modelo de Wiley y Wiley. La intuición: si una variable es muy estable en el tiempo (las personas reportan lo mismo una y otra vez), y sin embargo las correlaciones entre olas son menores a 1, la diferencia se debe al error de medición. El modelo separa la estabilidad real de la atenuación por error.

**Ejemplo del mundo real.** En encuestas electorales, la identificación partidaria ("¿con qué partido te identificás?") medida en tres años consecutivos muestra correlaciones de ~0.80 entre años. El modelo de Wiley-Wiley estima que la **confiabilidad** de la medición es de ~0.87-0.91 — bastante alta. Y la **estabilidad real** de la identificación partidaria entre años es de ~0.93-0.98 — muy alta. Es decir, la gente casi no cambia de partido, y lo poco que parece cambiar es en parte error de medición.

---

## Seguimiento de cohortes: una aplicación práctica

Una aplicación directa de los datos de panel que vas a encontrar a menudo como analista de negocio es el **seguimiento de cohortes**.

Una **cohorte** es un grupo de unidades que comparten una característica en común definida en el tiempo. Por ejemplo:
- Clientes que se registraron en enero de 2024 (cohorte de adquisición).
- Empleados contratados en Q3 2023 (cohorte de contratación).
- Estudiantes que ingresaron en 2020 (cohorte de ingreso).

Con datos de panel, seguís a cada cohorte mes a mes y medís:
- **Retención:** ¿qué porcentaje de la cohorte sigue activa después de 3, 6, 12 meses?
- **Valor acumulado:** ¿cuánto gastó la cohorte en total?
- **Tasa de abandono (churn):** ¿a qué ritmo se van los clientes?

**Ejemplo concreto.** Una empresa SaaS tiene 3 cohortes de clientes (enero, febrero y marzo de 2024). Cada mes medís el MRR (ingreso recurrente mensual) de los clientes que siguen activos:

| Mes desde registro | Cohorte Ene | Cohorte Feb | Cohorte Mar |
|---|---|---|---|
| 0 (mes de registro) | $10,000 | $8,500 | $12,000 |
| 1 | $9,200 | $7,800 | $11,000 |
| 2 | $8,500 | $7,200 | — |
| 3 | $7,900 | — | — |

La cohorte de enero empieza más fuerte pero decae igual que las otras — tal vez el problema es el producto, no la adquisición. La cohorte de marzo retiene mejor — ¿cambiamos algo en el onboarding en marzo? El panel te permite **separar el efecto del tiempo calendario del efecto de la madurez de la cohorte**.

---

## Resumen

1. Los **datos de panel** combinan la dimensión transversal (muchas unidades) con la temporal (varios períodos). Cada unidad es su propio control.
2. **Nunca uses el puntaje de cambio simple** (ΔY = Y₂ − Y₁) como variable dependiente. Usá Y₂ controlando por Y₁ en una regresión múltiple.
3. **Efectos fijos** controlan características no observables invariantes de cada unidad. Son la herramienta estándar para inferencia causal con datos de panel.
4. La **autocorrelación** en los residuos subestima los errores estándar y puede sesgar los coeficientes. Siempre inspeccioná los residuos gráficamente.
5. El **error de medición** en predictores causa sesgo hacia cero (el efecto estimado es más chico que el real).
6. Las **cohortes** son una aplicación natural del análisis de panel en negocio: te permiten comparar cómo evolucionan distintos grupos de clientes a lo largo del tiempo.

En la próxima sección, ponés todo esto en práctica con Python y Excel.

---
⬅ [Anterior: 9.3 Modelado y pronóstico](03-modelado-y-pronostico.md) &nbsp; | &nbsp; ▶ [Siguiente: 9.5 Práctica — series temporales en Python y Excel](05-practica-series-temporales-python-excel.md)


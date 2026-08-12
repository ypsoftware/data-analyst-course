# Test de autoevaluación — Módulo 9: Series temporales y pronóstico de negocio

**Instrucciones:** 20 preguntas de selección múltiple. Cada pregunta tiene una sola respuesta correcta. Las preguntas verifican comprensión real, no memorización. Al pie de cada pregunta se indica la sección de referencia.

> ⬅ [Volver a 9.5 Práctica — series temporales en Python y Excel](05-practica-series-temporales-python-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

## Sección 9.1 — Exploración y limpieza de series temporales

**1.** ¿Por qué es necesario convertir las fechas a `datetime64` al cargar una serie temporal con pandas?

A) Para que las fechas ocupen menos memoria.
B) Para que pandas pueda ordenar las filas automáticamente.
C) Para que pandas trate las fechas como una secuencia temporal real y no como texto, permitiendo operaciones como re-muestreo, diferencias temporales y gráficos correctos.
D) Porque `read_csv` no puede leer columnas que contengan texto.

> Referencia: 9.1 — Cargar una serie temporal e inspeccionarla

---

**2.** Tenés una serie de ventas mensuales con 120 registros. Al verificar el rango de fechas esperado, detectás que faltan 3 meses. ¿Cuál es la mejor opción para tratarlos?

A) Eliminar todas las filas con fechas faltantes y trabajar con 117 registros.
B) Rellenar los meses faltantes con cero ventas.
C) Rellenar los meses faltantes interpolando linealmente entre los meses vecinos.
D) Dejarlos como están; los algoritmos de series temporales ignoran los NaN automáticamente.

> Referencia: 9.1 — Agujeros en la serie

---

**3.** ¿Por qué se recomienda usar ventanas móviles en lugar del rango intercuartílico global para detectar valores atípicos en series temporales?

A) Porque las ventanas móviles son más rápidas computacionalmente.
B) Porque un valor que hoy es atípico podría ser normal dentro de dos años si la serie tiene tendencia creciente, y la ventana móvil juzga cada dato en su contexto temporal local.
C) Porque el IQR no funciona con más de 100 observaciones.
D) Porque las ventanas móviles eliminan la necesidad de limpiar los datos.

> Referencia: 9.1 — Valores atípicos en contexto temporal

---

**4.** ¿Qué información se pierde al reemplazar las fechas por una variable numérica `periodo` (0, 1, 2, ...)?

A) La capacidad de graficar la serie.
B) La información sobre la distancia real entre observaciones y sobre en qué mes/año específico ocurre cada valor.
C) La tendencia de la serie.
D) La capacidad de calcular medias móviles.

> Referencia: 9.1 — El índice numérico: cuando la fecha estorba

---

## Sección 9.2 — Descomposición de series temporales

**5.** Una serie de ventas trimestrales muestra picos que se repiten cada 4 trimestres y cuya amplitud (distancia entre el pico y la tendencia) se duplica a lo largo de 10 años porque el negocio creció mucho. ¿Qué modelo de descomposición es más adecuado?

A) Aditivo, porque la estacionalidad es siempre igual.
B) Multiplicativo, porque la amplitud estacional crece proporcionalmente con la tendencia.
C) Lineal, porque la tendencia es recta.
D) Ninguno; en ese caso no se puede descomponer la serie.

> Referencia: 9.2 — Los dos modelos de descomposición

---

**6.** ¿Por qué se usa una media móvil de 12 meses (k=12) para extraer la tendencia de una serie mensual con estacionalidad anual?

A) Porque 12 es un número par, lo que facilita el centrado.
B) Porque 12 meses cubren exactamente un ciclo estacional completo, anulando la estacionalidad y dejando solo la tendencia.
C) Porque con menos de 12 meses el cálculo es demasiado ruidoso.
D) Porque `statsmodels` solo acepta k=12 para datos mensuales.

> Referencia: 9.2 — Extraer la tendencia: suavizado por media móvil

---

**7.** ¿Qué diferencia hay entre estacionalidad y ciclo en una serie temporal?

A) Son lo mismo; los términos son intercambiables.
B) La estacionalidad es lo que queda después de sacar la tendencia; el ciclo es la tendencia.
C) La estacionalidad tiene duración fija y conocida (ej: 12 meses) y se repite regularmente; el ciclo tiene duración variable e impredecible asociada a factores económicos.
D) El ciclo está dentro de la estacionalidad; el ciclo es una parte de la estacionalidad.

> Referencia: 9.2 — Estacionalidad vs. ciclos: no son lo mismo

---

**8.** Después de descomponer una serie, los residuos muestran una tendencia clara (suben sistemáticamente de izquierda a derecha). ¿Qué indica esto?

A) Que el modelo de descomposición es perfecto; los residuos siempre tienen tendencia.
B) Que la descomposición no fue exitosa porque la tendencia estimada no capturó todo el movimiento de largo plazo.
C) Que la estacionalidad está bien estimada.
D) Que los datos originales no tenían estacionalidad.

> Referencia: 9.2 — El residuo: lo que el modelo no puede explicar

---

## Sección 9.3 — Modelado y pronóstico

**9.** Un modelo de solo tendencia (regresión sobre `periodo`) aplicado a datos de ventas mensuales de juguetes produce un RMSE mucho mayor que el MAE. ¿Qué sugiere esto?

A) Que el modelo es muy preciso.
B) Que hay unos pocos meses donde el error es muy grande (probablemente los picos estacionales que el modelo no captura), y por eso el RMSE — que penaliza más los errores grandes — es mayor que el MAE.
C) Que el MAE está mal calculado.
D) Que conviene eliminar la tendencia y usar solo estacionalidad.

> Referencia: 9.3 — Métricas de error para pronóstico

---

**10.** ¿Cuál es la función de los términos `sin(2π·t/12)` y `cos(2π·t/12)` en un modelo de regresión para pronóstico?

A) Eliminar la tendencia de la serie.
B) Permitir que la regresión capture una oscilación de período 12 (estacionalidad anual), pudiendo desplazar la onda al mes que los datos indiquen mediante la combinación de ambos términos.
C) Hacer que el modelo entrene más rápido.
D) Reducir el número de predictores necesarios.

> Referencia: 9.3 — Capturar la estacionalidad con términos trigonométricos

---

**11.** ¿Por qué no se debe usar división aleatoria para separar entrenamiento y prueba en series temporales?

A) Porque la división aleatoria tarda más computacionalmente.
B) Porque al mezclar las filas, el modelo podría "ver el futuro" durante el entrenamiento, lo cual es irreal y produce una evaluación demasiado optimista.
C) Porque sklearn no soporta división aleatoria.
D) Porque los datos temporales no se pueden dividir de ninguna manera.

> Referencia: 9.3 — División temporal: entrenamiento y prueba

---

**12.** Un modelo con 9 predictores (incluyendo términos polinomiales de alto grado) tiene RMSE de entrenamiento = 2,610 pero RMSE de prueba = 6,006. ¿Qué explica esta diferencia?

A) Los datos de prueba son de peor calidad que los de entrenamiento.
B) El modelo está **sobreajustado**: memorizó el ruido de los datos de entrenamiento en lugar de aprender los patrones reales, y por eso predice mal datos que no ha visto.
C) El RMSE de entrenamiento está mal calculado.
D) Nueve predictores son insuficientes; se necesitan más.

> Referencia: 9.3 — El peligro de evaluar con los mismos datos de entrenamiento

---

**13.** ¿Qué significa, en términos prácticos, un RMSE de prueba de 3,500 autos para un pronóstico puntual de 22,000?

A) Que el pronóstico de 22,000 es exacto con 95% de confianza.
B) Que la predicción es inútil.
C) Que si bien el valor esperado es 22,000, aproximadamente el 68% de los resultados reales deberían caer entre 18,500 y 25,500.
D) Que el modelo no sirve porque el RMSE es mayor a cero.

> Referencia: 9.3 — Pronosticar el futuro

---

**14.** ¿Cuál de las siguientes NO es una limitación del pronóstico con regresión?

A) Asume que el futuro se parece al pasado.
B) No puede predecir eventos estructurales que nunca ocurrieron en los datos de entrenamiento.
C) La incertidumbre crece con el horizonte de pronóstico.
D) La regresión siempre sobreajusta cuando se usan más de 3 predictores.

> Referencia: 9.3 — Limitaciones del pronóstico con regresión

---

## Sección 9.4 — Introducción a datos de panel

**15.** ¿Cuál es la principal ventaja de los datos de panel sobre los datos transversales puros?

A) Los datos de panel ocupan menos espacio en disco.
B) Permiten controlar características no observables de cada unidad que no cambian en el tiempo, porque cada unidad actúa como su propio control.
C) Los datos de panel no tienen valores faltantes.
D) Los datos de panel siempre tienen más filas que los datos transversales.

> Referencia: 9.4 — ¿Por qué son tan valiosos los datos de panel?

---

**16.** Querés medir el efecto de un programa de capacitación sobre la productividad. Mediste la productividad antes y después de la capacitación para 200 empleados. ¿Por qué es incorrecto calcular simplemente Δ = Prod_después − Prod_antes y comparar el promedio de los capacitados vs. no capacitados?

A) Porque 200 empleados es una muestra muy chica.
B) Por la regresión a la media: los que empezaron con productividad muy alta tienden a bajar y los que empezaron muy baja tienden a subir, independientemente de la capacitación. Si los grupos difieren en su nivel inicial, este efecto contamina la comparación.
C) Porque la productividad no se puede medir en números.
D) Porque Δ siempre es cero en promedio.

> Referencia: 9.4 — La trampa del puntaje de cambio

---

**17.** ¿Cuál es la ecuación correcta para estimar el efecto de una intervención usando datos de panel con dos mediciones?

A) ΔY = β₀ + β₁ × Intervención + ε
B) Y₁ = β₀ + β₁ × Y₂ + ε
C) Y₂ = β₀ + β₁ × Y₁ + β₂ × Intervención + ε
D) Y₂ = β₀ + β₁ × (Y₂ − Y₁) + ε

> Referencia: 9.4 — La solución correcta

---

**18.** ¿Por qué un modelo de efectos fijos no puede estimar el efecto de variables que no cambian en el tiempo (como el género o el país de origen)?

A) Porque esas variables no son importantes.
B) Porque el efecto fijo αᵢ de cada unidad absorbe todas las características invariantes, incluida la variable constante, y el modelo no puede separar una de la otra.
C) Porque los modelos de efectos fijos solo funcionan con más de 3 períodos.
D) Porque el género y el país de origen no afectan a las variables dependientes.

> Referencia: 9.4 — Efectos fijos: la idea intuitiva

---

**19.** ¿Qué consecuencia tiene la autocorrelación en los residuos de un modelo de datos de panel que incluye la variable dependiente rezagada como predictor?

A) Ninguna; la autocorrelación no afecta a los paneles.
B) El R² se vuelve negativo.
C) Los coeficientes estimados por OLS son sesgados (sistemáticamente incorrectos) sin importar el tamaño de la muestra.
D) El modelo se vuelve más preciso.

> Referencia: 9.4 — Autocorrelación: el problema silencioso de los datos de panel

---

**20.** En un análisis de cohortes de una empresa SaaS, la cohorte de febrero 2024 pierde MRR mucho más rápido que la cohorte de enero 2024 (ambas medidas desde su mes de registro). ¿Qué pregunta de negocio deberías hacerte primero?

A) ¿El producto es malo?
B) ¿Necesitamos más clientes?
C) ¿Hubo algún cambio en el proceso de adquisición, en el perfil de clientes captados o en el producto entre enero y febrero que explique por qué esta cohorte se comporta distinto?
D) ¿Debemos cerrar la empresa?

> Referencia: 9.4 — Seguimiento de cohortes: una aplicación práctica

---
⬅ [Volver a 9.5 Práctica — series temporales en Python y Excel](05-practica-series-temporales-python-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)


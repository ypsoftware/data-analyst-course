# Respuestas — Módulo 9: Series temporales y pronóstico de negocio

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-exploracion-y-limpieza-de-series-temporales.md)

| # | Respuesta | Sección | Explicación breve |
|---|---|---|---|
| 1 | **c** | 9.1 | Las fechas como texto (`object`) no permiten operaciones temporales. Convertir a `datetime64` habilita re-muestreo, diferencias, gráficos con eje de tiempo correcto y todas las funciones de series temporales. |
| 2 | **c** | 9.1 | Interpolar estima los valores faltantes a partir de los vecinos y mantiene la regularidad de la frecuencia. Eliminar filas rompe la continuidad temporal. Rellenar con cero es inventar información falsa (cero ≠ dato desconocido). |
| 3 | **b** | 9.1 | En series con tendencia, los valores crecen naturalmente. Lo que es atípico contra toda la historia puede ser normal contra los meses recientes. La ventana móvil compara cada dato contra su entorno temporal inmediato. |
| 4 | **b** | 9.1 | `periodo` es solo un contador (0, 1, 2...). Pierde la noción de año, mes, y la distancia exacta entre fechas. Para el modelo de regresión esto no importa, pero la información calendárica exacta se pierde. |
| 5 | **b** | 9.2 | Cuando la amplitud estacional crece con la tendencia, el modelo multiplicativo (Y = T × E × R) es el adecuado. En el aditivo, la amplitud sería constante en valor absoluto. |
| 6 | **b** | 9.2 | Cada 12 meses se completa un ciclo estacional anual completo. Al promediar 12 meses juntos, los picos y valles dentro del año se cancelan mutuamente, y lo que sobrevive es la tendencia pura. |
| 7 | **c** | 9.2 | La estacionalidad es calendárica y predecible (cada diciembre, cada lunes). El ciclo es económico y de duración variable (recesión cada 5-10 años). Son conceptos distintos. |
| 8 | **b** | 9.2 | Si los residuos tienen una tendencia visible, significa que la tendencia estimada fue insuficiente — quedó estructura de largo plazo sin capturar. Un residuo bien comportado debe oscilar alrededor de cero sin patrón. |
| 9 | **b** | 9.3 | RMSE penaliza más los errores grandes (por el cuadrado). Si RMSE >> MAE, hay algunos errores muy groseros. En ventas con estacionalidad, esos errores grandes suelen ser los meses de pico/valle estacional que el modelo simple ignora. |
| 10 | **b** | 9.3 | Seno y coseno son ondas desfasadas 90°. Usando ambos, la regresión puede ajustar cualquier fase (el pico puede caer en cualquier mes), y la magnitud de los coeficientes determina la amplitud de la oscilación estacional. |
| 11 | **b** | 9.3 | En la vida real, cuando pronosticás, solo conocés el pasado. Una división aleatoria mezcla pasado y futuro, permitiendo que el modelo "vea" datos que en la práctica no tendría. La división debe ser cronológica: entrenar con lo anterior, probar con lo posterior. |
| 12 | **b** | 9.3 | El sobreajuste ocurre cuando un modelo demasiado complejo memoriza el ruido de entrenamiento. Ese ruido no se repite en datos nuevos, y el modelo falla. El modelo trigonométrico (3 vars) es más simple y generaliza mejor. |
| 13 | **c** | 9.3 | Aproximadamente el 68% de los valores reales caen dentro de pronóstico ± 1 RMSE (asumiendo errores normalmente distribuidos). El pronóstico puntual es el centro esperado; el RMSE cuantifica la incertidumbre alrededor de ese centro. |
| 14 | **d** | 9.3 | La regresión no "siempre" sobreajusta con más de 3 predictores; el sobreajuste depende de si los predictores extra capturan señal real o ruido. Las opciones a, b y c son limitaciones reales del pronóstico con regresión. |
| 15 | **b** | 9.4 | La capacidad de controlar características no observables invariantes en el tiempo es la ventaja distintiva de los paneles. Cada unidad actúa como su propio control, eliminando sesgos por diferencias preexistentes. |
| 16 | **b** | 9.4 | La regresión a la media es un artefacto estadístico: valores extremos en t=1 tienden a acercarse a la media en t=2. El puntaje de cambio (ΔY) está negativamente correlacionado con Y₁. Si los grupos difieren en su nivel inicial, este efecto distorsiona la comparación. |
| 17 | **c** | 9.4 | La forma correcta es Y₂ = β₀ + β₁·Y₁ + β₂·Intervención + ε. Al incluir Y₁ como control, β₂ mide el efecto puro de la intervención libre del sesgo de regresión a la media. |
| 18 | **b** | 9.4 | Los efectos fijos absorben toda la variación entre unidades que es constante en el tiempo. Una variable como "género" no cambia para una misma persona: es colineal con el efecto fijo y el modelo no puede distinguirlos. |
| 19 | **c** | 9.4 | Con variable dependiente rezagada + errores autocorrelacionados, OLS produce estimaciones sesgadas sin importar N. La solución requiere variables instrumentales (2SLS). Si la autocorrelación es positiva, β₁ se infla; si es negativa (error de medición), se subestima. |
| 20 | **c** | 9.4 | Antes de sacar conclusiones sobre el producto, primero investigá qué cambió entre enero y febrero: ¿cambió el canal de adquisición? ¿el perfil del cliente? ¿el proceso de onboarding? La diferencia entre cohortes es una señal para profundizar, no una conclusión. |

---
⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-exploracion-y-limpieza-de-series-temporales.md)


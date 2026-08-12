# RESPUESTAS — Módulo 7: Pruebas de hipótesis y experimentación

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-el-marco-de-la-prueba-de-hipotesis.md)

| Pregunta | Respuesta correcta | Explicación breve |
|---|---|---|
| 1 | **C** | H₀ es la hipótesis de "no efecto": el resultado observado se debe al azar. H₁ es la que plantea que sí hay una diferencia real. |
| 2 | **B** | El p-valor es P(datos | H₀), no P(H₀ | datos). Es la probabilidad de observar un resultado así de extremo si H₀ fuese cierta. |
| 3 | **D** | Error tipo I = rechazar H₀ cuando H₀ es verdadera (falso positivo). Error tipo II = no rechazar H₀ cuando H₀ es falsa (falso negativo). |
| 4 | **B** | Potencia = 1 − β = probabilidad de detectar un efecto real cuando existe. Depende del tamaño del efecto, la muestra y α. |
| 5 | **B** | La permutación mezcla las etiquetas para simular qué pasaría si H₀ fuera cierta (no hay diferencia real entre grupos). |
| 6 | **B** | Bootstrap estima intervalos de confianza (precisión de estimaciones); la permutación calcula p-valores (prueba de hipótesis). |
| 7 | **C** | La prueba pareada se usa cuando hay dependencia natural entre pares de observaciones (mismo sujeto medido dos veces, gemelos, pares apareados). |
| 8 | **B** | ANOVA significativo dice "al menos un grupo difiere". Para saber cuáles, necesitás pruebas post-hoc como Tukey HSD. |
| 9 | **B** | F = variabilidad_entre_grupos / variabilidad_dentro_de_grupos. Si los grupos son distintos, F es grande (> 1). |
| 10 | **C** | Chi-cuadrado de independencia prueba si dos variables categóricas están asociadas. Para variables numéricas se usa t-test o ANOVA. |
| 11 | **C** | P(al menos un falso positivo) = 1 − 0.95²⁰ ≈ 0.642 = 64.2%. Con muchas pruebas, los falsos positivos son casi inevitables. |
| 12 | **C** | Bonferroni divide α entre m. Con muchas pruebas, el umbral se vuelve tan bajo que es muy difícil detectar efectos reales (pierde potencia). |
| 13 | **B** | FDR controla la proporción esperada de descubrimientos falsos. BH es menos conservador que Bonferroni (controla proporción, no probabilidad de al menos uno). |
| 14 | **B** | La aleatorización iguala las características de ambos grupos en valor esperado, eliminando el sesgo de selección y la confusión. |
| 15 | **A** | Un test A/A manda el mismo tratamiento a ambos grupos. Si encontrás diferencias significativas, tu infraestructura de experimentación tiene un bug. |
| 16 | **B** | La ley de Twyman advierte que los datos extremos o sorprendentes suelen ser errores de medición, no fenómenos reales. |
| 17 | **B** | Significancia estadística (p < 0.05) no implica importancia práctica. Una mejora de 0.001 pp puede ser significativa con muestra enorme pero irrelevante para el negocio. |
| 18 | **A** | DiD compara el cambio pre/post en el grupo tratado vs. el cambio pre/post en un grupo de control no tratado, aislando el efecto del tratamiento. |
| 19 | **B** | No podemos ver el mismo individuo en dos realidades paralelas (con y sin tratamiento). Toda inferencia causal intenta estimar ese contrafactual. |
| 20 | **C** | Una VI afecta la probabilidad de recibir el tratamiento pero no el resultado directamente. Es como un "experimento natural" que permite estimar causalidad. |

---
⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-el-marco-de-la-prueba-de-hipotesis.md)


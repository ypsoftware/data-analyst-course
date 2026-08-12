# 7.7: Práctica — pruebas de hipótesis en Python

Llegó el momento de ensuciarte las manos. En esta práctica vas a ejecutar todo lo que aprendiste: pruebas t, ANOVA, chi-cuadrado, permutación, test A/B completo y corrección por pruebas múltiples.

**Objetivo:** al terminar esta práctica, debés poder tomar un dataset, plantear una hipótesis, ejecutar la prueba correcta e interpretar el resultado en lenguaje de negocio.

**Preparación.** Abrí tu Jupyter Notebook o editor de Python y ejecutá este bloque inicial:

```python
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.power import zt_ind_solve_power
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.stats.proportion import proportion_confint
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)
```

> ⬅ [Anterior: 7.6 Evaluación de programas e inferencia causal](06-evaluacion-de-programas-e-inferencia-causal.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.8 Práctica — pruebas en Excel](08-practica-pruebas-excel.md)

---

## Ejercicio 1: Prueba t para muestras independientes

**Contexto.** Una empresa de delivery tiene dos centros de distribución. Quiere saber si el tiempo de entrega promedio difiere entre ellos. Se midieron 30 entregas en cada centro.

```python
# Datos: tiempo de entrega en minutos
centro_este = [28, 32, 25, 35, 30, 27, 33, 29, 31, 26, 34, 28, 30, 27, 35,
               29, 32, 26, 33, 28, 31, 27, 34, 30, 25, 32, 29, 33, 28, 31]
centro_oeste = [22, 25, 19, 27, 23, 20, 26, 22, 24, 21, 28, 23, 20, 26, 22,
                24, 19, 27, 23, 21, 25, 22, 26, 20, 24, 23, 27, 21, 25, 22]
```

**Consignas:**

1. Calculá la media y desviación estándar de cada centro.
2. Planteá H₀ y H₁.
3. Ejecutá una prueba t para muestras independientes.
4. ¿Rechazás H₀ al nivel 0.05? ¿Qué significa para el negocio?
5. Repetí la prueba con la variante de Welch (`equal_var=False`). ¿Cambia la conclusión?
6. Generá un boxplot comparativo de ambos centros.

**Verificación.** El este debería ser más lento (media ~30 min) que el oeste (media ~23 min). El p-valor debería ser < 0.001. La conclusión de negocio: el centro oeste es consistentemente más rápido; investigá qué prácticas operativas podés replicar en el este.

---

## Ejercicio 2: Prueba t pareada

**Contexto.** Diez empleados hicieron un curso de Excel. Se midió su productividad (tareas completadas por día) antes y después del curso.

```python
productividad_antes = np.array([15, 12, 18, 10, 14, 16, 11, 13, 17, 12])
productividad_despues = np.array([18, 14, 22, 13, 18, 20, 15, 16, 21, 16])
```

**Consignas:**

1. Calculá la diferencia promedio (después − antes) para cada empleado.
2. Ejecutá una prueba t pareada.
3. Calculá un intervalo de confianza del 95% para la mejora promedio.
4. ¿El curso fue efectivo? Fundamentá con el p-valor y el tamaño del efecto.
5. ¿Por qué usamos prueba pareada y no independiente en este caso?

**Verificación.** La mejora promedio debería rondar 3.5 tareas/día, con p-valor < 0.001. El IC 95% debería estar completamente por encima de cero.

---

## Ejercicio 3: ANOVA de una vía

**Contexto.** Tres versiones de la página de checkout (A, B, C) se prueban para medir el tiempo que tarda un cliente en completar la compra. Se registraron 15 tiempos por versión.

```python
checkout_a = [85, 92, 78, 95, 88, 82, 90, 87, 93, 84, 91, 86, 89, 83, 94]
checkout_b = [72, 68, 75, 70, 77, 73, 69, 76, 71, 74, 78, 72, 70, 75, 73]
checkout_c = [60, 58, 63, 55, 62, 59, 64, 57, 61, 60, 58, 63, 56, 62, 59]
```

**Consignas:**

1. Calculá la media de cada versión.
2. Ejecutá un ANOVA de una vía con `f_oneway`.
3. Generá un boxplot de los tres grupos.
4. Si el ANOVA es significativo, ejecutá la prueba post-hoc de Tukey para saber cuáles difieren.
5. ¿Qué versión de checkout recomendás y por qué?

**Verificación.** El ANOVA debería dar p-valor < 0.001. Tukey debería mostrar que **los tres grupos difieren entre sí**. La versión C es la más rápida (~60 s), B es intermedia (~73 s) y A es la más lenta (~88 s). Recomendación: adoptar C y considerar probar nuevas variantes que se le parezcan.

---

## Ejercicio 4: Prueba chi-cuadrado

**Contexto.** Una cadena de tiendas quiere saber si la preferencia de medio de pago (efectivo, débito, crédito) es independiente de la sucursal. Se relevaron 500 transacciones en 3 sucursales.

```python
# Tabla de contingencia: filas = sucursales, columnas = [efectivo, débito, crédito]
tabla_pagos = np.array([
    [120, 80, 50],   # Sucursal Norte
    [30, 100, 120],  # Sucursal Centro
    [60, 70, 70]     # Sucursal Sur
])
```

**Consignas:**

1. Convertí la tabla a porcentajes por fila para visualizar patrones.
2. Ejecutá `chi2_contingency`.
3. ¿Son independientes la sucursal y el medio de pago?
4. Analizá los residuos de Pearson: ¿qué sucursal/medio se desvía más de lo esperado?
5. ¿Qué recomendación le harías al equipo de operaciones?

**Verificación.** El chi-cuadrado debería dar significativo (p-valor < 0.001). El Norte prefiere fuertemente efectivo; el Centro, tarjeta de crédito. Esto tiene implicancias para el manejo de caja (más efectivo en Norte, más terminales POS en Centro).

---

## Ejercicio 5: Prueba de permutación manual

**Contexto.** En el Ejercicio 1 comparaste centros de delivery con una prueba t. Ahora hacelo con permutación y compará resultados.

**Consignas:**

1. Implementá una prueba de permutación desde cero (sin usar `scipy` para la prueba, solo para generar números aleatorios).
2. Usá 10,000 permutaciones.
3. Calculá el p-valor resultante.
4. Graficá el histograma de diferencias inventadas con la diferencia observada marcada.
5. ¿El p-valor de la permutación coincide aproximadamente con el del t-test del Ejercicio 1?

```python
# Template para arrancar
datos_a = centro_este.copy()
datos_b = centro_oeste.copy()
diferencia_obs = np.mean(datos_a) - np.mean(datos_b)

todos = np.concatenate([datos_a, datos_b])
n_a = len(datos_a)
n_permutaciones = 10_000
diferencias = np.zeros(n_permutaciones)

# Tu código acá...
```

**Verificación.** El p-valor debería ser muy bajo (< 0.01), y debería ser parecido al que obtuviste con `ttest_ind`.

---

## Ejercicio 6: A/B testing completo simulado

**Contexto.** Una app móvil quiere probar si una nueva pantalla de bienvenida (*onboarding*) aumenta la retención al día 7. Actualmente, la retención es del 40%. Esperan que el nuevo onboarding la suba al 45%.

**Consignas:**

1. **Tamaño de muestra.** Calculá cuántos usuarios por grupo necesitás para detectar una mejora de 5 puntos porcentuales (de 40% a 45%), con α = 0.05 y potencia = 0.80. Usá `zt_ind_solve_power`.
2. **Simulación.** Generá datos sintéticos para ambos grupos asumiendo que el nuevo onboarding realmente funciona (tasa real = 45%).
3. **Análisis.** Ejecutá la prueba (chi-cuadrado sobre tabla de contingencia) y calculá:
   - p-valor
   - Diferencia de proporciones con IC 95%
   - Tamaño del efecto (d de Cohen para proporciones)
4. **Conclusión de negocio.** Escribí un párrafo de 3 oraciones como si se lo presentaras a tu gerente de producto.

```python
# Ayuda para d de Cohen en proporciones
def cohens_h(p1, p2):
    """Cohen's h para dos proporciones."""
    return 2 * (np.arcsin(np.sqrt(p1)) - np.arcsin(np.sqrt(p2)))

# Tu código acá...
```

**Verificación.** Con el tamaño de muestra correcto (~1,500 usuarios por grupo) y una diferencia real de 5 pp, el test debería ser significativo (p < 0.05) en la mayoría de las simulaciones. Si no lo es, revisá el tamaño de muestra calculado.

---

## Ejercicio 7: Corrección por pruebas múltiples

**Contexto.** Hiciste 25 pruebas A/B en distintas secciones de la app. Obtuviste estos p-valores:

```python
p_values = np.array([
    0.001, 0.045, 0.003, 0.120, 0.500, 0.020, 0.080, 0.350, 0.002, 0.900,
    0.007, 0.250, 0.015, 0.600, 0.040, 0.750, 0.009, 0.180, 0.032, 0.420,
    0.005, 0.670, 0.028, 0.310, 0.011
])
```

**Consignas:**

1. Sin corregir (α = 0.05), ¿cuántas pruebas son "significativas"?
2. Aplicá la corrección de Bonferroni. ¿Cuántas sobreviven?
3. Aplicá Benjamini-Hochberg con q = 0.05. ¿Cuántas sobreviven?
4. ¿Por qué BH encuentra más significativas que Bonferroni?
5. De estas pruebas, ¿cuáles recomendarías priorizar para una segunda fase de validación?

**Verificación.** Sin corregir: ~12-13 significativas. Con Bonferroni: ~4-5. Con BH: ~8-10. La diferencia ilustra por qué Bonferroni puede ser demasiado conservador en escenarios con muchas pruebas.

---

## Ejercicio 8 (desafío): A/A testing simulado

**Consignas:**

1. Simulá 100 tests A/A: ambos grupos tienen la misma tasa real de conversión (0.10). Cada test usa 2,000 usuarios por grupo.
2. Para cada test, calculá el p-valor (chi-cuadrado).
3. ¿En qué porcentaje de los tests obtuviste p < 0.05?
4. ¿Qué porcentaje **esperarías** obtener si todo funciona correctamente?
5. Si el porcentaje real es mayor al esperado, ¿qué podría estar fallando?

```python
n_tests = 100
n_por_grupo = 2000
tasa_real = 0.10
falsos_positivos = 0

# Tu código acá...

print(f"Falsos positivos: {falsos_positivos}/{n_tests} ({falsos_positivos/n_tests*100:.1f}%)")
print(f"Esperados bajo α=0.05: ~{n_tests * 0.05:.0f}")
```

**Verificación.** Deberías obtener aproximadamente 5% de falsos positivos (~5 de 100). Si obtenés 15-20%, significa que hay un problema en la simulación (revisá el código). Este ejercicio es una excelente forma de internalizar lo que realmente significa α = 0.05.

---

## Checkpoint — ¿Estás listo para seguir?

Al finalizar esta práctica, deberías poder responder sin mirar el código:

- ¿Cuándo uso `ttest_ind`, cuándo `ttest_rel`, cuándo `f_oneway`?
- ¿Qué significa un p-valor de 0.03 en un contexto de negocio concreto?
- ¿Cómo calculo el tamaño de muestra necesario antes de lanzar un test A/B?
- ¿Por qué la corrección de Bonferroni es más conservadora que Benjamini-Hochberg?

Si podés responder estas preguntas, estás listo para la práctica en Excel y el test de autoevaluación.

---
⬅ [Anterior: 7.6 Evaluación de programas e inferencia causal](06-evaluacion-de-programas-e-inferencia-causal.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.8 Práctica — pruebas en Excel](08-practica-pruebas-excel.md)


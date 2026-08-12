# 7.2: Pruebas basadas en remuestreo

En la sección anterior aprendiste qué es una prueba de hipótesis. Ahora vamos a ver una forma de hacerla que no requiere doctorado en matemática, ni memorizar fórmulas complicadas, ni asumir que tus datos vienen de una distribución específica.

Las **pruebas basadas en remuestreo** (resampling) son la navaja suiza del análisis estadístico moderno. La idea es brillante por lo simple que es: en vez de derivar matemáticamente la distribución del estadístico, **la simulás con la computadora**. Esto era inviable en los años 30, pero hoy tu laptop lo hace en segundos.

> ⬅ [Anterior: 7.1 El marco de la prueba de hipótesis](01-el-marco-de-la-prueba-de-hipotesis.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.3 Pruebas estadísticas clásicas](03-pruebas-estadisticas-clasicas.md)

---

## ¿Por qué remuestreo?

Las pruebas clásicas (t-test, ANOVA, chi-cuadrado) asumen cosas sobre tus datos: que vienen de una distribución normal, que las varianzas son iguales, que las observaciones son independientes. En el mundo real, esas condiciones rara vez se cumplen perfectamente.

El remuestreo no asume nada sobre la distribución subyacente. Es un enfoque **no paramétrico** (aunque técnicamente no todas las técnicas de remuestreo son no paramétricas, para nuestros fines prácticos basta con entender que no dependen de supuestos distribucionales fuertes).

Además, el remuestreo te da una intuición física de lo que significa un p-valor, que las fórmulas muchas veces oscurecen.

---

## La prueba de permutación: la madre del remuestreo

La **prueba de permutación** (también llamada prueba de aleatorización) es la técnica más directa para comparar dos grupos. El razonamiento es:

> *"Si H₀ es verdadera y ambos grupos vienen de la misma población, entonces cualquier forma de repartir los datos entre los grupos debería dar resultados similares."*

El procedimiento es casi un juego:

1. **Calculá la diferencia observada** entre los grupos (la que viste en tus datos reales).
2. **Mezclá** todos los datos en una sola bolsa, ignorando a qué grupo pertenecen.
3. **Repartí al azar** los datos en dos grupos del mismo tamaño que los originales.
4. **Calculá la diferencia** entre estos nuevos grupos inventados.
5. **Repetí los pasos 2 a 4** miles de veces (típicamente 1,000, 5,000 o 10,000).
6. **El p-valor** es la proporción de veces que la diferencia inventada fue tan o más extrema que la diferencia observada.

---

### Ejemplo completo: ¿la página A retiene más que la página B?

Imaginate que trabajás en un sitio de noticias. Querés saber si un nuevo diseño de artículo (página B) hace que la gente pase más tiempo leyendo que el diseño actual (página A).

Medís el tiempo de sesión (en segundos) de 10 visitantes:

| Página A | 68 | 72 | 65 | 71 | 66 | 70 |
|----------|----|----|----|----|----|----|
| Página B | 75 | 78 | 73 | 79 | — | — |

**Paso 1: Diferencia observada.**
Media de A = (68+72+65+71+66+70) / 6 = 68.67 segundos.
Media de B = (75+78+73+79) / 4 = 76.25 segundos.
**Diferencia observada = 76.25 − 68.67 = 7.58 segundos.** Parece que B retiene más. ¿Pero es real o es casualidad en una muestra tan chica?

**Paso 2 y 3: Mezclar y repartir (una iteración).**
Pongo los 10 valores en una sola lista: [68, 72, 65, 71, 66, 70, 75, 78, 73, 79].
Los barajo al azar: [73, 66, 79, 71, 75, 68, 70, 72, 65, 78].
Asigno los primeros 6 a un "grupo falso A" y los últimos 4 a un "grupo falso B":
- Falso A: [73, 66, 79, 71, 75, 68] → media = 72.00
- Falso B: [70, 72, 65, 78] → media = 71.25
- Diferencia inventada = 71.25 − 72.00 = **−0.75**

**Paso 4 y 5: Repetir miles de veces.**
Repito esto 10,000 veces. Cada vez obtengo una diferencia inventada. Si H₀ fuera verdadera (las páginas son iguales), esperaría que la mayoría de las diferencias inventadas estén cerca de cero.

**Paso 6: Calcular el p-valor.**
¿En qué proporción de las 10,000 permutaciones la diferencia inventada fue ≥ 7.58 (tan o más extrema que la observada)? Supongamos que solo en 34 de 10,000. Entonces:

> **p-valor = 34 / 10,000 = 0.0034**

Conclusión: si las páginas fueran iguales, ver una diferencia de 7.58 segundos o mayor ocurriría solo el 0.34% de las veces. Es demasiado raro para ser casualidad. **Rechazamos H₀: la página B sí retiene más que la A.**

---

### Implementación en Python

```python
import numpy as np

# Datos observados
pagina_a = np.array([68, 72, 65, 71, 66, 70])
pagina_b = np.array([75, 78, 73, 79])

# Diferencia observada
diferencia_obs = np.mean(pagina_b) - np.mean(pagina_a)
print(f"Diferencia observada: {diferencia_obs:.2f} segundos")

# Prueba de permutación
todos = np.concatenate([pagina_a, pagina_b])
n_a = len(pagina_a)
n_permutaciones = 10_000
diferencias_inventadas = np.zeros(n_permutaciones)

np.random.seed(42)  # Para reproducibilidad
for i in range(n_permutaciones):
    np.random.shuffle(todos)
    grupo_a_inventado = todos[:n_a]
    grupo_b_inventado = todos[n_a:]
    diferencias_inventadas[i] = np.mean(grupo_b_inventado) - np.mean(grupo_a_inventado)

# p-valor: proporción de diferencias inventadas >= diferencia observada
p_valor = np.mean(diferencias_inventadas >= diferencia_obs)
print(f"p-valor (permutación): {p_valor:.4f}")
```

Este código toma apenas unas líneas y no asume nada sobre la distribución de los datos. Esa es la belleza del remuestreo.

---

### Visualización: el histograma de permutación

Una imagen vale más que mil p-valores. Al graficar el histograma de las diferencias inventadas, podés ver dónde cae tu diferencia observada:

```python
import matplotlib.pyplot as plt

plt.hist(diferencias_inventadas, bins=50, color='lightblue', edgecolor='gray')
plt.axvline(diferencia_obs, color='red', linestyle='--', linewidth=2,
            label=f'Diferencia observada = {diferencia_obs:.2f}')
plt.xlabel('Diferencia entre medias (B − A)')
plt.ylabel('Frecuencia')
plt.title(f'Distribución de permutación\np-valor = {p_valor:.4f}')
plt.legend()
plt.show()
```

La línea roja vertical es tu diferencia observada. Si cae en la cola extrema del histograma, el p-valor es bajo. Si cae en el medio de la campana, el p-valor es alto y la diferencia observada es perfectamente compatible con el azar.

---

## Prueba de permutación exhaustiva vs. aleatoria

Hay dos variantes:

- **Permutación exhaustiva:** generar **todas** las formas posibles de repartir los datos. Con n observaciones, hay `C(n, n₁)` formas (combinaciones de n tomadas de a n₁). Para n=20 y n₁=10, eso ya son 184,756 combinaciones. Para n=30, son millones. Se vuelve computacionalmente imposible rápido.

- **Permutación aleatoria (Monte Carlo):** generar una **muestra aleatoria grande** de permutaciones (1,000 a 10,000). Es lo que hicimos arriba. Es una aproximación, pero con 10,000 iteraciones el error es mínimo y el costo computacional es bajo.

En la práctica, **siempre usamos la variante aleatoria**. La exhaustiva es interesante desde lo teórico pero inviable en datasets reales.

---

## Bootstrap vs. permutación: ¿cuál uso?

Ya viste **bootstrap** en la [sección 6.6 (Intervalos de confianza y bootstrap)](../modulo-06-muestreo-distribuciones-probabilidad/06-intervalos-de-confianza-y-bootstrap.md) para estimar intervalos de confianza. ¿Cuándo usar cada uno?

| | **Bootstrap** | **Permutación** |
|---|---|---|
| **Objetivo** | Estimar la variabilidad de un estadístico (error estándar, intervalo de confianza) | Probar una hipótesis (calcular un p-valor) |
| **Cómo lo hace** | Remuestrea **con reemplazo** desde la muestra original | Reasigna aleatoriamente las **etiquetas** de grupo |
| **Qué simula** | La distribución muestral del estadístico | La distribución del estadístico **bajo H₀** |
| **Ejemplo** | "¿Qué tan precisa es mi estimación de la media?" | "¿Es la diferencia entre grupos mayor de lo esperado por azar?" |

La diferencia clave es filosófica: el bootstrap responde *"¿qué tan seguro estoy de mi estimación?"*. La permutación responde *"¿podría el azar producir lo que vi?"*.

**Regla práctica:** si querés un **intervalo de confianza**, usá bootstrap. Si querés un **p-valor para comparar grupos**, usá permutación.

---

## Ventajas y limitaciones del remuestreo

### Ventajas

- **No necesita supuestos distribucionales.** Olvidate de comprobar normalidad, homocedasticidad y demás condiciones de las pruebas clásicas.
- **Intuitivo.** El procedimiento tiene sentido lógico directo: "mezclo todo y veo qué pasa". No hay caja negra matemática.
- **Flexible.** Funciona con cualquier estadístico: medias, medianas, proporciones, varianzas, percentiles, lo que se te ocurra.
- **Enseña.** Al correr la simulación, internalizás lo que significa "variabilidad muestral" y "p-valor" mejor que con cualquier fórmula.

### Limitaciones

- **Costo computacional.** Con datasets enormes (millones de filas), 10,000 permutaciones pueden ser lentas. En la práctica, con datos de negocio típicos (cientos o miles de filas), es instantáneo.
- **No resuelve el sesgo de muestra.** Si tus datos originales son malos (sesgados, no representativos), el remuestreo no los va a arreglar. Garbage in, garbage out.
- **Dependencia.** La permutación asume que las observaciones son intercambiables bajo H₀. Si tenés datos agrupados o dependencias temporales, hay que ajustar el procedimiento.

---

## Más allá de dos grupos: permutación para ANOVA

La lógica se extiende naturalmente a más de dos grupos. Si querés comparar las medias de 3, 4 o k grupos:

1. Calculá el estadístico F observado (como en un ANOVA clásico).
2. Mezclá todas las observaciones.
3. Reasigná aleatoriamente a los k grupos (manteniendo los tamaños originales).
4. Recalculá el estadístico F.
5. Repetí 10,000 veces.
6. El p-valor es la proporción de F inventados ≥ F observado.

La prueba de permutación para ANOVA está implementada en el paquete `lmPerm` de R y puede adaptarse fácilmente en Python con `scipy.stats.f_oneway` y un loop de permutación.

---

## Resumen

| Concepto | En criollo |
|---|---|
| **Prueba de permutación** | "Si no hubiera diferencia real entre grupos, cualquier reparto de los datos daría resultados parecidos. ¿Qué tan raro es el reparto que vi?" |
| **p-valor por permutación** | Proporción de repartos inventados que producen una diferencia ≥ a la observada |
| **Bootstrap** | "¿Qué tan variable es mi estimación?" (intervalos de confianza) |
| **Permutación** | "¿Será real esta diferencia o es puro ruido?" (pruebas de hipótesis) |

El remuestreo es una de las herramientas más poderosas del analista moderno. Te libera de los supuestos restrictivos de las pruebas clásicas y te da una comprensión intuitiva de la inferencia estadística. En la próxima sección vamos a ver las **pruebas clásicas** (t-test, ANOVA, chi-cuadrado), que siguen siendo las más usadas en la industria y conviene conocer — aunque ahora sepas que podrías replicarlas con permutación.

---
⬅ [Anterior: 7.1 El marco de la prueba de hipótesis](01-el-marco-de-la-prueba-de-hipotesis.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.3 Pruebas estadísticas clásicas](03-pruebas-estadisticas-clasicas.md)


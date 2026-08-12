# 7.4: Pruebas múltiples

Hay un dicho famoso entre estadísticos, atribuido a Ronald Coase: *"If you torture the data long enough, it will confess to anything"*. Si torturás los datos el tiempo suficiente, te van a confesar cualquier cosa.

Imaginate que tomás un dataset de 100 variables completamente aleatorias y buscás correlaciones entre todas. Con α = 0.05, **por definición** vas a encontrar 5 correlaciones "significativas" aunque los datos sean ruido puro. No es magia: es aritmética.

Ese es el **problema de las pruebas múltiples**. Cada vez que hacés una prueba de hipótesis, tenés un 5% de probabilidad de encontrar un efecto donde no lo hay. Hacé 20 pruebas y la probabilidad de al menos un falso positivo se dispara.

> ⬅ [Anterior: 7.3 Pruebas estadísticas clásicas](03-pruebas-estadisticas-clasicas.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.5 A/B testing — experimentación controlada](05-ab-testing-experimentacion-controlada.md)

---

## Inflación del error tipo I: la matemática del desastre

Si hacés **m** pruebas independientes, cada una con α = 0.05, ¿cuál es la probabilidad de cometer **al menos un** error tipo I?

La probabilidad de **no** cometer ningún error tipo I en una prueba es 1 − α = 0.95. Si las pruebas son independientes:

```
P(al menos un falso positivo) = 1 − P(ningún falso positivo)
                               = 1 − (1 − α)^m
                               = 1 − 0.95^m
```

Con estos números:

| Pruebas (m) | Probabilidad de ≥1 falso positivo |
|---|---|
| 1 | 5.0% |
| 5 | 22.6% |
| 10 | 40.1% |
| 20 | 64.2% |
| 50 | 92.3% |
| 100 | 99.4% |

Con 20 pruebas, tenés casi dos tercios de probabilidad de estar declarando un efecto donde no lo hay. Con 50, es prácticamente seguro que vas a encontrar "algo significativo" en ruido puro.

**Ejemplo real.** Un laboratorio farmacéutico prueba 50 compuestos contra una enfermedad. Con α = 0.05, espera encontrar 2.5 "significativos" solo por azar, incluso si ninguno funciona realmente. Si publica los positivos y esconde los negativos (sesgo de publicación), el desastre está servido.

---

## Escenarios donde aparecen las pruebas múltiples

Este problema no es un caso raro de laboratorio. Aparece todo el tiempo en análisis de datos:

- **Comparaciones por pares después de un ANOVA.** Si hacés un ANOVA con 5 grupos y luego comparás los 10 pares posibles, tenés 10 pruebas. La probabilidad de encontrar al menos una diferencia "significativa" por azar es ~40%.

- **Análisis de subgrupos.** "El tratamiento no funcionó en general, pero veamos en mujeres, en hombres, en jóvenes, en mayores de 50, en fumadores, en no fumadores..." Cada subgrupo es una prueba nueva.

- **Muchas variables predictoras.** Querés predecir ventas y probás 30 variables candidatas. Con regresiones individuales, vas a encontrar varias "significativas" por puro azar.

- **Muchas preguntas en una encuesta.** Encuestás a clientes con 20 preguntas y buscás diferencias entre hombres y mujeres en cada una. Misma lógica.

- **Muchos modelos.** Probás 15 especificaciones de regresión distintas y elegís la de mejor R². Eso es p-hacking indirecto.

---

## Solución 1: Corrección de Bonferroni (la más simple)

La idea de Bonferroni es brutalmente simple: **dividí α entre el número de pruebas**.

```
α_ajustado = α / m
```

Donde m es el número de pruebas que hiciste.

**Ejemplo.** Hiciste un ANOVA con 4 grupos y ahora querés hacer las 6 comparaciones por pares. Con α = 0.05 y m = 6:

```
α_ajustado = 0.05 / 6 = 0.0083
```

Ahora solo rechazás H₀ si el p-valor es menor que 0.0083, no 0.05.

**Ventaja:** es la corrección más fácil de entender y de implementar.
**Desventaja:** es **muy conservadora**. Reduce tanto la probabilidad de falsos positivos que también reduce drásticamente tu capacidad de detectar efectos reales (pierde potencia). Si hacés 100 pruebas, necesitás un p-valor < 0.0005 para declarar significancia. Difícil.

**Regla práctica:** Bonferroni funciona bien cuando tenés pocas pruebas (m ≤ 10). Para muchas pruebas, es demasiado estricto.

---

### Implementación en Python

```python
import numpy as np
from scipy import stats

# Simulamos 20 p-valores (mezcla de reales y ruido)
np.random.seed(42)
p_valores = np.random.uniform(0, 1, 20)  # 20 p-valores aleatorios

# Corrección de Bonferroni
m = len(p_valores)
alpha = 0.05
alpha_bonf = alpha / m

significativos_bonf = p_valores < alpha_bonf
print(f"α original = {alpha}")
print(f"α Bonferroni = {alpha_bonf:.4f}")
print(f"Pruebas significativas (sin corregir): {np.sum(p_valores < alpha)}")
print(f"Pruebas significativas (Bonferroni): {np.sum(significativos_bonf)}")
```

---

## Solución 2: Tasa de falso descubrimiento (FDR)

Bonferroni controla la probabilidad de **al menos un** falso positivo. Eso se llama *family-wise error rate* (FWER). Pero cuando hacés cientos o miles de pruebas, lo que te importa no es si hay **algún** falso positivo (seguro que va a haber), sino **qué proporción** de tus descubrimientos son falsos.

Acá entra la **tasa de falso descubrimiento** (*False Discovery Rate*, FDR). La idea: si declarás 100 hallazgos como significativos, la FDR es la proporción esperada de esos 100 que son en realidad falsos positivos.

El método más famoso para controlar la FDR es el procedimiento de **Benjamini-Hochberg** (1995). Funciona así:

1. Ordená los p-valores de menor a mayor: p₁ ≤ p₂ ≤ ... ≤ pₘ.
2. Para cada pᵢ, calculá el umbral ajustado: `(i / m) × q`, donde q es la FDR máxima que tolerás (típicamente 0.05).
3. Encontrá el mayor índice k tal que pₖ ≤ (k / m) × q.
4. Declará significativas todas las pruebas con índice 1 a k.

**Es menos conservador que Bonferroni.** Si tenés 1000 pruebas y 100 son realmente significativas, Bonferroni puede aniquilar 80 de ellas por ser demasiado estricto. Benjamini-Hochberg es más indulgente: dice "mientras la mayoría de lo que declaro sea real, no me molesta algún falso positivo colado".

> **Ejemplo manual paso a paso:** probaste 8 variables predictoras de churn y obtuviste estos p-valores, ya ordenados: 0,001 · 0,004 · 0,012 · 0,018 · 0,03 · 0,04 · 0,06 · 0,09. Con q = 0,05 y m = 8, el umbral para la posición i es (i/8) × 0,05:
>
> | Posición (i) | p-valor | Umbral (i/8)×0,05 | ¿p ≤ umbral? |
> |---|---|---|---|
> | 1 | 0,001 | 0,00625 | Sí |
> | 2 | 0,004 | 0,0125 | Sí |
> | 3 | 0,012 | 0,01875 | Sí |
> | 4 | 0,018 | 0,025 | Sí |
> | 5 | 0,03 | 0,03125 | Sí |
> | 6 | 0,04 | 0,0375 | No |
> | 7 | 0,06 | 0,04375 | No |
> | 8 | 0,09 | 0,05 | No |
>
> Buscás el **último** i donde p ≤ umbral: es i = 5 (aunque i = 6 falle, no te detenés ahí — tenés que revisar todos y quedarte con el mayor i que cumple). Como el mayor i que cumple es 5, **declarás significativas las primeras 5 pruebas** (p ≤ 0,03), no solo las que individualmente pasarían con α = 0,05 sin corregir (que serían las primeras 6). Compará con Bonferroni: con α/8 = 0,00625, **solo la primera prueba** (p = 0,001) sobreviviría. BH te deja quedarte con 5 hallazgos razonables en vez de 1; Bonferroni descarta 4 hallazgos que probablemente eran reales.

```python
import numpy as np

def benjamini_hochberg(p_valores, q=0.05):
    """
    Aplica el procedimiento de Benjamini-Hochberg para controlar FDR.
    Retorna un array booleano: True si la prueba es significativa.
    """
    m = len(p_valores)
    # Ordenar p-valores y recordar el orden original
    indices_ordenados = np.argsort(p_valores)
    p_ordenados = p_valores[indices_ordenados]
    
    # Calcular umbrales de BH: (i/m) * q
    umbrales = (np.arange(1, m + 1) / m) * q
    
    # Encontrar el mayor k donde p_ordenado[k-1] <= umbral[k-1]
    cumple = p_ordenados <= umbrales
    if np.any(cumple):
        k_max = np.max(np.where(cumple)[0]) + 1
    else:
        k_max = 0
    
    # Las primeras k_max pruebas son significativas
    significativos = np.zeros(m, dtype=bool)
    significativos[indices_ordenados[:k_max]] = True
    return significativos

# Ejemplo con p-valores de 20 pruebas
p_valores = np.array([0.001, 0.003, 0.01, 0.02, 0.03, 0.04, 0.05,
                      0.08, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50,
                      0.60, 0.70, 0.80, 0.85, 0.90, 0.95])

sig_bonf = p_valores < 0.05/20
sig_bh = benjamini_hochberg(p_valores, q=0.05)

print(f"Significativas sin corregir (α=0.05): {np.sum(p_valores < 0.05)}")
print(f"Significativas con Bonferroni: {np.sum(sig_bonf)}")
print(f"Significativas con Benjamini-Hochberg: {np.sum(sig_bh)}")
```

---

## Solución 3: Pruebas post-hoc de Tukey (HSD)

Cuando hacés un ANOVA y rechazás H₀ (al menos un grupo es distinto), necesitás saber **cuáles**. La prueba de **Tukey HSD** (*Honestly Significant Difference*) compara todos los pares de grupos controlando el error tipo I global.

A diferencia de Bonferroni genérico, Tukey HSD está diseñado específicamente para comparaciones por pares después de un ANOVA y aprovecha la estructura del problema para ser más potente (menos conservador).

```python
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Datos de tres grupos con sus etiquetas
valores = [45, 48, 42, 50, 47,  52, 55, 49, 57, 53,  38, 41, 36, 43, 39]
grupos =  ['A']*5 + ['B']*5 + ['C']*5

resultado = pairwise_tukeyhsd(valores, grupos, alpha=0.05)
print(resultado)
```

La tabla de salida te muestra, para cada par (A vs B, A vs C, B vs C), si la diferencia es significativa (columna `reject = True`) o no.

---

## Resumen visual: ¿qué corrección elijo?

| Situación | Corrección recomendada |
|---|---|
| Pocas pruebas (≤ 10) y querés ser conservador | **Bonferroni** |
| Muchas pruebas (~100s) y tolerás algún falso positivo | **Benjamini-Hochberg (FDR)** |
| Comparaciones por pares después de ANOVA | **Tukey HSD** |
| Estás explorando, no confirmando | Reportá p-valores sin corregir, pero **no los llames "significativos"**. Llamalos "hipótesis para confirmar". |

---

## Lo que no debés hacer: p-hacking

El **p-hacking** (o *data dredging*) es manipular el análisis —consciente o inconscientemente— para obtener un p-valor < 0.05. Es una de las causas principales de la crisis de reproducibilidad en ciencia.

Técnicas de p-hacking:

- **Parar la recolección de datos cuando el p-valor cruza 0.05.** "Chequeo el p-valor cada 10 nuevos datos. Cuando baja de 0.05, corto." Esto infla la tasa de error tipo I a ~20-30%.
- **Probar muchas variables y reportar solo las significativas.** Probaste 50 correlaciones. Publicás solo las 3 que dieron p < 0.05.
- **Eliminar outliers "que no gustan".** Hiciste la prueba, dio p = 0.08. "Ah, pero si saco estos tres datos atípicos, da p = 0.03."
- **Cambiar la hipótesis después de ver los datos.** HARKing: *Hypothesizing After the Results are Known*.
- **Elegir la medida que da significancia.** Probaste con media, mediana y media recortada. Reportás la que dio p < 0.05.

**La regla de oro:** definí tu hipótesis, tu prueba, tu nivel α y tu tamaño de muestra **antes** de ver los datos. Si después del análisis exploratorio encontrás algo interesante, tratá ese hallazgo como una **hipótesis nueva** que necesita confirmación con datos frescos.

---

En la próxima sección vamos a ver **A/B testing**, que es la aplicación práctica más directa de todo lo que aprendiste hasta ahora: cómo diseñar experimentos controlados para tomar decisiones de negocio con respaldo estadístico.

---
⬅ [Anterior: 7.3 Pruebas estadísticas clásicas](03-pruebas-estadisticas-clasicas.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.5 A/B testing — experimentación controlada](05-ab-testing-experimentacion-controlada.md)


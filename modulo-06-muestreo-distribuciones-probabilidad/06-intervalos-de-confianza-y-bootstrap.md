# 6.6: Intervalos de confianza y bootstrap

En la sección 6.1 dijimos que nunca conocés el parámetro poblacional real — solo tenés una estimación basada en tu muestra. Pero, ¿qué tan buena es esa estimación? Un **intervalo de confianza** responde esa pregunta: en vez de decir "la media es 62 000", decís "la media está entre 58 000 y 66 000, con 95 % de confianza".

> ⬅ [Anterior: 6.5 Distribución normal y otras distribuciones clave](05-distribucion-normal-y-otras-distribuciones-clave.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.7 El teorema de Bayes](07-teorema-de-bayes.md)

---

## ¿Qué es un intervalo de confianza?

Un **intervalo de confianza** (IC) es un rango de valores **plausibles** para un parámetro poblacional, construido a partir de los datos de la muestra. Viene acompañado de un **nivel de confianza** (típicamente 90 %, 95 % o 99 %).

### Interpretación correcta (y la incorrecta)

> **Correcta:** "si repitiera este estudio 100 veces con nuevas muestras aleatorias y construyera 100 intervalos de confianza del 95 %, aproximadamente 95 de esos intervalos contendrían el verdadero valor del parámetro."

> **Incorrecta** (pero es como todo el mundo lo interpreta): "hay un 95 % de probabilidad de que el verdadero valor esté dentro de este intervalo." Técnicamente, el parámetro es fijo (no tiene probabilidad). El intervalo es el que es aleatorio.

En la práctica diaria del analista, la diferencia sutil entre ambas interpretaciones no cambia cómo usás el IC: **te da una idea del rango de incertidumbre alrededor de tu estimación puntual.**

> **Ejemplo:** estimás que el gasto promedio mensual de tus clientes es Gs. 450 000, con un IC del 95 % de [Gs. 420 000, Gs. 480 000]. Esto significa que, con los datos que tenés, valores como 415 000 o 485 000 son poco plausibles como verdadera media poblacional. Si tu jefe quiere saber si la media "anda por los 500 000", podés decirle que los datos no apoyan esa conclusión.

---

## ¿Cómo se construye un IC?

### Con fórmula teórica (basada en el CLT)

Para la media, si la muestra es grande (n ≥ 30):

$$\bar{x} \pm z_{\alpha/2} \times \frac{s}{\sqrt{n}}$$

Donde:
- x̄ = media muestral
- zα/2 = valor crítico de la normal (1,96 para 95 % de confianza)
- s = desviación estándar de la muestra
- n = tamaño de la muestra
- s/√n = error estándar

```python
import numpy as np
from scipy import stats

# Datos de ejemplo: gasto mensual de 50 clientes
muestra = np.array([420, 380, 510, 395, 460, 440, 390, 415, 480, 455,
                     430, 470, 405, 500, 385, 490, 445, 410, 525, 398,
                     475, 460, 435, 505, 370, 485, 450, 415, 495, 440,
                     400, 520, 465, 410, 480, 455, 425, 510, 390, 470,
                     445, 500, 430, 485, 460, 420, 530, 395, 475, 450])

n = len(muestra)
media = np.mean(muestra)
se = np.std(muestra, ddof=1) / np.sqrt(n)  # ddof=1 para desviación muestral

# IC del 95% con fórmula normal
z = stats.norm.ppf(0.975)  # 1.96
ic_inf = media - z * se
ic_sup = media + z * se

print(f"Media muestral: {media:.2f}")
print(f"Error estándar: {se:.2f}")
print(f"IC 95% (normal): [{ic_inf:.2f}, {ic_sup:.2f}]")
```

### ¿Qué pasa si la muestra es chica (n < 30)?

Usás la **distribución t de Student** en vez de la normal. La t tiene colas más pesadas (refleja mayor incertidumbre con muestras chicas). A medida que n crece, la t se parece cada vez más a la normal.

```python
# IC del 95% con distribución t (para muestras chicas)
confianza = 0.95
t_val = stats.t.ppf((1 + confianza) / 2, df=n - 1)
ic_t_inf = media - t_val * se
ic_t_sup = media + t_val * se

print(f"IC 95% (t de Student): [{ic_t_inf:.2f}, {ic_t_sup:.2f}]")
```

---

## Bootstrap: intervalos de confianza sin fórmulas

El bootstrap es una técnica computacionalmente intensiva pero conceptualmente simple. En vez de depender de fórmulas teóricas (que asumen normalidad o requieren derivaciones matemáticas complejas), **usás la potencia de la computadora para simular la distribución muestral**.

### La idea intuitiva del bootstrap

Tu muestra de n observaciones es lo mejor que tenés para estimar la población. El bootstrap trata tu muestra **como si fuera la población** y toma **remuestras con reemplazo** de ella. Es como hacer fotocopias de tus datos, revolverlas y sacar nuevas "muestras" de las fotocopias.

> **Analogía:** tenés una bolsa con 100 bolitas de colores (tu muestra original). Metés la mano, sacás una, anotás el color, **la devolvés a la bolsa**, y repetís 100 veces. Esa es tu primera remuestra bootstrap. Hacés esto 1000 o 10 000 veces y calculás el estadístico (media, mediana, correlación...) en cada remuestra. La distribución de esos 10 000 estadísticos **es** tu distribución muestral estimada.

```mermaid
flowchart LR
    M["📦 Muestra original<br/>n = 100"] --> R1["🔄 Remuestrear<br/>con reemplazo<br/>tamaño n"]
    R1 --> E1["📐 Calcular<br/>estadístico (ej: media)"]
    E1 --> R2["🔄 Repetir<br/>R = 1000 veces"]
    R2 --> R1
    E1 --> D["📊 Distribución bootstrap<br/>de las R estimaciones"]
    D --> IC["🎯 IC 95%<br/>percentiles 2.5 y 97.5"]
```

### Algoritmo del bootstrap para la media

1. Tomá una muestra con reemplazo de tamaño n de tus datos originales.
2. Calculá la media de esa remuestra.
3. Repetí los pasos 1 y 2 **muchas** veces (R = 1000 o más).
4. La distribución de las R medias es tu distribución bootstrap de la media.
5. El IC del 95 % son los percentiles 2,5 y 97,5 de esa distribución.

```python
import numpy as np

# Bootstrap manual
R = 10000  # número de remuestras
medias_bootstrap = []

for _ in range(R):
    remuestra = np.random.choice(muestra, size=n, replace=True)
    medias_bootstrap.append(np.mean(remuestra))

medias_bootstrap = np.array(medias_bootstrap)

# IC del 95% por percentiles
ic_boot_inf = np.percentile(medias_bootstrap, 2.5)
ic_boot_sup = np.percentile(medias_bootstrap, 97.5)

print(f"IC 95% (bootstrap): [{ic_boot_inf:.2f}, {ic_boot_sup:.2f}]")
print(f"Error estándar bootstrap: {np.std(medias_bootstrap, ddof=1):.2f}")
```

### ¿Por qué funciona el bootstrap?

Porque la distribución empírica de tus datos (la muestra) es un estimador consistente de la distribución poblacional. Si tu muestra es razonablemente representativa, las remuestras con reemplazo se comportan de manera similar a como se comportarían nuevas muestras de la población real.

---

## Bootstrap vs. fórmulas teóricas: ¿cuándo usar cada uno?

| Criterio | Fórmula teórica (normal/t) | Bootstrap |
|---|---|---|
| ¿Necesita supuestos distribucionales? | Sí (normalidad o CLT aplicable) | No, es no-paramétrico |
| ¿Funciona con cualquier estadístico? | No, solo algunos tienen fórmula | Sí, virtualmente cualquier estadístico |
| ¿Requiere potencia de cómputo? | No, es instantáneo | Sí, pero con computadoras modernas es trivial |
| ¿Precisión con muestras chicas? | Depende de qué tan bien se cumplan los supuestos | Mejor, pero limitada por la muestra original |
| ¿Interpretación? | Estándar en papers académicos y software clásico | Cada vez más aceptado |

> **Regla práctica:** si existe una fórmula conocida y tu muestra es grande (n ≥ 30), usala. Si el estadístico es raro (mediana, percentil 90, correlación de Spearman) o tu muestra es chica, usá bootstrap. En la práctica del analista moderno, **el bootstrap es el método por defecto** porque no tenés que verificar supuestos.

---

## Qué NO hace el bootstrap

Un error común es pensar que el bootstrap "crea datos de la nada" y compensa muestras chicas. **No es así.** El bootstrap:

- NO crea información nueva.
- NO corrige el sesgo de muestreo.
- NO reemplaza la necesidad de una muestra representativa.
- NO funciona bien con muestras extremadamente chicas (n < 10 o 15).

Lo que SÍ hace es darte una estimación honesta de la variabilidad de tu estadístico **dada la muestra que tenés**. Si tu muestra es mala, el bootstrap te va a dar un IC preciso alrededor de un valor equivocado. Recordá: precisión ≠ exactitud.

---

## Factores que afectan el ancho del intervalo de confianza

| Factor | Efecto |
|---|---|
| Tamaño de muestra (n ↑) | Intervalo más **angosto** (más precisión) |
| Variabilidad de los datos (s ↑) | Intervalo más **ancho** (más incertidumbre) |
| Nivel de confianza (95 % → 99 %) | Intervalo más **ancho** (más cobertura requiere más rango) |

> **Ejemplo:** con los mismos datos, un IC del 99 % es más ancho que uno del 95 %. Para estar más seguro, necesitás abarcar un rango más amplio. Es como apostar: si decís "el equipo gana por 1 a 3 goles" acertás más seguido que si decís "gana por exactamente 2 goles", pero tu predicción es más vaga.

---

## Visualizar la distribución bootstrap

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histograma de las medias bootstrap
axes[0].hist(medias_bootstrap, bins=50, edgecolor='white', color='steelblue')
axes[0].axvline(media, color='red', linestyle='--', linewidth=2, label='Media original')
axes[0].axvline(ic_boot_inf, color='green', linestyle='--', linewidth=2, label=f'IC 95%')
axes[0].axvline(ic_boot_sup, color='green', linestyle='--', linewidth=2)
axes[0].set_title('Distribución bootstrap de la media')
axes[0].legend()

# Boxplot
axes[1].boxplot(medias_bootstrap, vert=True)
axes[1].set_title('Boxplot de medias bootstrap')
axes[1].set_ylabel('Media')

plt.tight_layout()
plt.show()
```

---

## Un caso real: IC con bootstrap para la mediana

La mediana no tiene una fórmula sencilla para su error estándar. Pero con bootstrap es trivial:

```python
# Bootstrap para la mediana
R = 10000
medianas_bootstrap = []

for _ in range(R):
    remuestra = np.random.choice(muestra, size=n, replace=True)
    medianas_bootstrap.append(np.median(remuestra))

medianas_bootstrap = np.array(medianas_bootstrap)

ic_mediana_inf = np.percentile(medianas_bootstrap, 2.5)
ic_mediana_sup = np.percentile(medianas_bootstrap, 97.5)

print(f"Mediana muestral: {np.median(muestra):.2f}")
print(f"IC 95% bootstrap para la mediana: [{ic_mediana_inf:.2f}, {ic_mediana_sup:.2f}]")
```

---

## Conceptos clave de esta sección

| Concepto | En criollo |
|---|---|
| Intervalo de confianza | Rango plausible para el valor real, no un solo número |
| Nivel de confianza del 95 % | Si repitieras el estudio 100 veces, ~95 intervalos contendrían el valor real |
| Bootstrap | Remuestrear tus propios datos para simular cómo variaría tu estadístico |
| IC por percentiles bootstrap | Tomar percentiles 2,5 y 97,5 de la distribución bootstrap |
| Error estándar | Cuánto varía tu estadístico de muestra en muestra |
| t de Student | Como la normal pero con colas más pesadas para muestras chicas |

---
⬅ [Anterior: 6.5 Distribución normal y otras distribuciones clave](05-distribucion-normal-y-otras-distribuciones-clave.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.7 El teorema de Bayes](07-teorema-de-bayes.md)


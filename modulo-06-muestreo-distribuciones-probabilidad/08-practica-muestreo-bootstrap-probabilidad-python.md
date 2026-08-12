# 6.8: Práctica — muestreo, bootstrap y probabilidad en Python

Esta práctica integra todos los conceptos del módulo. Vas a simular, visualizar y calcular. Abrí tu Jupyter Notebook o tu script de Python y seguí cada paso.

> ⬅ [Anterior: 6.7 El teorema de Bayes](07-teorema-de-bayes.md)

---

## Preparación del entorno

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from sklearn.utils import resample

np.random.seed(42)  # Para reproducibilidad

# Configuración de gráficos
plt.rcParams['figure.figsize'] = (10, 6)
sns.set_theme(style="whitegrid")
```

---

## Ejercicio 1: Simular muestreo aleatorio

Vamos a crear una población sintética y tomar muestras de ella.

```python
# Creamos una población de 100 000 "ingresos mensuales" en miles de Gs.
# Usamos una distribución log-normal (asimétrica, como los ingresos reales)
poblacion = np.random.lognormal(mean=3.5, sigma=0.7, size=100000)

print(f"Tamaño de la población: {len(poblacion):,}")
print(f"Media poblacional (μ): {np.mean(poblacion):.2f}")
print(f"Mediana poblacional: {np.median(poblacion):.2f}")
print(f"Desv. estándar poblacional (σ): {np.std(poblacion):.2f}")

# Visualizamos la población
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(poblacion, bins=80, edgecolor='white', alpha=0.7)
axes[0].axvline(np.mean(poblacion), color='red', linewidth=2, label=f'Media (μ={np.mean(poblacion):.1f})')
axes[0].axvline(np.median(poblacion), color='green', linewidth=2, label=f'Mediana ({np.median(poblacion):.1f})')
axes[0].set_title('Distribución de la población (asimétrica)')
axes[0].set_xlabel('Ingreso mensual (miles Gs.)')
axes[0].legend()

axes[1].boxplot(poblacion, vert=True)
axes[1].set_title('Boxplot de la población')
axes[1].set_ylabel('Ingreso mensual (miles Gs.)')

plt.tight_layout()
plt.show()
```

### Tomar muestras aleatorias

```python
# Tomamos 5 muestras de distinto tamaño y comparamos sus medias con μ
tamanos = [10, 30, 100, 500, 2000]

print("Comparación de medias muestrales vs. media poblacional:")
print(f"{'n':>6}  {'Media muestral':>15}  {'Diferencia con μ':>18}  {'SE teórico (σ/√n)':>18}")
print("-" * 65)

for n in tamanos:
    muestra = np.random.choice(poblacion, size=n, replace=False)
    media_muestral = np.mean(muestra)
    diferencia = media_muestral - np.mean(poblacion)
    se_teorico = np.std(poblacion) / np.sqrt(n)
    print(f"{n:>6}  {media_muestral:>15.2f}  {diferencia:>18.2f}  {se_teorico:>18.2f}")
```

**Interpretá:** ¿A medida que n crece, la media muestral se acerca a μ? ¿El error estándar teórico coincide con la diferencia observada? (No siempre, porque cada muestra individual tiene su variabilidad — el SE describe el comportamiento **promedio** de muchas muestras, no de una en particular.)

---

## Ejercicio 2: Visualizar el teorema central del límite

Esta es la simulación que prueba el CLT empíricamente.

```python
def simular_clt(poblacion, n_por_muestra, n_muestras=2000):
    """Toma n_muestras de tamaño n_por_muestra y devuelve las medias."""
    medias = []
    for _ in range(n_muestras):
        muestra = np.random.choice(poblacion, size=n_por_muestra)
        medias.append(np.mean(muestra))
    return np.array(medias)

# Simulamos para tres tamaños de muestra
tamanos_muestra = [5, 30, 100]
resultados = {}

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

for i, n in enumerate(tamanos_muestra):
    medias = simular_clt(poblacion, n_por_muestra=n)
    resultados[n] = medias

    axes[i].hist(medias, bins=50, edgecolor='white', color='steelblue', alpha=0.8)
    axes[i].axvline(np.mean(poblacion), color='red', linewidth=2, linestyle='--',
                    label=f'μ = {np.mean(poblacion):.1f}')
    axes[i].axvline(np.mean(medias), color='green', linewidth=2, linestyle='--',
                    label=f'Media de medias = {np.mean(medias):.1f}')
    axes[i].set_title(f'n = {n}')
    axes[i].set_xlabel('Media muestral')
    axes[i].legend()

axes[0].set_ylabel('Frecuencia')
fig.suptitle('Teorema Central del Límite en acción', fontsize=14, y=1.02)
plt.tight_layout()
plt.show()

# Estadísticas de las distribuciones muestrales
print(f"{'n':>6}  {'Media de medias':>16}  {'SE observado':>14}  {'SE teórico':>12}")
print("-" * 55)
for n in tamanos_muestra:
    medias = resultados[n]
    se_obs = np.std(medias, ddof=1)
    se_teo = np.std(poblacion) / np.sqrt(n)
    print(f"{n:>6}  {np.mean(medias):>16.2f}  {se_obs:>14.2f}  {se_teo:>12.2f}")
```

**Preguntas para reflexionar:**
- ¿Con n = 5 la distribución de medias ya es simétrica?
- ¿A partir de qué n se parece a una campana?
- ¿El SE observado se aproxima al SE teórico (σ/√n)?
- ¿La media de las medias se aproxima a μ?

---

## Ejercicio 3: Bootstrap manual

Vamos a tomar una sola muestra de la población y usar bootstrap para estimar la incertidumbre. **Esto es exactamente lo que harías en la vida real**, donde solo tenés una muestra.

```python
# Tomamos UNA sola muestra (esto es todo lo que tendrías en la práctica)
np.random.seed(123)
muestra_unica = np.random.choice(poblacion, size=100, replace=False)

print(f"Tamaño de la muestra: {len(muestra_unica)}")
print(f"Media de la muestra: {np.mean(muestra_unica):.2f}")
print(f"Mediana de la muestra: {np.median(muestra_unica):.2f}")
print(f"Desv. estándar de la muestra: {np.std(muestra_unica, ddof=1):.2f}")

# Bootstrap para la media
R = 10000
medias_boot = []
medianas_boot = []

for _ in range(R):
    remuestra = np.random.choice(muestra_unica, size=len(muestra_unica), replace=True)
    medias_boot.append(np.mean(remuestra))
    medianas_boot.append(np.median(remuestra))

medias_boot = np.array(medias_boot)
medianas_boot = np.array(medianas_boot)

# Resultados
print("\n--- Bootstrap: Media ---")
print(f"Media de las medias bootstrap: {np.mean(medias_boot):.2f}")
print(f"Sesgo estimado: {np.mean(medias_boot) - np.mean(muestra_unica):.4f}")
print(f"Error estándar bootstrap: {np.std(medias_boot, ddof=1):.2f}")
print(f"IC 95% (percentiles): [{np.percentile(medias_boot, 2.5):.2f}, "
      f"{np.percentile(medias_boot, 97.5):.2f}]")

print("\n--- Bootstrap: Mediana ---")
print(f"Media de las medianas bootstrap: {np.mean(medianas_boot):.2f}")
print(f"Error estándar bootstrap: {np.std(medianas_boot, ddof=1):.2f}")
print(f"IC 95% (percentiles): [{np.percentile(medianas_boot, 2.5):.2f}, "
      f"{np.percentile(medianas_boot, 97.5):.2f}]")

# ¿Contiene μ el intervalo?
mu_real = np.mean(poblacion)
print(f"\nMedia poblacional real (μ): {mu_real:.2f}")
print(f"¿El IC 95% bootstrap contiene μ?: "
      f"{np.percentile(medias_boot, 2.5) <= mu_real <= np.percentile(medias_boot, 97.5)}")
```

### Visualizar la distribución bootstrap

```python
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Bootstrap de la media
axes[0].hist(medias_boot, bins=60, edgecolor='white', color='steelblue', alpha=0.8)
axes[0].axvline(np.mean(muestra_unica), color='blue', linewidth=2, label='Media de la muestra')
axes[0].axvline(mu_real, color='red', linewidth=2, linestyle='--', label=f'μ real = {mu_real:.1f}')
axes[0].axvline(np.percentile(medias_boot, 2.5), color='green', linewidth=1.5, linestyle=':')
axes[0].axvline(np.percentile(medias_boot, 97.5), color='green', linewidth=1.5, linestyle=':',
                label='IC 95%')
axes[0].set_title(f'Bootstrap de la media (R={R})')
axes[0].legend()

# Bootstrap de la mediana
axes[1].hist(medianas_boot, bins=60, edgecolor='white', color='darkorange', alpha=0.8)
axes[1].axvline(np.median(muestra_unica), color='blue', linewidth=2, label='Mediana de la muestra')
axes[1].axvline(np.median(poblacion), color='red', linewidth=2, linestyle='--',
                label=f'Mediana poblacional = {np.median(poblacion):.1f}')
axes[1].axvline(np.percentile(medianas_boot, 2.5), color='green', linewidth=1.5, linestyle=':')
axes[1].axvline(np.percentile(medianas_boot, 97.5), color='green', linewidth=1.5, linestyle=':',
                label='IC 95%')
axes[1].set_title(f'Bootstrap de la mediana (R={R})')
axes[1].legend()

plt.tight_layout()
plt.show()
```

**Preguntas:**
- ¿El intervalo de confianza bootstrap contiene el valor real del parámetro?
- ¿La distribución bootstrap de la media es más angosta o más ancha que la de la mediana?
- ¿Qué forma tiene cada distribución bootstrap?

---

## Ejercicio 4: Probabilidad binomial aplicada a marketing

Tu empresa envía una campaña de email a 5000 contactos. La tasa histórica de conversión es del 2,5 %.

```python
from scipy.stats import binom

n = 5000
p = 0.025
esperado = n * p

print(f"Envíos: {n}")
print(f"Tasa de conversión esperada: {p*100}%")
print(f"Conversiones esperadas: {esperado:.0f}")

# Probabilidad de distintos escenarios
print("\n--- Probabilidades ---")
print(f"P(0 conversiones) = {binom.pmf(0, n, p):.6f}")  # prácticamente 0
print(f"P(exactamente {esperado:.0f}) = {binom.pmf(int(esperado), n, p):.4f}")
print(f"P(≤ 100 conversiones) = {binom.cdf(100, n, p):.4f}")
print(f"P(> 150 conversiones) = {1 - binom.cdf(150, n, p):.4f}")

# Intervalo de predicción del 95%
inferior = binom.ppf(0.025, n, p)
superior = binom.ppf(0.975, n, p)
print(f"\nIntervalo de predicción 95%: [{inferior:.0f}, {superior:.0f}] conversiones")
print(f"Es decir: hay 95% de probabilidad de obtener entre {inferior:.0f} y {superior:.0f} conversiones")

# Visualizar la distribución
x = np.arange(inferior - 10, superior + 10)
y = binom.pmf(x, n, p)

plt.figure(figsize=(12, 5))
plt.bar(x, y, alpha=0.7, color='steelblue')
plt.axvline(esperado, color='red', linewidth=2, linestyle='--', label=f'Esperado: {esperado:.0f}')
plt.axvline(inferior, color='green', linewidth=1.5, linestyle=':')
plt.axvline(superior, color='green', linewidth=1.5, linestyle=':', label=f'IC 95%: [{inferior:.0f}, {superior:.0f}]')
plt.xlabel('Número de conversiones')
plt.ylabel('Probabilidad')
plt.title(f'Distribución binomial: n={n}, p={p}')
plt.legend()
plt.tight_layout()
plt.show()
```

**Interpretación para tu jefe:** "Si mandamos esta campaña, lo más probable es obtener alrededor de 125 conversiones. Pero por variabilidad del azar, podríamos tener entre X e Y conversiones el 95 % de las veces. Si el punto de equilibrio son Z conversiones, la probabilidad de perder plata es W %."

---

## Ejercicio 5: Poisson en operaciones

Tu call center recibe en promedio 15 llamadas por hora. ¿Cuál es la probabilidad de recibir 25 o más en una hora? ¿Necesitás contratar más personal?

```python
from scipy.stats import poisson

λ = 15  # tasa media por hora

# Probabilidad de 25 o más llamadas
p_25_o_mas = 1 - poisson.cdf(24, λ)
print(f"P(25+ llamadas en una hora) = {p_25_o_mas:.4f} = {p_25_o_mas*100:.1f}%")

# Rango típico (95% central)
inf = poisson.ppf(0.025, λ)
sup = poisson.ppf(0.975, λ)
print(f"Rango típico (95%): [{inf:.0f}, {sup:.0f}] llamadas por hora")

# Análisis: ¿necesito más personal para manejar picos?
# Si tenés capacidad para 22 llamadas/hora, ¿con qué frecuencia te desbordás?
p_desborde = 1 - poisson.cdf(22, λ)
print(f"P(desborde con capacidad para 22) = {p_desborde:.4f} = {p_desborde*100:.1f}%")
print(f"Frecuencia esperada: {p_desborde * 8 * 22:.0f} horas con desborde por mes laboral")

# Visualizar
x = np.arange(0, 35)
y = poisson.pmf(x, λ)

plt.figure(figsize=(12, 5))
plt.bar(x, y, alpha=0.7, color='coral')
plt.axvline(λ, color='red', linewidth=2, linestyle='--', label=f'Media (λ={λ})')
plt.axvline(22, color='orange', linewidth=2, linestyle='--', label='Capacidad (22)')
plt.axvspan(23, 35, alpha=0.2, color='red', label='Zona de desborde')
plt.xlabel('Llamadas por hora')
plt.ylabel('Probabilidad')
plt.title(f'Distribución de Poisson: λ = {λ} llamadas/hora')
plt.legend()
plt.tight_layout()
plt.show()
```

---

## Ejercicio 6: Teorema de Bayes — detección de spam

Implementá un detector de spam bayesiano simplificado.

```python
def clasificador_bayes_ingenio(prob_spam_prior, probabilidades_palabras,
                                 palabras_en_email, palabras_clave):
    """
    Estima P(spam | palabras en el email) usando Bayes.

    Args:
        prob_spam_prior: proporción base de spam
        probabilidades_palabras: dict {palabra: P(palabra|spam)}  
        palabras_en_email: lista de palabras en el email a clasificar
        palabras_clave: lista de palabras que usamos como features

    Returns:
        prob_spam_posterior: P(spam | email)
    """
    # Empezamos con el prior
    prob_spam = prob_spam_prior
    prob_no_spam = 1 - prob_spam_prior

    for palabra in palabras_clave:
        if palabra in palabras_en_email:
            # P(palabra | spam) — likelihood de ver esta palabra en spam
            p_dado_spam = probabilidades_palabras[palabra]['spam']
            # P(palabra | no spam)
            p_dado_no_spam = probabilidades_palabras[palabra]['no_spam']

            # Actualizamos con Bayes asumiendo independencia condicional (Naive Bayes)
            prob_spam *= p_dado_spam
            prob_no_spam *= p_dado_no_spam

    # Normalizamos
    return prob_spam / (prob_spam + prob_no_spam)


# Datos: frecuencias simplificadas de palabras
# En la práctica, estas probabilidades se estiman con datos de entrenamiento
palabras_clave = ['gratis', 'oferta', 'viagra', 'reunion', 'informe', 'factura',
                  'millones', 'urgente', 'click', 'adjunto']

# P(palabra | spam) y P(palabra | no spam)
probabilidades = {
    'gratis':   {'spam': 0.15, 'no_spam': 0.01},
    'oferta':   {'spam': 0.20, 'no_spam': 0.03},
    'viagra':   {'spam': 0.08, 'no_spam': 0.0001},
    'reunion':  {'spam': 0.02, 'no_spam': 0.10},
    'informe':  {'spam': 0.03, 'no_spam': 0.12},
    'factura':  {'spam': 0.05, 'no_spam': 0.08},
    'millones': {'spam': 0.10, 'no_spam': 0.005},
    'urgente':  {'spam': 0.12, 'no_spam': 0.02},
    'click':    {'spam': 0.18, 'no_spam': 0.04},
    'adjunto':  {'spam': 0.04, 'no_spam': 0.09},
}

# Prior: el 30% del correo es spam
p_spam_prior = 0.30

# Email 1: típico spam
email1 = ['gratis', 'millones', 'click', 'urgente', 'oferta']
p1 = clasificador_bayes_ingenio(p_spam_prior, probabilidades, email1, palabras_clave)
print(f"Email 1 — Palabras: {email1}")
print(f"  P(spam | email) = {p1:.4f} = {p1*100:.1f}%")
print(f"  Clasificación: {'SPAM' if p1 > 0.5 else 'NO SPAM'}")

# Email 2: típico correo de trabajo
email2 = ['reunion', 'informe', 'adjunto', 'factura']
p2 = clasificador_bayes_ingenio(p_spam_prior, probabilidades, email2, palabras_clave)
print(f"\nEmail 2 — Palabras: {email2}")
print(f"  P(spam | email) = {p2:.6f} = {p2*100:.4f}%")
print(f"  Clasificación: {'SPAM' if p2 > 0.5 else 'NO SPAM'}")

# Email 3: ambiguo
email3 = ['urgente', 'reunion', 'oferta']
p3 = clasificador_bayes_ingenio(p_spam_prior, probabilidades, email3, palabras_clave)
print(f"\nEmail 3 — Palabras: {email3}")
print(f"  P(spam | email) = {p3:.4f} = {p3*100:.1f}%")
print(f"  Clasificación: {'SPAM' if p3 > 0.5 else 'NO SPAM'}")
```

---

## Ejercicio 7 (bonus): Simular el problema de Monty Hall

```python
def monty_hall_simular(n_juegos=10000, cambiar=True):
    """Simula n_juegos del problema de Monty Hall."""
    victorias = 0
    for _ in range(n_juegos):
        # El auto está detrás de una puerta aleatoria (0, 1, 2)
        puerta_auto = np.random.randint(0, 3)
        # El participante elige una puerta aleatoria
        eleccion = np.random.randint(0, 3)

        if cambiar:
            # Monty abre una puerta que NO tiene el auto y NO es la elegida
            puertas_disponibles = [p for p in [0, 1, 2] 
                                   if p != eleccion and p != puerta_auto]
            # ...bueno, en realidad solo queda UNA puerta que Monty no abre
            # porque él abre una con cabra. La otra es nuestra nueva elección.
            puertas_restantes = [p for p in [0, 1, 2] 
                                 if p != eleccion]
            # Si la elección original no es el auto, la otra puerta tiene el auto
            if eleccion != puerta_auto:
                victorias += 1
        else:
            # Se queda con su elección original
            if eleccion == puerta_auto:
                victorias += 1

    return victorias / n_juegos

# Simulamos
p_cambiar = monty_hall_simular(50000, cambiar=True)
p_no_cambiar = monty_hall_simular(50000, cambiar=False)

print(f"Estrategia 'cambiar': {p_cambiar:.4f} ({p_cambiar*100:.1f}%) — Teórico: 0.6667")
print(f"Estrategia 'no cambiar': {p_no_cambiar:.4f} ({p_no_cambiar*100:.1f}%) — Teórico: 0.3333")
print(f"\nCambiar de puerta te da {(p_cambiar/p_no_cambiar):.1f}x más chances de ganar.")
```

---

## Verificación de comprensión

Al terminar esta práctica, deberías poder responder:

1. **Muestreo:** si tomo una muestra de n = 500 de una población, ¿la media muestral es igual a μ? ¿Qué mide el error estándar?

2. **CLT:** ¿por qué la distribución de las medias muestrales tiende a ser normal aunque los datos originales no lo sean?

3. **Bootstrap:** ¿en qué se diferencia el error estándar bootstrap del error estándar teórico σ/√n? ¿Cuándo usarías bootstrap en vez de la fórmula?

4. **Probabilidad:** si P(A) = 0,01 y P(B\|A) = 0,90, ¿P(A y B) es 0,009 o 0,90? ¿Por qué?

5. **Bayes:** un test de enfermedad tiene 99 % de sensibilidad y la enfermedad afecta al 0,1 % de la población. Si el test sale positivo, ¿la probabilidad de tener la enfermedad es ~99 % o mucho menor? ¿Por qué?

---
⬅ [Anterior: 6.7 El teorema de Bayes](07-teorema-de-bayes.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.9 🔧 Checkpoint de salida](09-checkpoint.md)


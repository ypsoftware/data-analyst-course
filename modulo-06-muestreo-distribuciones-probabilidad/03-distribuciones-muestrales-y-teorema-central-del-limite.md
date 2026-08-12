# 6.3: Distribuciones muestrales y teorema central del límite

Esta sección conecta el mundo de la muestra con el mundo de la inferencia. Es **el concepto más importante de la estadística frecuentista**. Si lo entendés bien, todo lo que sigue —intervalos de confianza, pruebas de hipótesis, tests A/B— te va a parecer natural.

> ⬅ [Anterior: 6.2 Sesgo de selección y calidad de los datos](02-sesgo-de-seleccion-y-calidad-de-los-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.4 Probabilidad básica](04-probabilidad-basica.md)

---

## La distribución de los datos vs. la distribución del estadístico

Antes que nada, una distinción que genera mucha confusión:

| Concepto | ¿Qué describe? | Ejemplo |
|---|---|---|
| **Distribución de los datos** | Cómo se distribuyen los valores **individuales** en tu muestra | Los ingresos de 1000 clientes: la mayoría gana entre 2 y 4 millones, unos pocos ganan 50 millones. Es asimétrica. |
| **Distribución muestral** (de un estadístico) | Cómo varía un estadístico (ej. la media) si tomaras **muchas muestras** de la misma población | La media de 1000 muestras distintas de 30 clientes cada una. Esta distribución es simétrica y en forma de campana. |

**Son dos cosas completamente distintas.** Que tus datos individuales sean asimétricos **no impide** que la distribución de las medias muestrales sea simétrica.

> **Ejemplo visual de Bruce:**
> - Arriba: histograma de 1000 ingresos individuales. Es asimétrico (cola larga a la derecha, porque hay gente que gana muchísimo).
> - Medio: histograma de 1000 **medias**, cada una calculada sobre muestras de 5 ingresos. Ya se ve más simétrica.
> - Abajo: histograma de 1000 **medias**, cada una sobre muestras de 20 ingresos. Forma de campana casi perfecta, y mucho más concentrada.

---

## El teorema central del límite (CLT)

El CLT (*Central Limit Theorem*) es la razón por la que la estadística inferencial funciona. Dice lo siguiente (en criollo):

> **Si tomás muestras aleatorias suficientemente grandes de cualquier población, la distribución de las medias muestrales se aproxima a una distribución normal (forma de campana), sin importar la forma de la distribución original de los datos.**

```mermaid
graph LR
    POP["🔴 Población<br/>distribución cualquiera<br/>asimétrica, plana, bimodal..."] -->|"tomar muchas<br/>muestras de tamaño n"| MUESTRAS["🟡 Muestras<br/>x̄₁, x̄₂, x̄₃, ... x̄ₖ"]
    MUESTRAS -->|"n suficientemente<br/>grande"| CAMPANA["🟢 Distribución<br/>de las medias muestrales<br/>~ NORMAL"]
    CAMPANA -.->|"sin importar<br/>la forma original"| POP
```

Tres condiciones necesarias:
1. **Independencia:** las observaciones de la muestra deben ser independientes entre sí (el muestreo aleatorio lo garantiza).
2. **Muestra suficientemente grande:** como regla general, n ≥ 30. Si la población ya es bastante simétrica, con menos alcanza. Si es muy asimétrica, necesitás más.
3. **Varianza finita:** la población no puede tener una dispersión infinita (casi siempre se cumple en datos reales).

### El CLT en acción: una simulación mental

Imaginá que la población es el ingreso de todos los adultos de un país. Ya sabés que esa distribución es asimétrica: cola larga a la derecha (pocos ricos, muchos pobres/clase media).

Ahora hacé esto mentalmente:
1. Tomá una muestra aleatoria de n = 30 adultos y calculá la media. Anotala.
2. Repetí el paso 1 diez mil veces.
3. Hacé un histograma de esas diez mil medias.

Lo que vas a ver es una campana casi perfecta centrada alrededor de la media poblacional real. Y si en vez de n = 30 usaras n = 100, la campana sería más angosta (más precisa).

**Esto es magia estadística y es real.**

---

## La distribución muestral de la media

¿Qué tan dispersas están las medias muestrales alrededor de la media real? Para eso existe un concepto: el **error estándar**.

### Error estándar de la media (SE)

$$
SE = \frac{s}{\sqrt{n}}
$$

Donde:
- s = desviación estándar de la muestra
- n = tamaño de la muestra

El error estándar **no es lo mismo** que la desviación estándar. Repetí esto tres veces:

| Concepto | Mide | Se aplica a |
|---|---|---|
| **Desviación estándar (s)** | Dispersión de los valores individuales | Los datos crudos |
| **Error estándar (SE)** | Dispersión de un estadístico muestral | La media (o cualquier estadístico) calculada sobre muchas muestras |

> **Ejemplo concreto:** medís la altura de 100 personas. La desviación estándar es 8 cm (los individuos varían eso). El error estándar de la media es 8/√100 = 0,8 cm (tu estimación de la media poblacional tiene ese margen de error típico).

### La regla de la raíz cuadrada de n

Para reducir el error estándar **a la mitad**, necesitás **cuadruplicar** el tamaño de muestra. No es lineal. Pasar de n = 100 a n = 400 reduce el SE a la mitad. Pasar de n = 400 a n = 1600 lo reduce a la mitad otra vez.

> **Implicación práctica:** duplicar el tamaño de muestra no duplica la precisión. Hay rendimientos decrecientes. En cierto punto, agregar más datos cuesta más de lo que aporta en precisión.

---

## ¿Por qué importa el CLT?

El CLT es el puente entre la estadística descriptiva (describir lo que ves) y la inferencia (decir algo sobre lo que no ves). Gracias al CLT:

1. **Podés construir intervalos de confianza** (sección 6.5): "la media poblacional está entre X e Y con 95 % de confianza".

2. **Podés hacer pruebas de hipótesis** (sección [7.1 — El marco de la prueba de hipótesis](../modulo-07-pruebas-hipotesis-experimentacion/01-el-marco-de-la-prueba-de-hipotesis.md)): "la diferencia entre el grupo A y el grupo B es estadísticamente significativa".

3. **No necesitás que los datos originales sean normales.** El CLT se encarga de normalizar la distribución del estadístico.

4. **Con muestras suficientemente grandes, muchas fórmulas estadísticas funcionan aunque sus supuestos no se cumplan del todo.** A esto se le llama *robustez*.

---

## El CLT con otras estadísticas

Aunque el CLT se formuló para la media, el principio se extiende:
- La distribución muestral de una **proporción** también es aproximadamente normal para n grande.
- La distribución muestral de una **diferencia de medias** también es aproximadamente normal.
- Muchos otros estadísticos convergen a una distribución normal con muestras grandes.

> **Ejemplo concreto — proporción:** tu tasa de conversión real (poblacional) es del 8 %. Tomás una muestra de 500 visitantes. El error estándar de esa proporción es SE = √(p×(1−p)/n) = √(0,08×0,92/500) ≈ 0,0121 (1,21 puntos porcentuales). Si repitieras el muestreo miles de veces, las tasas de conversión observadas se distribuirían aproximadamente normales alrededor de 8 %, con la mayoría cayendo entre 5,6 % y 10,4 % (±2 SE). Por eso una sola muestra que te dé 11 % no es necesariamente una señal de que algo cambió: sigue dentro del rango que el azar produce con esa muestra.

Para estadísticos donde no hay una fórmula teórica sencilla (como la mediana o un percentil), existe el **bootstrap** (sección 6.5), que estima la distribución muestral empíricamente remuestreando tus propios datos.

---

## Limitaciones del CLT

El CLT no es una varita mágica. Tiene límites:

1. **No funciona con muestras chicas** (n < 30, aproximadamente). Si tu muestra es chica, necesitás que los datos originales sean aproximadamente normales.

2. **No aplica a cualquier estadístico.** La mediana, por ejemplo, no siempre converge a una normal — aunque con muestras grandes y ciertas condiciones, también lo hace.

3. **No corrige el sesgo de muestreo.** Si tu muestra es mala, el CLT te va a dar una distribución normal centrada... alrededor del valor sesgado equivocado.

4. **Las colas de la distribución muestral pueden ser más pesadas de lo que la normal predice.** Para muestras chicas, se usa la distribución t de Student en vez de la normal.

---

## Visualizá el CLT vos mismo

Este código en Python simula el CLT. Tomamos una población asimétrica (ingresos) y vemos cómo la distribución de las medias muestrales se vuelve normal:

```python
import numpy as np
import matplotlib.pyplot as plt

# Simulamos una población con distribución asimétrica (ingresos)
# Usamos una distribución log-normal: cola larga a la derecha
np.random.seed(42)
poblacion = np.random.lognormal(mean=3.0, sigma=0.8, size=100000)

# Tomamos 2000 muestras de tamaño n=30 cada una
n_muestras = 2000
n_por_muestra = 30
medias = []

for _ in range(n_muestras):
    muestra = np.random.choice(poblacion, size=n_por_muestra)
    medias.append(np.mean(muestra))

# Graficamos
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].hist(poblacion, bins=50, edgecolor='white')
axes[0].set_title('Distribución de la población (asimétrica)')
axes[0].axvline(np.mean(poblacion), color='red', linestyle='--', label='Media poblacional')
axes[0].legend()

axes[1].hist(medias, bins=40, edgecolor='white', color='steelblue')
axes[1].set_title(f'Distribución de {n_muestras} medias muestrales\n(n={n_por_muestra} cada una)')
axes[1].axvline(np.mean(poblacion), color='red', linestyle='--', label='Media poblacional')
axes[1].axvline(np.mean(medias), color='green', linestyle='--', label='Media de las medias')
axes[1].legend()

plt.tight_layout()
plt.show()

print(f"Media poblacional: {np.mean(poblacion):.2f}")
print(f"Media de las medias muestrales: {np.mean(medias):.2f}")
print(f"Desviación estándar de la población: {np.std(poblacion):.2f}")
print(f"Error estándar de la media: {np.std(medias):.2f}")
print(f"SE teórico (s/√n): {np.std(poblacion)/np.sqrt(n_por_muestra):.2f}")
```

---

## Conceptos clave de esta sección

| Concepto | Qué significa |
|---|---|
| Distribución muestral | Cómo se distribuye un estadístico (media, proporción) si repitieras el muestreo muchas veces |
| CLT | Las medias muestrales tienden a una distribución normal, sin importar la forma de la población original |
| Error estándar (SE) | La desviación estándar de la distribución muestral; mide la precisión de tu estimación |
| SE = s/√n | Fórmula: a más datos, menor error (pero con rendimientos decrecientes) |
| n ≥ 30 | Regla práctica para que el CLT "arranque" |

---
⬅ [Anterior: 6.2 Sesgo de selección y calidad de los datos](02-sesgo-de-seleccion-y-calidad-de-los-datos.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.4 Probabilidad básica](04-probabilidad-basica.md)


# 6.5: Distribución normal y otras distribuciones clave

En la sección anterior vimos que **la distribución de las medias muestrales** tiende a ser normal. Pero, ¿qué es exactamente la distribución normal? ¿Y qué otras distribuciones aparecen seguido en el análisis de datos? Esta sección responde ambas preguntas.

> ⬅ [Anterior: 6.4 Probabilidad básica](04-probabilidad-basica.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.6 Intervalos de confianza y bootstrap](06-intervalos-de-confianza-y-bootstrap.md)

---

## La distribución normal (o gaussiana)

Es la famosa **curva de campana**. Simétrica, con la mayoría de los valores concentrados alrededor del centro y cada vez menos hacia los extremos.

### Características

- Está completamente definida por dos parámetros: **μ** (media) y **σ** (desviación estándar).
- Es simétrica: la media = la mediana = la moda (las tres coinciden en el centro).
- Tiene forma de campana: unimodal (un solo pico).
- Las colas se extienden al infinito (asintótica: nunca toca el eje x).
- ≈68 % de los datos está dentro de 1 desviación estándar de la media.
- ≈95 % de los datos está dentro de 2 desviaciones estándar.
- ≈99,7 % de los datos está dentro de 3 desviaciones estándar.

```
        ┌─────────────────────────────────────┐
        │          ▄████████████▄              │
        │        ▐█▀▀▀▀▀▀▀▀▀▀▀▀██▌            │
        │       ▐█              █▌             │
        │      ▐█                █▌            │
        │     ▐█      68%        █▌           │
        │     █                ▐█             │
        │    ▐█     ┌─────┐    ▐█              │
        │    █      │95%  │    █               │
        │   ▐█      └─────┘   ▐█               │
        │   █                ▐█                │
        │   █    ┌──────────┐▐█                │
        │  ▐█    │  99.7%   │█                 │
        └──██▄▄▄▄│──────────│▄▄██──────────────┘
          -3σ    -2σ  -1σ   μ   +1σ  +2σ  +3σ
```

> **Ejemplo concreto — aplicando la regla:** el tiempo de entrega de tu servicio de delivery tiene media μ = 35 minutos y desviación estándar σ = 5 minutos (asumiendo que se comporta aproximadamente normal). Entonces: el 68 % de los pedidos llega entre 30 y 40 minutos (μ ± 1σ); el 95 % llega entre 25 y 45 minutos (μ ± 2σ); el 99,7 % llega entre 20 y 50 minutos (μ ± 3σ). Si un cliente reclama porque su pedido tardó 55 minutos, ese valor está a 4 desviaciones estándar de la media — un evento rarísimo bajo el supuesto de normalidad. Como analista, eso te dice que investigues ese pedido puntual (¿hubo un problema con el repartidor?) en vez de asumir que es variación normal del proceso.

### Un mito peligroso

Mucha gente cree que "la mayoría de los datos siguen una distribución normal porque es lo normal". **Falso.** La mayoría de los datos crudos **no** son normales:

- Los ingresos son asimétricos (cola larga a la derecha).
- Los tiempos de espera son asimétricos (cola larga a la derecha).
- Las calificaciones con nota de corte son asimétricas.
- Los conteos (número de visitas, de compras) son discretos y a menudo asimétricos.

**Lo que sí es normal** (bajo el CLT) es la distribución de ciertos **estadísticos muestrales**, como la media. La normal es útil como herramienta de inferencia, no como descripción de datos crudos.

> **Regla práctica:** si alguien te dice "asumí normalidad", preguntale **qué** está asumiendo que es normal. ¿Los datos? ¿Los errores? ¿Las medias muestrales? La respuesta cambia todo.

---

## Puntuaciones z y estandarización

Un **z-score** (o puntuación estándar) te dice a cuántas desviaciones estándar de la media está un valor. Se calcula:

$$z = \frac{x - \mu}{\sigma}$$

Donde:
- x = el valor individual
- μ = la media de la población (o x̄ si usás la muestra)
- σ = la desviación estándar de la población (o s)

> **Ejemplo:** en una clase, la nota media es 70 con desviación estándar de 10. Sacaste 85.
> Tu z-score = (85 − 70) / 10 = **1.5**. Estás a 1.5 desviaciones estándar por encima de la media.
> Si otro estudiante en otro curso sacó 92, con media 80 y desviación 8, su z-score es (92 − 80) / 8 = **1.5**. Ambos tuvieron un rendimiento equivalente relativo a su grupo.

### La normal estándar N(0,1)

Cuando estandarizás todos los valores de una distribución normal, obtenés la **normal estándar**: media = 0, desviación = 1. Esto es útil porque:

- Te permite comparar valores de distribuciones diferentes (como en el ejemplo de las notas).
- Te permite usar tablas de probabilidad universales (hoy reemplazadas por software).
- Es la base de muchas pruebas estadísticas.

```python
from scipy import stats

# Probabilidad de que un valor sea menor o igual a z=1.96
prob = stats.norm.cdf(1.96)
print(f"P(Z ≤ 1.96) = {prob:.4f}")  # 0.9750

# Valor z que acumula el 95% de probabilidad a la izquierda
z = stats.norm.ppf(0.95)
print(f"z para 95% = {z:.4f}")  # ~1.645

# Valor z que acumula el 97.5% (para IC del 95% de dos colas)
z = stats.norm.ppf(0.975)
print(f"z para 97.5% = {z:.4f}")  # ~1.96
```

> **Tip:** el valor 1,96 aparece por todos lados. Es el z-score que deja 2,5 % en cada cola, sumando 5 % total. Por eso un intervalo de confianza del 95 % usa ±1.96 errores estándar.

---

## QQ-Plot: ¿son normales mis datos?

El **QQ-Plot** (gráfico cuantil-cuantil) compara los cuantiles de tus datos con los cuantiles teóricos de una distribución normal. Si los puntos caen aproximadamente sobre la diagonal, tus datos son "aproximadamente normales". Si se desvían, no lo son.

```python
import scipy.stats as stats
import matplotlib.pyplot as plt

# Generamos datos normales y datos asimétricos
datos_normales = np.random.normal(0, 1, 500)
datos_asimetricos = np.random.exponential(2, 500)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

stats.probplot(datos_normales, dist="norm", plot=axes[0])
axes[0].set_title('QQ-Plot: datos normales')

stats.probplot(datos_asimetricos, dist="norm", plot=axes[1])
axes[1].set_title('QQ-Plot: datos asimétricos (exponencial)')

plt.tight_layout()
plt.show()
```

**Cómo leer un QQ-Plot:**

| Lo que ves | Significado |
|---|---|
| Puntos sobre la diagonal | Datos aproximadamente normales |
| Curva hacia arriba en ambos extremos | Colas más pesadas que la normal (datos con más valores extremos) |
| Curva hacia abajo en ambos extremos | Colas más livianas que la normal |
| Curva en forma de U o J | Asimetría pronunciada |

---

## Distribuciones de cola larga (*long-tailed*)

Muchas variables en el mundo real tienen **colas largas**: los valores extremos son más probables de lo que la distribución normal predeciría. Esto es crítico porque subestimar los extremos puede ser catastrófico.

### El problema del cisne negro

Nassim Taleb popularizó la idea: si asumís normalidad en datos financieros, **subestimás groseramente la probabilidad de crashes bursátiles**. Un evento que la normal dice que ocurre "una vez cada 1000 años" puede ocurrir cada 5 o 10 años en la realidad.

> **Ejemplo concreto:** los retornos diarios de acciones como Netflix o Tesla tienen colas mucho más pesadas que la normal. Un movimiento de −10 % en un día es raro, pero no tan raro como la normal predice. Los modelos de riesgo que asumen normalidad fallan espectacularmente en días de crisis.

### ¿Tus datos tienen colas largas?

El QQ-Plot lo muestra claramente: si en los extremos los puntos se alejan de la diagonal hacia arriba (cola derecha) o hacia abajo (cola izquierda), tenés colas pesadas.

---

## La distribución binomial

La binomial modela el **número de éxitos en n ensayos independientes**, donde cada ensayo tiene dos resultados posibles (éxito/fracaso) con probabilidad constante p.

### Características

- **Parámetros:** n (número de ensayos), p (probabilidad de éxito en cada ensayo).
- **Media:** n × p.
- **Varianza:** n × p × (1 − p).
- **Uso típico:** "si envío 200 correos y cada uno tiene 2 % de probabilidad de conversión, ¿cuál es la probabilidad de obtener exactamente 3 conversiones? ¿Y de obtener 0?"

```python
from scipy.stats import binom

# Probabilidad de exactamente 3 conversiones en 200 envíos (p=0.02)
p_exacta = binom.pmf(3, n=200, p=0.02)
print(f"P(X=3) = {p_exacta:.4f}")  # ~0.197 (19.7%)

# Probabilidad de 0 conversiones
p_cero = binom.pmf(0, n=200, p=0.02)
print(f"P(X=0) = {p_cero:.4f}")  # ~0.0176 (1.76%)

# Probabilidad de 5 o menos conversiones
p_acum = binom.cdf(5, n=200, p=0.02)
print(f"P(X≤5) = {p_acum:.4f}")  # ~0.787 (78.7%)

# Valor esperado
print(f"E[X] = n×p = {200 * 0.02}")  # 4 conversiones esperadas
```

> **Aplicación de negocio:** si lanzás una campaña de email marketing a 10 000 contactos con una tasa histórica de conversión del 1,5 %, el valor esperado es 150 conversiones. Con `binom.ppf()` podés calcular el intervalo de predicción: "con 95 % de probabilidad, obtenemos entre X e Y conversiones". Esto te permite presupuestar y establecer expectativas realistas con tu jefe.

### La binomial y Schlitz Beer

En 1981, la cerveza Schlitz hizo una jugada maestra con probabilidad binomial. En vivo durante el Super Bowl, hicieron una cata a ciegas con **100 bebedores de Michelob** (la competencia). Si las cervezas son indistinguibles, cada catador tiene 50 % de probabilidad de preferir Schlitz. Con 100 catadores:

- Probabilidad de que al menos 40 prefieran Schlitz: ~98 %.
- Probabilidad de que al menos 45 prefieran Schlitz: ~86 %.

Schlitz sabía que era casi imposible que la cata saliera mal. Y efectivamente, exactamente el 50 % prefirió Schlitz. Pareció una validación impresionante. En realidad, era probabilidad binomial bien aplicada al marketing.

---

## La distribución de Poisson

La Poisson modela el **número de eventos que ocurren en un intervalo fijo de tiempo o espacio**, cuando los eventos son independientes y ocurren a una tasa constante.

### Características

- **Parámetro:** λ (lambda), la tasa media de ocurrencias por intervalo.
- **Media = λ.**
- **Varianza = λ.**
- **Uso típico:** llamadas a un call center por hora, defectos por metro de tela, accidentes por día en una fábrica, clientes que entran a una tienda por minuto.

```python
from scipy.stats import poisson

# Call center recibe en promedio 12 llamadas por hora
λ = 12

# Probabilidad de exactamente 10 llamadas en una hora
p_10 = poisson.pmf(10, λ)
print(f"P(X=10) = {p_10:.4f}")  # ~0.105 (10.5%)

# Probabilidad de más de 15 llamadas (columna derecha)
p_mas15 = 1 - poisson.cdf(15, λ)
print(f"P(X>15) = {p_mas15:.4f}")  # ~0.155 (15.5%)

# Intervalo con 95% de los casos
inferior = poisson.ppf(0.025, λ)
superior = poisson.ppf(0.975, λ)
print(f"95% de las horas: entre {inferior:.0f} y {superior:.0f} llamadas")
```

> **Aplicación de negocio:** si tu sitio web recibe en promedio 5 pedidos por hora, ¿cuál es la probabilidad de recibir 12 o más en la próxima hora? Con Poisson calculás eso y decidís si necesitás reforzar el equipo de logística. Si la probabilidad es alta, contratás más gente. Si es 0,3 %, asumís el riesgo.

---

## Resumen: qué distribución usar según el tipo de dato

| Tipo de variable | Distribución típica | Ejemplo |
|---|---|---|
| Conteo de éxitos en n ensayos | **Binomial** | Conversiones en 200 envíos |
| Conteo de eventos por intervalo | **Poisson** | Llamadas por hora al call center |
| Variable continua simétrica con muchos factores | **Normal** | Error de medición, altura, presión arterial |
| Variable continua con cola pesada | **Log-normal, Pareto** | Ingresos, tiempo de permanencia en un sitio |
| Tiempo entre eventos | **Exponencial** | Tiempo entre llegadas de clientes |
| Proporción o tasa (para muestras grandes) | **Normal** (vía CLT) | Tasa de conversión en 10 000 visitas |

---

## Conceptos clave de esta sección

| Concepto | En criollo |
|---|---|
| Normal | La curva de campana; ≈68-95-99,7 % dentro de 1, 2, 3 desviaciones |
| z-score | A cuántas desviaciones estándar de la media está un valor |
| QQ-Plot | Gráfico que chequea visualmente si tus datos son normales |
| Cola larga | Los extremos ocurren más seguido de lo que la normal predice |
| Binomial | Contar éxitos en N intentos con probabilidad fija |
| Poisson | Contar eventos raros por unidad de tiempo/espacio |

---
⬅ [Anterior: 6.4 Probabilidad básica](04-probabilidad-basica.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.6 Intervalos de confianza y bootstrap](06-intervalos-de-confianza-y-bootstrap.md)


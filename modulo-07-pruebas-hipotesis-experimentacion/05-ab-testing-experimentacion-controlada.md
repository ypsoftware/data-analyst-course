# 7.5: A/B testing — experimentación controlada

Llegamos a la joya de la corona. Si hay una técnica que separa a las empresas que adivinan de las que saben, es el **A/B testing**. Google, Amazon, Netflix, Booking y básicamente cualquier empresa tecnológica moderna corre cientos (o miles) de experimentos por día. No es exageración: en 2011, Google corrió más de 7,000 experimentos A/B solo en su motor de búsqueda.

Pero el A/B testing no es exclusivo de Silicon Valley. Cualquier negocio con clientes y una métrica que mejorar puede —y debería— experimentar.

> ⬅ [Anterior: 7.4 Pruebas múltiples](04-pruebas-multiples.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.6 Evaluación de programas e inferencia causal](06-evaluacion-de-programas-e-inferencia-causal.md)

---

## ¿Qué es un test A/B?

Un test A/B es un **experimento controlado y aleatorizado** que compara dos versiones de algo para ver cuál funciona mejor:

- Dos colores de botón de compra.
- Dos titulares de email.
- Dos precios para un producto.
- Dos layouts de página de inicio.
- Dos algoritmos de recomendación.

La estructura es siempre la misma:

1. **Grupo de control (A):** recibe la versión actual (el *statu quo*).
2. **Grupo de tratamiento (B):** recibe la nueva versión (la que querés probar).
3. **Asignación aleatoria:** cada usuario se manda a A o B al azar. Esto es **lo más importante de todo**.
4. **Medición:** registrás la métrica objetivo (conversión, clics, ingresos, retención) en ambos grupos.
5. **Comparación estadística:** calculás si la diferencia observada es significativa.

---

## ¿Por qué aleatorizar? El problema de la confusión

La aleatorización no es un detalle técnico: es **el fundamento lógico** que le da validez al experimento.

**Ejemplo de lo que NO hay que hacer.** Querés probar si cambiar el texto del email de negro a azul aumenta los clics. Se te ocurre una idea "práctica": a los suscriptores de menos de 35 años les mandás texto azul; a los de 35 y más, texto negro.

Hacés la prueba y resulta que el grupo de texto azul clickea más. ¿Conclusión? **No podés concluir nada.** El grupo azul era más joven. Quizá los jóvenes cliquean más sin importar el color. Quizá el color azul funciona, pero el grupo de mayor edad no lo vio por otras razones. Hay **dos diferencias** entre los grupos (edad y color), y no podés separar cuál causó el efecto.

Este error se llama **confusión** (confounding): una variable externa (edad) está mezclada con tu tratamiento (color) y distorsiona todo. La aleatorización lo resuelve de raíz: al asignar al azar, **en valor esperado**, ambos grupos son idénticos en todo —edad, género, ingresos, historial, nivel educativo, lo que se te ocurra— excepto en el tratamiento.

---

```mermaid
flowchart TD
    DEF["🎯 Definir métrica objetivo<br/>y efecto mínimo detectable"] --> SIZE["📏 Calcular tamaño de muestra<br/>potencia = 80%, α = 0.05"]
    SIZE --> RAND["🎲 Aleatorizar<br/>asignar usuarios a A (control)<br/>y B (tratamiento)"]
    RAND --> COLLECT["📊 Recolectar datos<br/>NO mirar resultados antes<br/>de alcanzar el N planeado"]
    COLLECT --> CALC["📐 Calcular significancia<br/>p-valor, intervalo de confianza"]
    CALC --> DEC{"¿Resultado<br/>significativo?"}
    DEC -->|"✅ Sí"| ROLL["🚀 Desplegar ganador<br/>a todos los usuarios"]
    DEC -->|"❌ No"| LEARN["📚 Aprender<br/>documentar, probar<br/>otra variante"]
    LEARN --> DEF
    ROLL --> DEF
```

## Paso a paso: cómo diseñar y ejecutar un test A/B

Vamos a simular un caso completo de principio a fin.

**El escenario.** Trabajás en una plataforma de e-learning. Actualmente el botón de inscripción a cursos dice "Inscribirme". El equipo de marketing propone cambiarlo a "Empezá a aprender hoy". Quieren saber cuál genera más inscripciones.

### Paso 1: Definir la métrica y la hipótesis

Este paso sigue el marco que ya viste en detalle en la [sección 7.1 (El marco de la prueba de hipótesis)](01-el-marco-de-la-prueba-de-hipotesis.md). Si no recordás la lógica de H₀, H₁ o el nivel de significancia α, pegale una releída rápida antes de seguir.

- **Métrica objetivo (*success metric*):** tasa de conversión a inscripción (inscripciones ÷ visitantes únicos que vieron el botón).
- **H₀:** El nuevo texto no cambia la tasa de conversión (p_nuevo = p_actual).
- **H₁:** El nuevo texto cambia la tasa de conversión (p_nuevo ≠ p_actual). Prueba de dos colas.
- **α = 0.05.**

### Paso 2: Calcular el tamaño de muestra necesario

Este paso se saltea con frecuencia y es un error grave. Lanzar un test sin saber cuántos datos necesitás es como salir a navegar sin saber cuánta nafta tenés.

Para calcularlo, necesitás estimar o decidir:

- **Tasa de conversión base:** cuánto convierte el botón actual. Supongamos 10% (0.10).
- **Efecto mínimo detectable (MDE):** la mejora mínima que te importa. Si el nuevo texto solo mejora 0.01 puntos porcentuales, no vale la pena el esfuerzo de cambiar. Supongamos que te importa una mejora de 2 puntos porcentuales (de 10% a 12%).
- **Potencia deseada:** 80% (estándar).
- **Nivel de significancia α:** 0.05.

```python
from statsmodels.stats.power import zt_ind_solve_power

# Proporciones bajo H0 y H1
p0 = 0.10   # tasa actual
p1 = 0.12   # tasa objetivo (2 pp de mejora)

# Tamaño del efecto para prueba de proporciones (Cohen's h)
import numpy as np
from scipy import stats
effect_size = 2 * (np.arcsin(np.sqrt(p1)) - np.arcsin(np.sqrt(p0)))

n_por_grupo = zt_ind_solve_power(
    effect_size=effect_size,
    alpha=0.05,
    power=0.80,
    ratio=1.0,        # grupos balanceados (mismo tamaño)
    alternative='two-sided'
)

print(f"Visitantes necesarios por grupo: {n_por_grupo:.0f}")
print(f"Total de visitantes necesarios: {2 * n_por_grupo:.0f}")
```

**Resultado típico:** alrededor de 3,500 a 3,800 visitantes por grupo, dependiendo del método. Con tráfico de 1,000 visitantes por día, necesitás entre 7 y 8 días de experimento.

**Moraleja:** detectar diferencias chicas requiere muestras grandes. Si tu sitio tiene 50 visitantes por día, no vas a detectar una mejora de 2 pp en un tiempo razonable. En ese caso, o aceptás solo detectar mejoras más grandes (> 5 pp), o reconsiderás si el A/B testing es la herramienta correcta para tu escala.

### Paso 3: Aleatorizar y recolectar datos

```python
import numpy as np

np.random.seed(42)
n = 3800  # visitantes por grupo

# Simulamos los datos del experimento
# Grupo A (control): tasa real = 10%
# Grupo B (tratamiento): tasa real = 12% (el nuevo texto sí funciona)
conversiones_a = np.random.binomial(1, 0.10, n)
conversiones_b = np.random.binomial(1, 0.12, n)

tasa_a = conversiones_a.mean()
tasa_b = conversiones_b.mean()

print(f"Grupo A (control): {conversiones_a.sum():.0f} conversiones / {n} = {tasa_a:.4f} ({tasa_a*100:.2f}%)")
print(f"Grupo B (nuevo):   {conversiones_b.sum():.0f} conversiones / {n} = {tasa_b:.4f} ({tasa_b*100:.2f}%)")
print(f"Diferencia: {(tasa_b - tasa_a)*100:.2f} puntos porcentuales")
```

### Paso 4: Calcular significancia estadística

```python
from scipy.stats import chi2_contingency

# Tabla de contingencia
tabla = [[conversiones_a.sum(), n - conversiones_a.sum()],
         [conversiones_b.sum(), n - conversiones_b.sum()]]

chi2, p_valor, gl, _ = chi2_contingency(tabla)
print(f"χ² = {chi2:.4f}, p-valor = {p_valor:.4f}")
```

### Paso 5: Interpretar con criterio de negocio

- **p-valor < 0.05:** estadísticamente significativo. La diferencia probablemente no es azar.
- **Pero además preguntate:** ¿la mejora de 2 pp justifica el costo de implementar el cambio? ¿El intervalo de confianza de la diferencia incluye valores que también serían atractivos (o preocupantes)?
- **Calculá el intervalo de confianza** para la diferencia:

```python
# Intervalo de confianza del 95% para la diferencia de proporciones
from statsmodels.stats.proportion import proportion_confint

ic_a = proportion_confint(conversiones_a.sum(), n, method='wilson')
ic_b = proportion_confint(conversiones_b.sum(), n, method='wilson')

print(f"IC 95% para A: [{ic_a[0]*100:.2f}%, {ic_a[1]*100:.2f}%]")
print(f"IC 95% para B: [{ic_b[0]*100:.2f}%, {ic_b[1]*100:.2f}%]")

# IC para la diferencia (aproximación)
se = np.sqrt(tasa_a*(1-tasa_a)/n + tasa_b*(1-tasa_b)/n)
dif = tasa_b - tasa_a
ic_dif = (dif - 1.96*se, dif + 1.96*se)
print(f"IC 95% para la diferencia: [{ic_dif[0]*100:.2f} pp, {ic_dif[1]*100:.2f} pp]")
```

---

## Tamaño del efecto vs. significancia estadística

Este es uno de los errores más comunes del analista principiante: confundir "significativo" con "importante".

- **Significancia estadística:** ¿es improbable que esta diferencia sea fruto del azar?
- **Tamaño del efecto:** ¿qué tan grande es la diferencia?

Con suficiente cantidad de datos, cualquier diferencia ridícula se vuelve estadísticamente significativa. Si medís un millón de visitantes, detectarás como "significativa" una mejora de 0.001 puntos porcentuales. Pero eso no significa que valga la pena mover un dedo para implementar el cambio.

**Siempre reportá ambas cosas:**

> *"El nuevo botón aumentó la conversión en 1.8 puntos porcentuales (IC 95%: [0.9, 2.7], p = 0.0001). Esto representa aproximadamente 360 inscripciones adicionales por mes dado nuestro tráfico actual."*

Notá que reportamos: (1) el efecto estimado, (2) su precisión (intervalo de confianza), (3) la significancia (p-valor), y (4) la traducción a impacto de negocio.

---

## Efecto práctico: ¿cuánto importa?

Para cuantificar si un efecto es "grande" o "chico", existe el **d de Cohen**:

```
d = (media_B − media_A) / desviación_estándar_combinada
```

| d de Cohen | Interpretación |
|---|---|
| ~0.2 | Efecto pequeño |
| ~0.5 | Efecto mediano |
| ~0.8 | Efecto grande |

Una diferencia de 2 pp en conversión puede ser enorme si tu línea base es 3% (aumento del 67%), o insignificante si tu línea base es 50% (aumento del 4%). El contexto del negocio es el juez final.

---

## Champion / Challenger: el framework de mejora continua

Una vez que corriste un test y encontraste un ganador, ¿terminó todo? No. El A/B testing no es un evento único, es un **proceso continuo**. El framework **Champion/Challenger** (Campeón/Retador) lo organiza:

1. Tu versión actual es el **campeón**.
2. Diseñás una nueva versión: el **retador**.
3. Corrés un test A/B: campeón vs. retador.
4. Si el retador gana con significancia, se convierte en el nuevo campeón.
5. Diseñás un nuevo retador y volvés al paso 3.

Las empresas más maduras en experimentación tienen decenas de tests corriendo en paralelo, cada uno comparando al campeón actual contra un nuevo retador. Es evolución darwiniana aplicada a producto.

---

## A/A testing: ¿está bien calibrada tu maquinaria?

Un **test A/A** es un experimento donde **ambos grupos reciben exactamente lo mismo**. Es como calibrar una balanza: ponés el mismo peso en ambos platos y verificás que marque cero.

**¿Para qué sirve?**

1. **Validar que tu sistema de aleatorización funciona.** Si los grupos no difieren en nada, no deberías encontrar diferencias significativas. Si las encontrás, algo está roto.
2. **Verificar que tu infraestructura de medición no tenga bugs.** A veces un error de código hace que un grupo se mida distinto que el otro.
3. **Confirmar que no haya sesgos ocultos.** Si ciertos usuarios siempre caen en el grupo A por cómo está armado el sistema, un A/A test lo revela.

Un A/A test debería dar un p-valor **no significativo** la mayoría de las veces. Si hacés 20 tests A/A y encontrás 5 significativos, tu infraestructura de experimentación tiene un problema serio.

**Regla práctica:** antes de lanzar tu primer test A/B en una plataforma nueva, corré un test A/A para asegurarte de que todo el pipeline —aleatorización, tracking, análisis— funciona correctamente.

---

## Twyman's Law: "cualquier figura interesante suele estar mal"

Esta ley, formulada por el estadístico británico A.E. Twyman, es el antídoto contra la emoción fácil:

> *"Any figure that looks interesting or different is usually wrong."*

Traducción libre: **si un número te llama la atención por lo raro que es, lo más probable es que sea un error.**

Ejemplos clásicos:
- Un cliente con $99,999 de gasto en un mes. Casi seguro es un código de error de la base de datos, no un cliente real.
- Una tasa de conversión del 98% en un grupo de tratamiento. Algo falló en el tracking.
- Una diferencia de $500 en ticket promedio entre dos grupos idénticos. Revisá la aleatorización.

Antes de celebrar un resultado "increíble", aplicá Twyman's Law: revisá los datos crudos, buscá outliers, verificá que los tamaños de grupo sean los correctos, chequeá que tu código no tenga un bug.

---

## Preguntas trampa en A/B testing

**"El p-valor bajó de 0.05. ¿Paro el test?"**

No. No mires el p-valor cada cinco minutos. Eso se llama *peeking* (espiar) y es una forma de p-hacking. Si chequeás el p-valor repetidamente mientras recolectás datos, la probabilidad real de error tipo I no es 5% sino mucho mayor (~20-30% dependiendo de la frecuencia con que espiás).

La solución: definí el tamaño de muestra de antemano (paso 2) y **no mires los resultados hasta alcanzarlo**. Si necesitás mirar antes por razones de negocio, usá métodos de monitoreo secuencial (*sequential testing*) que ajustan los umbrales de significancia para contemplar el espionaje.

**"Hice 5 variantes contra el control. ¿Uso α = 0.05 para cada una?"**

No. Estás haciendo 5 pruebas simultáneas: corregí por pruebas múltiples (sección 7.4). Bonferroni o Benjamini-Hochberg. O usá ANOVA para probar si al menos una difiere, y después comparaciones post-hoc.

**"La diferencia es significativa pero chiquita. ¿Qué hago?"**

Preguntale a tu gerente de producto, no al p-valor. La decisión de implementar o no es de negocio. Tu trabajo como analista es reportar con precisión: "el nuevo botón mejora la conversión en 0.3 pp (IC 95%: 0.1–0.5 pp, p = 0.01). Esto equivale a ~50 ventas adicionales por mes. El costo de implementación es X." Ellos deciden.

---

## La ética del A/B testing

Un punto importante antes de cerrar: el A/B testing **es experimentación con personas**. Tus usuarios son los sujetos del experimento. Esto conlleva responsabilidades éticas:

- **No experimentes con cosas que puedan causar daño.** Cambiar el color de un botón es inocuo. Manipular emociones para ver si usuarios deprimidos compran más (como hizo Facebook en 2014 sin consentimiento) no lo es.
- **Transparencia.** Idealmente, tus términos de servicio deberían mencionar que realizás experimentos para mejorar el producto.
- **No discrimines.** Un test que ofrece peores precios a ciertos grupos demográficos puede ser ilegal, además de poco ético.
- **Riesgo mínimo.** La mayoría de los A/B tests de marketing tienen riesgo insignificante para el usuario. Pero es tu deber evaluarlo en cada caso.

---

En la próxima sección vamos a ir más allá del experimento controlado y explorar la pregunta más difícil de todas: **¿cómo evaluás el impacto de algo que no podés experimentar?** (Por ejemplo: ¿ir a la universidad aumenta tu salario, o los que van a la universidad ya iban a ganar más de todas formas?)

---
⬅ [Anterior: 7.4 Pruebas múltiples](04-pruebas-multiples.md) &nbsp; | &nbsp; ▶ [Siguiente: 7.6 Evaluación de programas e inferencia causal](06-evaluacion-de-programas-e-inferencia-causal.md)


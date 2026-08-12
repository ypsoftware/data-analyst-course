# 6.7: El teorema de Bayes

El teorema de Bayes es una de las ideas más poderosas de la estadística, y la base de una familia entera de métodos (los "métodos bayesianos"). Su belleza está en que describe matemáticamente algo que todos hacemos intuitivamente: **actualizar nuestras creencias cuando recibimos evidencia nueva**.

> ⬅ [Anterior: 6.6 Intervalos de confianza y bootstrap](06-intervalos-de-confianza-y-bootstrap.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md)

---

## La fórmula de Bayes

$$P(A|B) = \frac{P(B|A) \times P(A)}{P(B)}$$

Parece intimidante. No lo es. Vamos por partes:

| Símbolo | Nombre | Significado |
|---|---|---|
| P(A) | **Probabilidad a priori** (prior) | Lo que creías antes de ver la evidencia |
| P(B\|A) | **Verosimilitud** (likelihood) | Qué tan probable es la evidencia B si A es verdadero |
| P(B) | **Evidencia total** | Qué tan probable es B en general (sumando todos los casos) |
| P(A\|B) | **Probabilidad a posteriori** (posterior) | Lo que creés **después** de ver la evidencia |

> **En criollo:** el teorema de Bayes te dice cómo pasar de "mi creencia inicial era P(A)" a "ahora que vi la evidencia B, mi creencia actualizada es P(A|B)".

---

## Derivación intuitiva: por qué Bayes tiene sentido

El teorema de Bayes se deriva directamente de la definición de probabilidad condicional. No es magia, es álgebra:

Sabemos que:
$$P(A|B) = \frac{P(A \text{ y } B)}{P(B)}$$

Y también:
$$P(B|A) = \frac{P(A \text{ y } B)}{P(A)} \quad \Rightarrow \quad P(A \text{ y } B) = P(B|A) \times P(A)$$

Sustituyendo:
$$P(A|B) = \frac{P(B|A) \times P(A)}{P(B)}$$

Eso es todo. Tres líneas de álgebra.

---

## Ejemplo clásico: el diagnóstico médico

Sos médico. Un paciente llega con manchas rojas. Sospechás sarampión. Pero no todos los que tienen manchas rojas tienen sarampión. Querés saber:

$$P(\text{sarampión} | \text{manchas rojas})$$

Es decir: **dado que veo manchas rojas, ¿cuál es la probabilidad de que sea sarampión?**

Calcular esto directamente es difícil: tendrías que pensar en todas las causas posibles de manchas rojas. En cambio, Bayes te permite calcularlo con tres piezas más fáciles de obtener:

1. **P(manchas rojas | sarampión)** — si alguien tiene sarampión, ¿qué tan probable es que tenga manchas rojas? Muy alta, digamos 0,95 (95 %).

2. **P(sarampión)** — ¿qué tan común es el sarampión en la población? Digamos 0,001 (0,1 %, o 1 de cada 1000).

3. **P(manchas rojas)** — ¿qué tan común es tener manchas rojas por cualquier causa? Digamos 0,02 (2 % de la población tiene manchas rojas en algún momento).

Aplicamos Bayes:

$$P(\text{sarampión} | \text{manchas}) = \frac{0{,}95 \times 0{,}001}{0{,}02} = \frac{0{,}00095}{0{,}02} = 0{,}0475 \approx 4{,}8\%$$

**Resultado:** aunque el paciente tiene manchas rojas y el sarampión casi siempre las produce, la probabilidad de que realmente tenga sarampión es solo ~4,8 %. ¿Por qué tan baja? Porque el sarampión es muy raro (prior bajo). La mayoría de las personas con manchas rojas tienen otra cosa (alergia, calor, infección menor).

Esto es **contraintuitivo** y por eso Bayes es tan valioso: corrige nuestra tendencia a sobreestimar la probabilidad cuando vemos evidencia llamativa pero la condición subyacente es rara.

---

## Un ejemplo de negocio: detección de fraude

Tu sistema de pagos detecta transacciones sospechosas. Querés saber: **dado que una transacción fue marcada como sospechosa por el sistema, ¿cuál es la probabilidad de que realmente sea fraude?**

Datos:
- Solo 1 de cada 2000 transacciones es fraudulenta: **P(fraude) = 0,0005**.
- Cuando hay fraude, el sistema lo detecta el 98 % de las veces (2 % de falsos negativos): **P(marcada | fraude) = 0,98**.
- Cuando NO hay fraude, el sistema igual marca erróneamente el 0,3 % (falsos positivos): **P(marcada | no fraude) = 0,003**.

Primero calculamos P(marcada), la probabilidad total de que una transacción sea marcada:

$$P(\text{marcada}) = P(\text{marcada}|\text{fraude}) \times P(\text{fraude}) + P(\text{marcada}|\text{no fraude}) \times P(\text{no fraude})$$

$$P(\text{marcada}) = 0{,}98 \times 0{,}0005 + 0{,}003 \times 0{,}9995$$

$$P(\text{marcada}) = 0{,}00049 + 0{,}0029985 = 0{,}0034885 \approx 0{,}349\%$$

Ahora aplicamos Bayes:

$$P(\text{fraude} | \text{marcada}) = \frac{P(\text{marcada}|\text{fraude}) \times P(\text{fraude})}{P(\text{marcada})} = \frac{0{,}98 \times 0{,}0005}{0{,}0034885}$$

$$= \frac{0{,}00049}{0{,}0034885} \approx 0{,}14 = 14\%$$

**Resultado impactante:** a pesar de que el sistema tiene 98 % de sensibilidad, **solo el 14 % de las transacciones marcadas son realmente fraude**. El 86 % restante son falsas alarmas. Esto ocurre porque el fraude es extremadamente raro (prior bajísimo), y la pequeña tasa de falsos positivos (0,3 %) aplicada a millones de transacciones legítimas genera un mar de falsas alarmas que ahoga las detecciones reales.

> **Lección de negocio:** ningún sistema automático de detección es perfecto. Siempre hay que considerar la tasa base (prior) antes de interpretar un resultado positivo. Esto aplica a detección de fraude, spam, mantenimiento predictivo, y cualquier clasificador binario sobre eventos raros.

---

## Los tres componentes en profundidad

### El prior P(A): tu creencia antes de la evidencia

El prior refleja lo que sabés (o creés) **antes** de mirar los datos nuevos. Puede venir de:
- **Datos históricos:** "el 2 % de nuestros clientes se da de baja cada mes" (tasa base).
- **Conocimiento experto:** "en esta industria, el margen bruto rara vez supera el 40 %".
- **Estudios previos:** "meta-análisis de 50 estudios estima que el efecto es de 0,3".

> **Importante:** el prior no es una opinión caprichosa. Es información cuantificable. Dos analistas pueden tener priors distintos, y Bayes les da una forma de actualizarlos con los mismos datos y converger a conclusiones similares.

### La verosimilitud P(B|A): qué tan probable es la evidencia bajo la hipótesis

Si A fuera verdad, ¿con qué frecuencia veríamos B? En el ejemplo de fraude: si realmente es fraude, ¿el sistema lo marca el 98 % de las veces? Ese 0,98 es la verosimilitud.

### La evidencia total P(B): qué tan probable es B en general

P(B) se calcula como la suma ponderada de P(B|A) × P(A) para todas las hipótesis posibles. Es el "promedio" de qué tan probable es observar B, considerando todas las explicaciones. En muchos casos prácticos, P(B) actúa como una constante de normalización: no necesitás calcularla si solo querés **comparar** probabilidades entre hipótesis.

---

## Bayes en Python

```python
def bayes(prior, likelihood, prob_evidencia_total):
    """
    Calcula la probabilidad posterior usando el teorema de Bayes.

    Args:
        prior: P(H) - probabilidad a priori de la hipótesis
        likelihood: P(E|H) - probabilidad de la evidencia dado H
        prob_evidencia_total: P(E) - probabilidad total de la evidencia

    Returns:
        posterior: P(H|E) - probabilidad actualizada de H dado E
    """
    return (likelihood * prior) / prob_evidencia_total

# Ejemplo: fraude
p_fraude = 0.0005              # prior
p_detecta_dado_fraude = 0.98   # likelihood
p_marcada_total = 0.0034885    # P(E)
p_fraude_dado_marcada = bayes(p_fraude, p_detecta_dado_fraude, p_marcada_total)
print(f"P(fraude | marcada) = {p_fraude_dado_marcada:.4f} = {p_fraude_dado_marcada*100:.1f}%")
```

### Comparando dos hipótesis sin calcular P(E)

Si solo querés saber **cuál hipótesis es más probable** (no el valor exacto), podés comparar los numeradores, porque P(E) es el mismo para ambas:

```python
# Comparar "es fraude" vs "no es fraude"
# Numerator para H = fraude
num_fraude = 0.98 * 0.0005

# Numerator para H = no fraude
p_no_fraude = 1 - 0.0005
p_detecta_dado_no_fraude = 0.003
num_no_fraude = p_detecta_dado_no_fraude * p_no_fraude

odds = num_fraude / num_no_fraude
print(f"El fraude es {odds:.4f} veces el numerador de no-fraude")
# P(fraude|marcada) se puede calcular como num_fraude / (num_fraude + num_no_fraude)
p_fraude_posterior = num_fraude / (num_fraude + num_no_fraude)
print(f"P(fraude|marcada) = {p_fraude_posterior:.4f}")
```

---

## Aplicaciones de negocio del teorema de Bayes

### 1. Actualizar el riesgo de fuga de clientes (churn)

- **Prior:** el mes pasado, la tasa de churn fue del 3 %.
- **Evidencia:** este cliente no usó el producto en los últimos 7 días.
- **Likelihood:** el 40 % de los clientes que se fueron NO usaron el producto en sus últimos 7 días. Solo el 5 % de los que se quedaron tuvieron 7 días de inactividad.
- **Posterior:** P(churn | 7 días inactivo) se dispara. Ahora sabés a quién llamar.

### 2. Mantenimiento predictivo

- **Prior:** el 1 % de las máquinas falla cada mes.
- **Evidencia:** una máquina específica aumentó su temperatura 15 °C sobre lo normal.
- **Likelihood:** el 70 % de las máquinas que fallaron mostraron ese aumento térmico la semana anterior. Solo el 2 % de las máquinas sanas lo muestran.
- **Posterior:** probabilidad de falla actualizada. Priorizás esa máquina para mantenimiento.

### 3. Priorización de leads de ventas

- **Prior:** el 5 % de los leads se convierten en clientes.
- **Evidencia:** este lead visitó la página de precios dos veces.
- **Likelihood:** el 35 % de los leads que convirtieron visitaron la página de precios dos veces. Solo el 8 % de los que no convirtieron lo hicieron.
- **Posterior:** probabilidad de conversión actualizada. El vendedor llama a este lead primero.

---

## Bayes y el pensamiento analítico

El teorema de Bayes formaliza el ciclo del método científico:

```mermaid
flowchart LR
    PRIOR["🔵 Prior<br/>creencia inicial<br/>ej: P(fraude) = 2%"] --> EVID["🟡 Evidencia<br/>datos nuevos<br/>ej: transacción en país raro"]
    EVID --> POST["🟢 Posterior<br/>creencia actualizada<br/>ej: P(fraude | evidencia) = 35%"]
    POST -.->|"se convierte en<br/>el nuevo prior"| PRIOR2["🔵 Prior<br/>para la siguiente<br/>transacción"]
    PRIOR2 --> EVID2["🟡 Nueva evidencia..."]
```

1. **Tenés una hipótesis** (prior).
2. **Recolectás evidencia** (datos).
3. **Actualizás tu creencia** (posterior), que se convierte en el nuevo prior para la próxima ronda.

Esta es la esencia del pensamiento analítico basado en evidencia que promueven Provost y Fawcett. El analista que aprende a pensar en términos bayesianos —"¿qué creía antes, qué dicen los datos ahora, cómo actualizo?"— razona con más claridad que el que solo busca "el número mágico" en los datos.

---

## El problema de Monty Hall (bonus track)

Este es el ejemplo más famoso de probabilidad contraintuitiva. En el programa *Let's Make a Deal*, el participante elige una de tres puertas. Detrás de una hay un auto; detrás de las otras dos, cabras. Después de que el participante elige, el conductor **abre una de las otras dos puertas** revelando una cabra, y ofrece cambiar de puerta. **¿Conviene cambiar?**

**Respuesta: SÍ. Cambiar duplica tus chances de ganar (de 1/3 a 2/3).**

¿Por qué? Cuando elegiste inicialmente, tenías 1/3 de acertar. El conductor **sabe** dónde está el auto y **siempre** abre una puerta con cabra. Si tu elección inicial fue incorrecta (probabilidad 2/3), la otra puerta que queda tiene el auto. Cambiar te da el auto en esos 2/3 de los casos.

La intuición falla porque sentimos que "quedan dos puertas, 50/50". Pero el conductor no abre una puerta al azar — su acción contiene información. Esta es la esencia de la probabilidad condicional: la información nueva cambia las probabilidades, aunque no lo parezca.

---

## Conceptos clave de esta sección

| Concepto | Significado |
|---|---|
| Prior P(A) | Creencia antes de ver los datos |
| Likelihood P(B\|A) | ¿Qué tan probable es la evidencia si A es cierto? |
| Posterior P(A\|B) | Creencia actualizada después de ver los datos |
| Evidencia P(B) | Probabilidad total de B, considerando todas las hipótesis |
| Tasa base | Frecuencia natural del evento (el prior) — ignorarla es un error común |
| Actualización bayesiana | Ciclo: prior → datos → posterior = nuevo prior → más datos → ... |

---
⬅ [Anterior: 6.6 Intervalos de confianza y bootstrap](06-intervalos-de-confianza-y-bootstrap.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.8 Práctica — muestreo, bootstrap y probabilidad en Python](08-practica-muestreo-bootstrap-probabilidad-python.md)


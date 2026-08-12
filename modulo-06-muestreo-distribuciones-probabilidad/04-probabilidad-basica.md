# 6.4: Probabilidad básica

La probabilidad es el lenguaje que usamos para cuantificar la incertidumbre. Como analista, la usás para responder preguntas como: ¿qué tan probable es que este cliente compre? ¿Cuál es el riesgo de que el próximo mes las ventas caigan más de 10 %? ¿Debo comprar la garantía extendida de esta impresora?

> ⬅ [Anterior: 6.3 Distribuciones muestrales y teorema central del límite](03-distribuciones-muestrales-y-teorema-central-del-limite.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.5 Distribución normal y otras distribuciones clave](05-distribucion-normal-y-otras-distribuciones-clave.md)

---

## Conceptos fundamentales

| Término | Definición | Ejemplo |
|---|---|---|
| **Experimento aleatorio** | Proceso cuyo resultado no se conoce con certeza de antemano | Lanzar un dado |
| **Espacio muestral (S)** | Conjunto de todos los resultados posibles | {1, 2, 3, 4, 5, 6} |
| **Evento (A, B...)** | Subconjunto del espacio muestral | "Sale un número par" = {2, 4, 6} |
| **Probabilidad P(A)** | Número entre 0 y 1 que mide qué tan verosímil es A | P(par) = 3/6 = 0,5 |

### Interpretación frecuentista

La probabilidad se interpreta como la **frecuencia relativa a largo plazo**. Si digo que la probabilidad de que un cliente compre es 0,03 (3 %), significa que si expusiera a 10 000 clientes similares a la misma oferta, esperaría ~300 compras. No significa que el próximo cliente tenga exactamente 3 % de chances "en su interior". La probabilidad describe el proceso, no el evento individual.

---

## Reglas básicas de probabilidad

### 1. La probabilidad está entre 0 y 1

$$0 \leq P(A) \leq 1$$

- P(A) = 0: evento imposible.
- P(A) = 1: evento seguro.
- Todo lo demás está en el medio.

### 2. La suma de todas las probabilidades es 1

$$P(S) = 1$$

Si tirás un dado, P(1) + P(2) + ... + P(6) = 1.

### 3. Probabilidad del complemento

$$P(\text{no } A) = 1 - P(A)$$

> **Ejemplo:** si la probabilidad de que un vuelo se atrase es 0,15, la probabilidad de que llegue a horario es 1 − 0,15 = 0,85.

---

## Eventos mutuamente excluyentes

Dos eventos son mutuamente excluyentes si **no pueden ocurrir al mismo tiempo**. Por ejemplo, al tirar un dado, "sale 1" y "sale 6" son mutuamente excluyentes.

Para eventos mutuamente excluyentes:

$$P(A \text{ o } B) = P(A) + P(B)$$

> **Ejemplo:** al tirar un dado, P(1 o 6) = P(1) + P(6) = 1/6 + 1/6 = 1/3.

### Cuidado con la suma cuando NO son excluyentes

Si los eventos se solapan, no podés simplemente sumar — estarías contando dos veces la intersección:

$$P(A \text{ o } B) = P(A) + P(B) - P(A \text{ y } B)$$

> **Ejemplo:** en un mazo de 52 cartas, ¿probabilidad de sacar un 5 **o** un corazón? P(5) = 4/52, P(corazón) = 13/52, P(5 de corazones) = 1/52. Entonces P(5 o corazón) = 4/52 + 13/52 − 1/52 = 16/52 ≈ 0,308.

---

## Independencia de eventos

Dos eventos son **independientes** si saber que uno ocurrió **no cambia** la probabilidad del otro.

$$P(A \text{ y } B) = P(A) \times P(B) \quad \text{(solo si son independientes)}$$

> **Ejemplo:** tirás un dado dos veces. P(sacar 6 en la primera Y sacar 6 en la segunda) = 1/6 × 1/6 = 1/36.

### Eventos dependientes (lo más común en la vida real)

En el mundo real, la mayoría de los eventos **no son independientes**. Saber que llovió hoy cambia la probabilidad de que llueva mañana. Saber que un cliente compró el mes pasado cambia la probabilidad de que compre este mes.

> **Ejemplo:** dos motores de avión fallando NO son independientes. Si un motor falla por una bandada de pájaros, el otro también está en riesgo. Asumir independencia donde no la hay puede ser catastrófico. Los modelos de Wall Street que colapsaron en 2008 en parte asumieron independencia entre hipotecas de distintas regiones, pero el mercado inmobiliario de Florida y el de Nevada cayeron juntos.

### La falacia del jugador

Es creer que eventos independientes "se compensan". Si la ruleta salió negra 5 veces seguidas, ¿toca roja? **No.** La probabilidad sigue siendo 18/38. La ruleta no tiene memoria. El hecho de que hayan salido 5 negras seguidas no "aumenta" la probabilidad de roja.

> **Dato curioso:** un estudio famoso sobre la "mano caliente" en básquetbol encontró que los jugadores NO tienen más probabilidad de encestar después de haber encestado. La racha es una ilusión cognitiva: vemos patrones donde solo hay azar.

---

## Probabilidad condicional

La probabilidad de A **dado que** B ya ocurrió:

$$P(A|B) = \frac{P(A \text{ y } B)}{P(B)}$$

> **Ejemplo:** en una empresa, el 60 % son mujeres, el 25 % ocupa cargos gerenciales, y el 15 % son mujeres en cargos gerenciales. ¿Cuál es la probabilidad de que una persona elegida al azar esté en cargo gerencial **dado que** es mujer?
>
> P(gerencial | mujer) = P(gerencial Y mujer) / P(mujer) = 0,15 / 0,60 = **0,25**.
>
> El 25 % de las mujeres ocupa cargos gerenciales. Compará con P(gerencial) = 0,25 (global). En este ejemplo, ser mujer no cambia la probabilidad — hay independencia.

Otro ejemplo donde **sí** hay dependencia:

> De todos los clientes, el 8 % compró el producto A. Del grupo que recibió un email promocional (40 % de los clientes), el 15 % compró el producto A. P(compra | email) = P(compra Y email) / P(email) = (0,15 × 0,40) / 0,40 = **0,15**. Recibir el email aumentó la probabilidad de compra de 8 % a 15 %. El email y la compra **no** son independientes.

---

## Valor esperado

El valor esperado es el **promedio ponderado** de todos los resultados posibles, donde cada resultado se pondera por su probabilidad.

$$E[X] = \sum x_i \times P(x_i)$$

> **Ejemplo simple:** un juego cuesta $3 por jugar. Tirás un dado y ganás el número que sale en dólares. ¿Conviene jugar?
>
> E[ganancia] = (1 × 1/6) + (2 × 1/6) + ... + (6 × 1/6) = 21/6 = **$3,50**.
>
> El valor esperado ($3,50) es mayor que el costo ($3,00). A largo plazo, conviene jugar. Pero en una sola tirada podés perder: si sacás 2, perdiste $1. El valor esperado no predice un resultado individual; predice el promedio a largo plazo.

### Aplicación de negocio: ¿compro la garantía extendida?

Una impresora cuesta $99. La garantía extendida por 2 años cuesta $25. Si la probabilidad de que la impresora falle en esos 2 años es del 10 %:

- **Sin garantía:** costo esperado = 0,90 × $0 + 0,10 × $99 = **$9,90**.
- **Con garantía:** costo esperado = **$25** (seguro, pase lo que pase).

Comprar la garantía tiene un valor esperado peor ($25 > $9,90). **No te conviene** a menos que reemplazar la impresora sea una ruina económica para vos (y si una impresora de $99 te arruina, tenés problemas más grandes que la estadística).

> **Principio general:** asegurate contra pérdidas que no podés absorber (tu casa, tu salud). No asegures lo que podés reemplazar sin problema (la impresora, el electrodoméstico, la garantía extendida del celular). Las aseguradoras existen porque **en promedio** cobran más de lo que pagan — si no, no serían negocio.

---

## La ley de los grandes números

A medida que repetís un experimento muchas veces, **el promedio de los resultados se acerca al valor esperado**.

> La ruleta tiene valor esperado negativo para el jugador. Un jugador puede ganar en una noche, en diez noches, incluso en cien. Pero el casino opera miles de mesas, todas las noches del año. **El casino siempre gana a largo plazo.** No necesita tener suerte: tiene la ley de los grandes números de su lado.

### Aplicación a tests A/B

Si hacés un test A/B con 100 visitas, podés ver una diferencia enorme por puro azar. Con 10 000 visitas, el azar se promedia. Con 1 000 000, lo que ves es la señal real. La ley de los grandes números explica por qué los tests A/B necesitan un tamaño de muestra mínimo para ser confiables (Módulo 7).

---

## Árboles de decisión

Cuando una decisión involucra múltiples etapas con incertidumbre, un **árbol de decisión** organiza las probabilidades y los resultados esperados.

```
        ┌── Éxito (30%) ──── FDA aprueba (60%) ──── Sin competencia (90%) → +$25M
        │                                     └── Con competencia (10%) → +$0
        │                     └── FDA rechaza (40%) → +$0.25M
Invertir $1M ──┤
        └── Fracaso (70%) → Recupero parcial → +$0.25M
```

El valor esperado de esta inversión:
- Camino 1: 0,30 × 0,60 × 0,90 × $25M = $4,05M
- Camino 2: 0,30 × 0,60 × 0,10 × $0 = $0
- Camino 3: 0,30 × 0,40 × $0,25M = $0,03M
- Camino 4: 0,70 × $0,25M = $0,175M
- **Total: $4,255M**

Con una inversión de $1M, el valor esperado es $4,255M — parece buen negocio. Pero notá que el resultado **más probable** es perder $0,75M (camino 4, 70 % de probabilidad). El valor esperado es alto porque los escenarios optimistas, aunque improbables, pagan mucho.

---

## Conceptos clave de esta sección

| Concepto | Fórmula / Idea |
|---|---|
| Probabilidad | Número entre 0 y 1; frecuencia relativa a largo plazo |
| Eventos excluyentes | P(A o B) = P(A) + P(B) |
| Eventos independientes | P(A y B) = P(A) × P(B) |
| Probabilidad condicional | P(A\|B) = P(A y B) / P(B) |
| Valor esperado | Promedio ponderado de resultados posibles |
| Ley de grandes números | A más repeticiones, el promedio se acerca al valor esperado |
| Árbol de decisión | Multiplicar probabilidades a lo largo de cada rama |

---
⬅ [Anterior: 6.3 Distribuciones muestrales y teorema central del límite](03-distribuciones-muestrales-y-teorema-central-del-limite.md) &nbsp; | &nbsp; ▶ [Siguiente: 6.5 Distribución normal y otras distribuciones clave](05-distribucion-normal-y-otras-distribuciones-clave.md)


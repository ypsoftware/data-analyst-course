# 7.1: El marco de la prueba de hipótesis

Imaginate que trabajás en una empresa de comercio electrónico. El equipo de diseño te dice: *"cambiamos el color del botón de compra de azul a verde y las ventas subieron. ¡Funciona!"*. Vos, como analista, no podés simplemente creerles. Tenés que preguntar: ¿esa suba es real o es pura casualidad? ¿Cuántos datos tenemos? ¿Qué tan grande fue la diferencia?

Esa es exactamente la pregunta que responde una **prueba de hipótesis**. Es la herramienta formal que nos permite decidir si un efecto observado es genuino o si puede explicarse simplemente por el azar.

> ▶ [Siguiente: 7.2 Pruebas basadas en remuestreo](02-pruebas-basadas-en-remuestreo.md)

---

## Hipótesis nula (H₀) e hipótesis alternativa (H₁)

Toda prueba de hipótesis arranca con dos afirmaciones que compiten entre sí:

- **Hipótesis nula (H₀):** *"no hay nada que ver acá, todo es ruido"*. En inglés la llaman *"the hypothesis that chance is to blame"*. Es la explicación aburrida: el nuevo botón verde no cambió nada, la diferencia que viste es solo variación aleatoria.

- **Hipótesis alternativa (H₁):** *"acá hay algo real"*. Es lo que esperás demostrar: el botón verde sí genera más ventas que el azul. También la llaman **hipótesis del investigador**, porque es la que te interesa probar.

**Ejemplo concreto.** Volvamos al botón. Ponemos el botón azul frente a 1000 visitantes y 80 compran (tasa de conversión del 8%). Ponemos el botón verde frente a otros 1000 visitantes y 95 compran (9.5%). La diferencia es de 1.5 puntos porcentuales. ¿Es real o es azar?

- **H₀:** el botón verde **no** mejora la conversión. La diferencia observada (1.5 pp) es ruido.
- **H₁:** el botón verde **sí** mejora la conversión. La diferencia es real.

---

## El p-valor: la estrella (y la villana) de la prueba

El **p-valor** es la pregunta más malentendida de toda la estadística. Vamos a definirlo bien de una vez:

> **El p-valor es la probabilidad de obtener un resultado tan o más extremo que el observado, *asumiendo que la hipótesis nula es verdadera*.**

En nuestro ejemplo: ¿cuál es la probabilidad de ver una diferencia de 1.5 pp o mayor entre dos grupos de 1000 personas, si en realidad ambos botones son igual de efectivos?

Ese "si H₀ es verdadera" es la parte que todo el mundo olvida. El p-valor **no** te dice:
- ❌ La probabilidad de que H₀ sea verdadera.
- ❌ La probabilidad de que tu hipótesis alternativa sea correcta.
- ❌ Qué tan grande es el efecto.

Solo te dice: *"si no hubiera nada interesante acá, ¿qué tan raro sería ver lo que vi?"*.

**Interpretación intuitiva.** Si tirás una moneda 100 veces y sale cara 60 veces, el p-valor te dice qué tan probable es sacar 60 o más caras si la moneda fuera justa (H₀: la moneda es justa, P(cara)=0.5). Un p-valor bajísimo (digamos 0.001) te hace sospechar que la moneda está cargada. Un p-valor de 0.3 te dice: *"tranquilo, 60 caras en 100 tiradas es completamente normal con una moneda justa"*.

---

## Nivel de significancia (α): la línea roja

El **nivel de significancia α** (alfa) es el umbral que vos elegís **antes de hacer la prueba** para decidir si rechazás H₀. Es tu tolerancia al error.

- Si p-valor **< α**: rechazás H₀. El resultado es **estadísticamente significativo**. Decís: *"es demasiado raro para ser casualidad, me quedo con H₁"*.
- Si p-valor **≥ α**: **no rechazás** H₀. No tenés evidencia suficiente para declarar un efecto. Ojo: no "aceptás" H₀; simplemente no pudiste refutarla.

Los valores más comunes de α son **0.05** (5%) y **0.01** (1%). En negocios, el 0.05 es estándar. En medicina, donde equivocarse puede matar gente, se usa 0.01 o menos.

**¿Por qué 0.05?** Es una convención histórica que viene de Ronald Fisher en los años 1920. Dijo que una probabilidad de 1 en 20 de equivocarse "es convenientemente baja". No hay nada mágico en el 0.05. De hecho, en 2018 un grupo de 72 científicos propuso bajar el estándar a 0.005 para aumentar la rigurosidad.

**Ejemplo.** Volvemos al botón. Hacés la prueba y el p-valor es 0.03. Como 0.03 < 0.05, declarás: *"el botón verde es significativamente mejor que el azul al nivel del 5%"*. Si el p-valor fuera 0.12, dirías: *"no encontramos evidencia suficiente para afirmar que el botón verde sea distinto. Seguimos con el azul por ahora"*.

---

## Errores tipo I y tipo II: los dos cagadores

Ninguna decisión estadística es infalible. Hay dos formas de equivocarse:

| | H₀ es **verdadera** (no hay efecto) | H₀ es **falsa** (sí hay efecto) |
|---|---|---|
| **Rechazás H₀** (declarás un efecto) | **Error tipo I** ❌ (falso positivo) | ✅ Decisión correcta |
| **No rechazás H₀** (no declarás efecto) | ✅ Decisión correcta | **Error tipo II** ❌ (falso negativo) |

- **Error tipo I (falso positivo):** Gritás *"¡funciona!"* cuando en realidad no funciona. Es ver una cara en las nubes. Es declarar que el botón verde es mejor cuando en realidad es igual al azul. La probabilidad de cometer un error tipo I **es exactamente α**. Si α = 0.05, tenés un 5% de probabilidad de cantar victoria cuando no hay nada.

- **Error tipo II (falso negativo):** Decís *"no hay diferencia"* cuando sí la hay. Es no ver un elefante en la habitación. Es declarar que el botón verde no sirve cuando en realidad sí mejora las ventas. La probabilidad de cometerlo se llama **β** (beta).

**Analogía judicial.** Un juicio penal es una prueba de hipótesis:
- H₀: el acusado es inocente.
- H₁: el acusado es culpable.
- Error tipo I: condenar a un inocente.
- Error tipo II: absolver a un culpable.

El sistema judicial está diseñado para minimizar el error tipo I ("es mejor que escapen diez culpables a que sufra un inocente"). En cambio, en un test de diagnóstico médico de una enfermedad grave, preferís minimizar el error tipo II (no dejar pasar un caso positivo).

---

## Potencia estadística: ¿sos lo suficientemente fuerte para ver la verdad?

La **potencia** de una prueba es la probabilidad de detectar un efecto cuando realmente existe. Es el complemento de β:

> **Potencia = 1 − β = P(rechazar H₀ | H₀ es falsa)**

Una prueba con alta potencia rara vez deja pasar un efecto real. Una prueba con baja potencia es como buscar un bote en el océano con binoculares de juguete.

**¿De qué depende la potencia?**

1. **Tamaño del efecto:** diferencias grandes son fáciles de detectar. Si el botón verde duplica la conversión (de 8% a 16%), lo vas a ver con pocos datos. Si la mejora es de 8% a 8.3%, vas a necesitar muchísimos más.

2. **Tamaño de la muestra:** más datos = más potencia. Con 10 visitantes no podés detectar casi nada. Con 100,000, detectás hasta diferencias ínfimas.

3. **Nivel de significancia (α):** si sos más permisivo (α = 0.10 en vez de 0.05), aumentás la potencia, pero también aumentás el riesgo de falsos positivos. Es un trade-off.

4. **Variabilidad de los datos:** si tus datos son muy ruidosos (mucha varianza), es más difícil separar la señal del ruido.

**Regla práctica.** Antes de lanzar un experimento, calculá qué tamaño de muestra necesitás para tener al menos un 80% de potencia. Si no llegás a ese número, tu experimento probablemente no va a detectar nada aunque el efecto exista — y vas a perder tiempo y plata.

**Ejemplo concreto con Python.** Supongamos que queremos detectar una mejora de 2 puntos porcentuales en una tasa de conversión base del 10%, con α = 0.05 y potencia = 0.80:

```python
from statsmodels.stats.power import zt_ind_solve_power

# Para detectar una mejora de 10% a 12% con 80% de potencia
effect_size = 0.02  # diferencia absoluta en proporción
# Necesitamos ~3,500 observaciones por grupo
```

En la [sección 6.6](../modulo-06-muestreo-distribuciones-probabilidad/06-intervalos-de-confianza-y-bootstrap.md) vimos intervalos de confianza. Hay una conexión directa: si el intervalo de confianza del 95% para la diferencia entre grupos **no incluye el cero**, entonces el p-valor será < 0.05. Son dos caras de la misma moneda.

---

## Resumen visual: el flujo de una prueba de hipótesis

```mermaid
flowchart TD
    H["1. Plantear hipótesis<br/>H₀: no hay diferencia<br/>H₁: sí hay diferencia"] --> A["2. Elegir nivel de significancia<br/>α = 0.05"]
    A --> D["3. Recolectar datos<br/>y calcular estadístico de prueba"]
    D --> PV["4. Calcular p-valor<br/>P(datos o más extremos | H₀)"]
    PV --> DEC{"5. ¿p < α?"}
    DEC -->|"✅ Sí"| RECH["Rechazar H₀<br/>el efecto es<br/>estadísticamente significativo"]
    DEC -->|"❌ No"| NO["No rechazar H₀<br/>no hay evidencia suficiente<br/>para afirmar un efecto"]
    RECH --> ACCION["6. Interpretar en contexto<br/>traducir a decisión de negocio"]
    NO --> ACCION
```

El paso 6 es clave y muchos lo olvidan. Volviendo al botón verde: si el p-valor es 0.001 pero la mejora es de 0.01 puntos porcentuales (una venta extra cada 10,000 visitantes), ¿vale la pena el cambio? **Significancia estadística ≠ importancia práctica.**

---

## Preguntas frecuentes que todo analista debería saber responder

**"El p-valor es 0.07, ¿puedo decir que hay una tendencia?"**

No. O cruzaste la línea o no la cruzaste. Decir "tendencia hacia la significancia" o "marginalmente significativo" es hacer trampa. Si querías ser más permisivo, debiste elegir α = 0.10 desde el principio. Cambiar las reglas a mitad del partido se llama **p-hacking** y es una de las peores prácticas en análisis de datos.

**"¿Qué pasa si mi p-valor es 0.049 y α es 0.05?"**

Técnicamente es significativo. Pero es una diferencia tan frágil que una sola observación adicional podría voltear el resultado. Un buen analista reporta el p-valor exacto (0.049) y deja que el lector juzgue, en vez de declarar triunfalmente "significativo" y nada más.

**"¿Qué hago si el p-valor es 0.000?"**

Primero, no existe p = 0 exacto. Los paquetes estadísticos redondean y muestran 0.000 cuando es muy chico. Reportalo como p < 0.001. Segundo, un p-valor extremadamente bajo en muestras enormes puede estar detectando un efecto insignificante en la práctica. Mirá siempre el tamaño del efecto.

---

En la próxima sección, vamos a ver **cómo calcular p-valores sin depender de fórmulas matemáticas complicadas**, usando una técnica poderosa y sorprendentemente simple: las pruebas basadas en remuestreo.

---
▶ [Siguiente: 7.2 Pruebas basadas en remuestreo](02-pruebas-basadas-en-remuestreo.md)


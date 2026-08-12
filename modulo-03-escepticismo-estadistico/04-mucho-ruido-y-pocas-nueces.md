# 3.4: Mucho ruido y pocas nueces

No toda diferencia entre dos números es una diferencia real. A veces es simplemente ruido: la variación natural que ocurre en cualquier medición. Esta sección te enseña a distinguir cuándo una diferencia es lo suficientemente grande como para tomarla en serio... y cuándo es espuma estadística.

> ⬅ [Anterior: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.5 El gráfico engañoso](05-el-grafico-enganoso.md)

---

## El puntaje de Martín y Lucía

Dos empleados, Martín y Lucía, hicieron una evaluación de desempeño de la consultora "Nexo RH". Martín sacó 82 puntos. Lucía sacó 85 puntos.

Tu conclusión inmediata: Lucía es mejor empleada. Está por encima del promedio (80). Martín está apenas arriba. Pobre Martín.

Esa conclusión es **estadísticamente insostenible**. Veamos por qué.

---

## El error estándar: toda medición tiene incertidumbre

Una evaluación de desempeño no mide la capacidad laboral como una balanza mide el peso. El puntaje es una **muestra**: se estima a partir de un conjunto limitado de preguntas, en un día particular, con un estado de ánimo particular. Como cualquier estimación basada en muestreo, tiene un margen de error.

Para esta evaluación, el **error probable** es de aproximadamente **4 puntos**. Esto significa:

- El puntaje de Martín debe expresarse como **82 ± 4**
- El puntaje de Lucía debe expresarse como **85 ± 4**

Hay un 50 % de probabilidad de que el puntaje real de Martín esté entre 78 y 86. Hay un 50 % de probabilidad de que el puntaje real de Lucía esté entre 81 y 89.

**Traducción:** hay una probabilidad nada despreciable de que el puntaje real de Martín sea mayor que el de Lucía. Los números 82 y 85 son estimaciones puntuales; la realidad es una nube de probabilidad alrededor de esos puntos. Y esas nubes se solapan ampliamente.

> **Moraleja:** cuando dos números están separados por menos que su margen de error, la diferencia no es estadísticamente significativa. Podría ser real... o podría ser ruido.

---

## Cómo el azar fabrica "descubrimientos"

Volvamos a la pasta dental que reduce caries un 31 %. El mecanismo es claro y devastador:

1. Agarrás un grupo chico de personas (12, 20, 50).
2. Medís algo que fluctúa naturalmente (caries, peso, productividad).
3. Por pura casualidad, algunos grupos van a mostrar mejoras y otros no.
4. Publicás los grupos que mejoraron. Enterrás los que no.

Esto no es fraude en el sentido legal. No estás falseando datos. Simplemente estás dejando que el azar haga el trabajo sucio y seleccionando los resultados que te convienen. Con un grupo lo suficientemente chico, **el azar siempre te va a dar un resultado "espectacular" en algún momento.** Solo tenés que seguir probando.

---

## La prueba de la moneda

Un experimento que podés hacer ahora mismo. Tirá una moneda 10 veces. ¿Cuántas caras?

En mis 10 tiradas salieron 8 caras. ¿Prueba eso que la moneda tiene un 80 % de probabilidad de salir cara? Claro que no. Pero por "estadística de pasta dental", sí.

**Con 10 tiradas, estos resultados son perfectamente normales:**

| Resultado | Probabilidad aproximada |
|---|---|
| 5 caras, 5 cecas | ~25 % |
| 6-4 en cualquier dirección | ~40 % |
| 7-3 en cualquier dirección | ~24 % |
| 8-2 en cualquier dirección | ~9 % |
| 9-1 o 10-0 | ~2 % |

Es decir: en 1 de cada 10 experimentos de 10 tiradas, vas a obtener 8 caras o más **por puro azar**. Si hicieras el experimento con 10 marcas de pasta dental, una de ellas va a "demostrar" una mejora espectacular sin hacer absolutamente nada.

Con 1000 tiradas, en cambio, es casi imposible alejarse mucho del 50 %. La **ley de los grandes números** estabiliza los resultados cuando la muestra es grande.

---

## ¿Cuántos casos son suficientes?

No hay una respuesta única. Depende de:

- **La variabilidad del fenómeno:** si medís algo muy estable (altura de adultos), con pocos casos alcanza. Si medís algo muy variable (ingresos, ventas diarias), necesitás muchos más.
- **El tamaño del efecto que buscás:** si esperás una diferencia enorme (la droga cura al 90 %, el placebo al 10 %), una muestra chica puede alcanzar. Si la diferencia esperada es sutil (51 % vs 49 %), necesitás muestras enormes.
- **La rareza del evento:** si medís algo que ocurre poco (fiebre hemorrágica, fraudes, defectos graves), necesitás una muestra gigante para capturar suficientes casos.

> **Regla práctica para datos de negocio:** si estás comparando dos grupos (test A/B, antes/después) y la diferencia es menor al 5-10 %, necesitás cientos o miles de observaciones para estar razonablemente seguro de que no es ruido.

> **Ejemplo concreto:** "TiendaClick", un e-commerce, prueba un botón de "comprar" anaranjado contra uno gris. Con 35 visitantes por variante, el botón anaranjado convierte al 14.3 % (5 de 35) y el gris al 5.7 % (2 de 35). "¡El anaranjado convierte 150 % más!" Pero con esos tamaños, la diferencia entre 5 conversiones y 2 conversiones es exactamente el tipo de bamboleo que produce el azar — es la misma lógica que las 8 caras en 10 tiradas de moneda. Si corrés el mismo test con 3500 visitantes por variante y las tasas se mantienen en 14.3 % vs. 5.7 %, ahí sí hay evidencia sólida: con esa cantidad de datos, una diferencia de casi 9 puntos porcentuales es muy improbable por casualidad. La regla no es "cuantos más datos mejor" en abstracto — es que **el mismo porcentaje de diferencia significa cosas completamente distintas según el tamaño de la muestra que lo sostiene.**

---

## La precisión que engaña

Hay una distinción clave: **precisión ≠ exactitud.**

- **Precisión:** qué tan fina es la medición (muchos decimales, márgenes chicos, repetibilidad).
- **Exactitud:** qué tan cerca está del valor verdadero.

Podés ser extremadamente preciso y completamente inexacto. Un ingeniero de la constructora "Edificar SA" usó un medidor láser de distancias durante semanas... configurado en **pies** en vez de **metros**. Cada medición era precisísima — "143.7" — y completamente equivocada. La medición era precisa. La conclusión (los metros de material a comprar) era inexacta. El resultado: sobrantes de material por millones.

En los negocios pasa lo mismo. Un dashboard que muestra ingresos con 6 decimales, actualizados en tiempo real, con gráficos hermosos... no sirve de nada si los datos vienen de un sistema donde los vendedores cargan cualquier cosa.

> **Durante una crisis financiera regional,** los modelos de riesgo de "Banco del Horizonte" eran de una precisión matemática impresionante. Calculaban la "exposición máxima probable" con fórmulas complejísimas. El problema: las fórmulas asumían que los mercados se comportan de cierta manera. Cuando la realidad no coincidió con los supuestos, la precisión matemática no salvó a nadie. La exactitud de los modelos era nula.

---

## La prueba de realidad: ¿tiene sentido?

Una regla simple pero poderosa: si un número te parece demasiado bueno (o malo) para ser verdad, probablemente no lo sea. Confrontalo con lo que sabés del mundo.

- Si una pasta dental "reduce caries un 31 %" y todas las demás no muestran diferencias entre sí, algo raro pasa.
- Si el "graduado promedio de la Universidad del Valle gana ₲ 15,000,000" y conocés a varios que ganan mucho menos, tu intuición tiene razón.
- Si un político dice que "el 72 % apoya X" pero jamás conociste a nadie que apoye X, preguntate quiénes fueron los encuestados.

Un senador, en plena campaña anticorrupción, agitó una carpeta en el aire y declaró: "Tengo aquí una lista de 340 nombres de funcionarios implicados en actos de corrupción en la Secretaría de Obras Públicas." La especificidad del número (340, no "más de 300" ni "cientos") le dio credibilidad. La carpeta estaba llena de hojas en blanco.

> **En criollo:** la precisión falsa es un disfraz. Un número con decimales no es más cierto que uno redondo. Desconfiá cuando veas precisión excesiva sin evidencia de que los datos de entrada la justifiquen.

---

## "Normal" no es lo mismo que "deseable"

Una confusión que causa daño real. Cuando un investigador dice que algo es "normal", está diciendo que es **frecuente, habitual, común**. No está diciendo que sea bueno, recomendable o moralmente correcto.

Una encuesta de "Consultora Nexo" sobre hábitos de consumo usó "normal" en el sentido estadístico: "el 42 % de los consumidores compra productos por impulso al menos una vez por semana". Los críticos atacaron el informe por "normalizar el consumismo". La consultora nunca dijo que fuera deseable. Dijo que era **usual**. Son dos cosas distintas.

En el día a día del analista: "la tasa de rotación normal en esta industria es del 18 %". Eso no significa que sea deseable. Significa que es lo que ocurre típicamente. Si tu empresa quiere ser excepcional, ese 18 % es el piso, no el techo.

---

## Tabla: cuándo una diferencia importa

| Pregunta | La diferencia probablemente importa si... | Probablemente es ruido si... |
|---|---|---|
| ¿Supera el margen de error? | Es mayor que el error estándar × 2 | Es menor que el error estándar |
| ¿Es clínicamente / prácticamente relevante? | Cambia una decisión | Es estadísticamente significativa pero muy chica para importar |
| ¿Se repite? | Ocurre consistentemente en múltiples mediciones | Apareció una vez y después desapareció |
| ¿Tiene sentido? | Es plausible según lo que sabemos del fenómeno | Contradice todo lo que sabemos sin una explicación razonable |

---

> **Moraleja final:** en un mundo ruidoso, el arte del analista no es encontrar diferencias — es encontrar diferencias que **no se deben al ruido**. La estadística inferencial (que verás en el Módulo 7) formaliza esto con pruebas de hipótesis, pero el escepticismo es la versión portable que llevás siempre encima: ante cualquier diferencia, preguntate si podría ser simplemente azar.

---
⬅ [Anterior: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.5 El gráfico engañoso](05-el-grafico-enganoso.md)

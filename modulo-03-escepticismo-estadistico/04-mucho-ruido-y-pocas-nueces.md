# 3.4: Mucho ruido y pocas nueces

No toda diferencia entre dos números es una diferencia real. A veces es simplemente ruido: la variación natural que ocurre en cualquier medición. Esta sección te enseña a distinguir cuándo una diferencia es lo suficientemente grande como para tomarla en serio... y cuándo es espuma estadística.

> ⬅ [Anterior: 3.3 Las cifras que faltan](03-las-cifras-que-faltan.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.5 El gráfico engañoso](05-el-grafico-enganoso.md)

---

## El CI de Peter y Linda

Huff te invita a un experimento mental. Tenés dos hijos: Peter y Linda. Les hicieron un test de inteligencia. Peter sacó CI = 98. Linda sacó CI = 101.

Tu conclusión inmediata: Linda es más inteligente. Está por encima del promedio (100). Peter está por debajo. Pobre Peter.

Esa conclusión es **estadísticamente insostenible**. Veamos por qué.

---

## El error estándar: toda medición tiene incertidumbre

Un test de CI no mide la inteligencia como una regla mide una mesa. El CI es una **muestra del intelecto**: se estima a partir de un conjunto limitado de preguntas, en un día particular, con un estado de ánimo particular. Como cualquier estimación basada en muestreo, tiene un margen de error.

Para el test Stanford-Binet (el más respetado), el **error probable** es de aproximadamente **3 puntos**. Esto significa:

- El CI de Peter debe expresarse como **98 ± 3**
- El CI de Linda debe expresarse como **101 ± 3**

Hay un 50 % de probabilidad de que el CI real de Peter esté entre 95 y 101. Hay un 50 % de probabilidad de que el CI real de Linda esté entre 98 y 104.

**Traducción:** hay una probabilidad nada despreciable de que el CI real de Peter sea mayor que el de Linda. Los números 98 y 101 son estimaciones puntuales; la realidad es una nube de probabilidad alrededor de esos puntos. Y esas nubes se solapan ampliamente.

> **Moraleja:** cuando dos números están separados por menos que su margen de error, la diferencia no es estadísticamente significativa. Podría ser real... o podría ser ruido.

---

## Cómo el azar fabrica "descubrimientos"

Volvamos a la pasta dental que reduce caries un 23 %. Huff explica el mecanismo con claridad devastadora:

1. Agarrás un grupo chico de personas (12, 20, 50).
2. Medís algo que fluctúa naturalmente (caries, peso, productividad).
3. Por pura casualidad, algunos grupos van a mostrar mejoras y otros no.
4. Publicás los grupos que mejoraron. Enterrás los que no.

Esto no es fraude en el sentido legal. No estás falseando datos. Simplemente estás dejando que el azar haga el trabajo sucio y seleccionando los resultados que te convienen. Con un grupo lo suficientemente chico, **el azar siempre te va a dar un resultado "espectacular" en algún momento.** Solo tenés que seguir probando.

---

## La prueba de la moneda

Huff sugiere un experimento que podés hacer ahora mismo. Tirá una moneda 10 veces. ¿Cuántas caras?

En mis 10 tiradas (dice Huff) salieron 8 caras. ¿Prueba eso que la moneda tiene un 80 % de probabilidad de salir cara? Claro que no. Pero por "estadística de pasta dental", sí.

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
- **La rareza del evento:** si medís algo que ocurre poco (polio paralítica, fraudes, defectos graves), necesitás una muestra gigante para capturar suficientes casos.

> **Regla práctica para datos de negocio:** si estás comparando dos grupos (test A/B, antes/después) y la diferencia es menor al 5-10 %, necesitás cientos o miles de observaciones para estar razonablemente seguro de que no es ruido.

> **Ejemplo concreto:** un e-commerce prueba un botón de "comprar" rojo contra uno verde. Con 40 visitantes por variante, el botón rojo convierte al 12,5 % (5 de 40) y el verde al 7,5 % (3 de 40). "¡El rojo convierte 66 % más!" Pero con esos tamaños, la diferencia entre 5 conversiones y 3 conversiones es exactamente el tipo de bamboleo que produce el azar — es la misma lógica que las 8 caras en 10 tiradas de moneda. Si corrés el mismo test con 4000 visitantes por variante y la tasa se mantiene en 12,5 % vs. 7,5 %, ahí sí hay evidencia sólida: con esa cantidad de datos, una diferencia de 5 puntos porcentuales prácticamente no ocurre por casualidad. La regla no es "cuantos más datos mejor" en abstracto — es que **el mismo porcentaje de diferencia significa cosas completamente distintas según el tamaño de la muestra que lo sostiene.**

---

## La precisión que engaña

Wheelan introduce una distinción clave: **precisión ≠ exactitud.**

- **Precisión:** qué tan fina es la medición (muchos decimales, márgenes chicos, repetibilidad).
- **Exactitud:** qué tan cerca está del valor verdadero.

Podés ser extremadamente preciso y completamente inexacto. Wheelan cuenta que usó un telémetro láser para golf durante tres meses... configurado en **metros** en vez de **yardas**. Cada medición era precisísima — "147.2" — y completamente equivocada. La medición era precisa. La conclusión (el palo a usar) era inexacta. El resultado: pelotas al bosque.

En los negocios pasa lo mismo. Un dashboard que muestra ingresos con 6 decimales, actualizados en tiempo real, con gráficos hermosos... no sirve de nada si los datos vienen de un CRM donde los vendedores cargan cualquier cosa.

> **Antes de la crisis de 2008,** los modelos de riesgo de Wall Street eran de una precisión matemática impresionante. Calculaban el "valor en riesgo" (VaR) con fórmulas complejísimas. El problema: las fórmulas asumían que los mercados se comportan de cierta manera. Cuando la realidad no coincidió con los supuestos, la precisión matemática no salvó a nadie. La exactitud de los modelos era nula.

---

## La prueba de realidad: ¿tiene sentido?

Huff y Wheelan coinciden en una regla simple pero poderosa: si un número te parece demasiado bueno (o malo) para ser verdad, probablemente no lo sea. Confrontalo con lo que sabés del mundo.

- Si una pasta dental "reduce caries un 23 %" y todas las demás no muestran diferencias entre sí, algo raro pasa.
- Si el "graduado promedio de Yale gana $25,111" y conocés a varios que ganan mucho menos, tu intuición tiene razón.
- Si un político dice que "el 67 % apoya X" pero jamás conociste a nadie que apoye X, preguntate quiénes fueron los encuestados.

Joseph McCarthy, el senador anticomunista de los años 50, agitó un papel en el aire y declaró: "Tengo aquí una lista de 205 nombres de miembros del Partido Comunista que trabajan en el Departamento de Estado." La especificidad del número (205, no "más de 200" ni "cientos") le dio credibilidad. El papel estaba en blanco.

> **En criollo:** la precisión falsa es un disfraz. Un número con decimales no es más cierto que uno redondo. Desconfiá cuando veas precisión excesiva sin evidencia de que los datos de entrada la justifiquen.

---

## "Normal" no es lo mismo que "deseable"

Una confusión que causa daño real. Cuando un investigador dice que algo es "normal", está diciendo que es **frecuente, habitual, común**. No está diciendo que sea bueno, recomendable o moralmente correcto.

El informe Kinsey sobre sexualidad humana usó "normal" en el sentido estadístico: "X % de las personas hace tal cosa". Los críticos lo atacaron por "llamar normal a conductas inmorales". Kinsey nunca dijo que fueran morales. Dijo que eran **usuales**. Son dos cosas distintas.

En el día a día del analista: "la tasa de rotación normal en esta industria es del 15 %". Eso no significa que sea deseable. Significa que es lo que ocurre típicamente. Si tu empresa quiere ser excepcional, ese 15 % es el piso, no el techo.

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

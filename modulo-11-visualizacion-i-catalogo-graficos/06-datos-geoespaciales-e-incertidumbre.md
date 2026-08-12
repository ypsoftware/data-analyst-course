# 11.6: Datos geoespaciales e incertidumbre

Esta sección cubre dos temas que comparten un desafío común: cómo representar información adicional (ubicación, confianza) sobre los datos sin oscurecer el mensaje principal.

> ⬅ [Anterior: 11.5 Series temporales](05-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.7 Práctica — gráficos en Python](07-practica-graficos-python.md)

---

## Datos geoespaciales

Muchos datasets tienen una dimensión geográfica: dónde viven las personas, dónde se encuentran las especies, dónde están instalados los aerogeneradores. Poner esos datos en un mapa puede revelar patrones que una tabla jamás mostraría. Pero hacer buenos mapas tiene sus complejidades.

### Proyecciones: el problema de aplanar la esfera

La Tierra es (aproximadamente) una esfera. Para mostrarla en un papel o pantalla plana, necesitamos **proyectarla**. Y toda proyección distorsiona algo: o las áreas, o los ángulos, o las distancias. No hay proyección perfecta.

**Proyección de Mercator.** Desarrollada en el siglo XVI para navegación náutica. Conserva los ángulos (una línea recta en el mapa es un rumbo constante), pero distorsiona groseramente las áreas cerca de los polos. Groenlandia se ve más grande que África; en realidad, África es 14 veces más grande. Para mapas del mundo entero, Mercator está en desuso.

**Proyecciones de compromiso** (Robinson, Winkel Tripel). Aceptan un poco de distorsión angular y un poco de distorsión de área para lograr un mapa estéticamente agradable del mundo entero. Son las que ves en atlas y textbooks.

**Proyecciones de área equivalente** (Goode Homolosine, Albers). Conservan las áreas exactamente, al costo de distorsionar ángulos o "cortar" los océanos. La proyección de Goode tiene cortes en los océanos para no interrumpir las masas continentales.

**¿Qué proyección usar?** Depende de la escala y el propósito:
- **Mapa mundial:** Robinson o Winkel Tripel (compromiso) o Goode (si las áreas son críticas).
- **Un país o continente:** Albers de área equivalente o proyección cónica.
- **Una ciudad o región chica:** la proyección importa poco; cualquier proyección razonable funciona.

```mermaid
flowchart TD
    PREG["🗺️ ¿Escala del mapa?"] --> MUND{"¿Mapa mundial?"}
    MUND -->|"importan las áreas"| GOODE["Goode Homolosine<br/>área equivalente<br/>corta océanos"]
    MUND -->|"compromiso visual"| ROBIN["Robinson / Winkel Tripel<br/>balance área-ángulo<br/>atlas y textbooks"]
    PREG --> PAIS{"¿País o continente?"}
    PAIS -->|"Sí"| ALBERS["Albers / cónica<br/>área equivalente<br/>para latitudes medias"]
    PREG --> CIUDAD{"¿Ciudad o región chica?"}
    CIUDAD -->|"Sí"| CUALQ["Cualquier proyección<br/>razonable funciona<br/>la distorsión es mínima"]
```

Para mapas de EE.UU., es práctica común mover Alaska y Hawái debajo de los 48 estados contiguos. Pero **nunca cambies la escala**: si movés Alaska y además la encogés (como hacen muchos mapas), estás mintiendo. Alaska es el doble de grande que Texas, y tu mapa debería mostrarlo.

### Capas: el mapa como un sándwich

Un buen mapa se construye en **capas**:

1. **Capa base:** relieve, terreno, agua.
2. **Capa de referencia:** calles, rutas, fronteras.
3. **Capa de datos:** tus puntos de interés (aerogeneradores, tiendas, casos de una enfermedad).
4. **Capa de etiquetas:** nombres de ciudades, escala, flecha de norte.

Cada capa aporta contexto. Pero no todas son necesarias siempre: para un mapa de distritos electorales, el relieve probablemente sobre. Para un mapa de tejados solares, la imagen satelital es indispensable. Elegí las capas según lo que tu audiencia necesita saber.

**Siempre incluí una barra de escala y una flecha de norte.** Son las dos referencias que le permiten al lector orientarse.

### Mapas de coropletas

Un **mapa de coropletas** (*choropleth map*) colorea regiones geográficas según el valor de una variable. Es la técnica más común para mostrar datos agregados geográficamente.

**Ejemplo.** Densidad poblacional por condado en EE.UU. Colores oscuros = alta densidad. Las costas este y oeste brillan; el centro del país es un mar claro.

**Reglas para coropletas:**
1. **Colorear densidades, no totales.** La densidad (personas por km²) corrige por el tamaño de la región. Si coloreás población total, los condados grandes dominan el mapa visualmente aunque estén vacíos. Si todas las regiones tienen tamaño similar, podés colorear totales.
2. **Escala de color secuencial** (claro a oscuro) para variables que van de menos a más. **Escala divergente** (dos colores unidos por un color claro central) cuando hay un punto medio con significado (cero, 50%, la media).
3. **Considerá agrupar los valores en bins discretos** (4-6 grupos) con colores distintos. Las escalas continuas son lindas pero difíciles de leer: el ojo no puede mapear un tono exacto a un valor exacto en una escala continua.

**Ejemplo de mal coropleta.** Ingreso mediano por **estado** (no por condado) en EE.UU. Alaska, gigante y casi vacía, domina el mapa visualmente. Sugiere que los ingresos altos ($70K+) son comunes, pero aplican a poquísima gente. Los estados densamente poblados de la costa este, con ingresos altos, son manchitas insignificantes. El mensaje visual contradice la realidad demográfica.

> **Caso real.** Durante los primeros meses de la pandemia de COVID-19, en abril de 2020, el Departamento de Salud Pública de Georgia (EE.UU.) publicó en su tablero oficial un mapa de coropletas que coloreaba los condados según el **número total de casos**, no según la tasa de casos por habitante. El resultado escondía la gravedad real en condados rurales muy afectados: el condado de Dougherty, que por entonces tenía una de las tasas de casos per cápita más altas del país, ni siquiera aparecía en el "top 5" de condados del tablero, porque su población total era chica en comparación con las grandes áreas metropolitanas. Recién ese mismo mes, tras las críticas de epidemiólogos y periodistas, el Departamento agregó un mapa alternativo por tasa per cápita, pero lo dejó como opción secundaria en vez de reemplazar el mapa principal.
> *Fuente: Atlanta Magazine, "Behind Georgia's Covid-19 dashboard disaster"; Georgia Public Broadcasting (mayo de 2020), "COVID-19 Data From Georgia's Health Department Could Be 'Misleading,' Experts Say".*

### Cartogramas

Cuando las regiones tienen tamaños muy distintos y querés que la importancia visual refleje otra variable (como población), usá un **cartograma**: deformás las regiones para que su **área sea proporcional a la variable de interés** (población, PBI, etc.), no a su área geográfica real.

**Ejemplo.** Ingreso mediano por estado con áreas proporcionales a la población. California, Texas, Florida y el corredor noreste se agrandan. Alaska y los estados montañosos se encogen. El mapa ahora representa fielmente dónde vive la gente... y por lo tanto, a cuántas personas aplica cada color.

**Alternativa más simple: el cartograma de cuadrícula.** Cada región es un cuadrado del mismo tamaño, organizado aproximadamente según su posición geográfica. Trata a todas las regiones por igual, sin privilegiar a las grandes.

---

## Incertidumbre

Casi todo dataset tiene incertidumbre. La muestra no es la población. La medición tiene error. El pronóstico es probabilístico. Pero **visualizar incertidumbre es difícil**: tendemos a interpretar un punto dibujado como un valor exacto, no como una estimación con un rango de plausibilidad.

### Enmarcar probabilidades como frecuencias

La mayoría de las personas no tiene una intuición natural para probabilidades abstractas ("hay un 12.9% de probabilidad de que gane el partido amarillo"). Pero sí entienden frecuencias: "en 10 de 100 escenarios posibles, gana el amarillo".

**Visualización de resultados discretos.** Dibujá una cuadrícula de 100 cuadrados, con cuadrados oscuros (éxito) y claros (fracaso) en proporción a la probabilidad, distribuidos al azar. Para una probabilidad del 1%, hay 1 cuadrado oscuro entre 99 claros. Es inmediato: es muy improbable elegir el oscuro al azar. Para 40%, hay 40 oscuros: ya no parece tan difícil.

**Quantile dot plots.** Para distribuciones continuas (como el margen de victoria en una elección), podemos convertir la curva de densidad en puntos apilados, donde cada punto representa una probabilidad fija (por ejemplo, 2%). Si la probabilidad de que gane el partido azul es 87%, dibujamos 44 puntos azules y 6 puntos amarillos (escala 50 puntos = 100%). La percepción es inmediata y no requiere entender curvas de densidad.

> **Principio:** para audiencias no técnicas, sacrificá un poco de precisión matemática a cambio de una percepción humana más acertada. Un gráfico matemáticamente perfecto que el lector interpreta mal es un fracaso.

### Barras de error

La herramienta más común —y más malinterpretada— para visualizar incertidumbre es la **barra de error** (*error bar*). Una línea vertical (u horizontal) que se extiende desde una estimación puntual.

**El problema:** la misma barra de error puede significar cosas completamente distintas:
- ±1 desviación estándar de la muestra (dispersión de los datos).
- ±1 error estándar de la media (precisión de la estimación).
- Intervalo de confianza del 80%, 95% o 99%.
- Rango intercuartílico.
- Mínimo y máximo.

Todas son métricas distintas, con interpretaciones distintas, y **visualmente son idénticas** (solo cambia la longitud). Si no especificás qué representan tus barras de error, estás confundiendo a tu audiencia. **Siempre aclará en la leyenda o el texto qué significan.**

### Barras de error graduadas

Para transmitir la idea de que hay **grados** de incertidumbre (no es "el valor está dentro o fuera"), usá **barras de error graduadas**: varias líneas concéntricas de distinto grosor y color, donde cada una representa un nivel de confianza (80%, 95%, 99%). El degradado sugiere que hay un rango de valores plausibles, no un "adentro/afuera" binario.

**Ejemplo.** Ratings de barras de chocolate de distintos países. La barra de error graduada muestra que la diferencia entre Canadá y EE.UU. es claramente significativa (incluso el intervalo del 99% no toca el cero para la diferencia), mientras que Suiza vs. EE.UU. está en el borde (el intervalo del 80% excluye el cero, pero el del 95% lo incluye apenas).

![Barras de error simples vs. graduadas — la incertidumbre es un espectro, no un sí/no binario](files/11-06-error-simple-vs-graduado.png)

### Bandas de confianza para curvas

Cuando mostrás una tendencia (recta de regresión, curva ajustada), la incertidumbre se visualiza con una **banda de confianza**: una franja coloreada alrededor de la curva que indica el rango de curvas compatibles con los datos.

**Dato curioso:** incluso para una recta perfecta, la banda de confianza es **curva** (más angosta en el centro, más ancha en los extremos). Esto pasa porque la recta puede rotar (cambiar de pendiente) y trasladarse (cambiar de altura). La combinación de incertidumbre en pendiente e intercepto produce esa forma de reloj de arena.

**Bandas de confianza graduadas:** al igual que con las barras de error, usar múltiples tonos para distintos niveles de confianza (50%, 80%, 95%) ayuda a transmitir que la incertidumbre es un espectro.

![Banda de confianza simple (CI 95%) vs. bandas graduadas (50%, 68%, 95%)](files/11-06-banda-simple-vs-graduada.png)

---

## Puntos clave de esta sección

- **Proyecciones:** toda proyección de mapa distorsiona algo. Elegí según tu escala y lo que querés preservar (áreas, ángulos, compromiso).
- **Coropletas:** coloreá densidades (no totales) a menos que las regiones sean de tamaño similar. Preferí bins discretos (4-6) sobre escalas continuas.
- **Cartogramas:** deformá el mapa para que el área visual represente lo que importa (población, PBI), no los kilómetros cuadrados.
- **Frecuencias sobre probabilidades:** para audiencias generales, mostrá frecuencias (cuadraditos, dot plots) en vez de curvas de densidad.
- **Barras de error:** siempre especificá qué representan. Usá barras graduadas para transmitir grados de incertidumbre.
- **Bandas de confianza:** mostrá la incertidumbre de curvas ajustadas con bandas coloreadas. Las bandas graduadas son más informativas que una sola banda.

---

⬅ [Anterior: 11.5 Series temporales](05-series-temporales.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.7 Práctica — gráficos en Python](07-practica-graficos-python.md)

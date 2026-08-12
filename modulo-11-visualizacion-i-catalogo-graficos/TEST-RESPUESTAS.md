# RESPUESTAS — Módulo 11: Visualización I — Catálogo de gráficos

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-del-dato-a-la-estetica-visual.md)

## Clave de respuestas

| # | Respuesta | Sección de referencia |
|---|---|---|
| 1 | **C** — La forma (círculo, cuadrado, triángulo) solo puede representar datos discretos. No existe "un círculo y medio". Posición, tamaño y color sí admiten valores continuos. | 11.1 |
| 2 | **B** — Tres escalas: una para el eje x (día del año), una para el eje y (temperatura) y una para el color (ciudad). | 11.1 |
| 3 | **B** — La escala logarítmica es ideal para ratios y datos que abarcan varios órdenes de magnitud (ej. poblaciones de 82 a 4 millones). No funciona con valores negativos ni con cero. | 11.1 |
| 4 | **A** — Para distinguir categorías sin orden intrínseco (partidos políticos), usamos una escala cualitativa: colores distintos pero equivalentes, donde ninguno "pesa" más que otro visualmente. | 11.1 |
| 5 | **B** — La longitud visual de la barra codifica el valor del dato. Si la barra no empieza en cero, una diferencia de 35 a 39.6 se ve como un aumento del 460% en vez del 13% real. | 11.2 y Knaflic cap. 2 |
| 6 | **C** — Cuando los valores están lejos de cero (ej. expectativa de vida entre 60 y 81 años), las barras serían enormes y casi idénticas. Los puntos enfocan la atención en las diferencias, no en la longitud total. | 11.2 |
| 7 | **B** — Las barras que no tocan el eje (las que están apiladas arriba) no tienen una línea de base fija. No se puede comparar visualmente la altura de una barra de mujeres en 1ª clase con una en 3ª clase porque arrancan a distintas alturas. | 11.2 |
| 8 | **C** — El violin plot muestra la densidad estimada completa, revelando bimodalidad, asimetrías y otras estructuras que el boxplot (que solo muestra cuartiles) no puede mostrar. | 11.2 |
| 9 | **C** — Con pocas categorías (3-5), una torta puede ser efectiva para enfatizar fracciones simples (mitad, tercio, cuarto) y relaciones entre porciones adyacentes. Para series temporales o muchas categorías, es mala elección. | 11.3 |
| 10 | **A** — Un mosaic plot requiere que cada variable categórica cubra el 100% de las observaciones, y que toda combinación de categorías sea posible en principio. Divide el área total en rectángulos cuyas dimensiones representan las proporciones de cada variable. | 11.3 |
| 11 | **B** — Solo la barra de abajo (tocando el eje) y la de arriba (tocando el techo) tienen una línea de base consistente entre columnas. Las barras del medio flotan a distintas alturas, haciendo imposible comparar sus longitudes visualmente. | 11.3 |
| 12 | **B** — El ojo humano es mucho peor para comparar áreas que para comparar posiciones. Diferencias pequeñas en los datos se traducen en diferencias de área casi imperceptibles, haciendo el bubble chart impreciso para comparaciones. | 11.4 |
| 13 | **C** — Un coeficiente de correlación de -0.9 indica una relación negativa fuerte: cuando una variable sube, la otra tiende a bajar de manera consistente. No es perfecta (sería -1.0) pero es muy marcada. | 11.4 |
| 14 | **B** — Los slopegraphs son ideales para datos apareados con pocas observaciones donde importa identificar cada elemento. Las líneas conectan el valor "antes" con el "después", y la pendiente muestra dirección y magnitud del cambio. | 11.4 |
| 15 | **B** — Etiquetar las curvas directamente evita que el lector tenga que hacer el "viaje de ida y vuelta" entre la leyenda y el gráfico para entender qué curva es cuál. Reduce la carga cognitiva y hace el gráfico más eficiente. | 11.5 |
| 16 | **C** — Un LOESS bien configurado puede extenderse a todo el rango de los datos, a diferencia del promedio móvil que necesariamente es más corto que la serie original. El LOESS usa todos los puntos disponibles para estimar la curva en cada ubicación. | 11.5 |
| 17 | **B** — La proyección de Mercator conserva ángulos (útil para navegación) pero distorsiona groseramente las áreas cerca de los polos. Groenlandia parece más grande que África cuando en realidad África es 14 veces más grande. | 11.6 |
| 18 | **B** — Colorear densidades (población/km², PBI per cápita) corrige por el tamaño de la región. Si coloreamos totales, las regiones grandes dominan visualmente aunque estén casi vacías, distorsionando la percepción. | 11.6 |
| 19 | **B** — Una barra de error puede representar desviación estándar, error estándar, intervalo de confianza del 80%, 95%, 99%, rango intercuartílico, mínimo/máximo... y visualmente son idénticas. Siempre hay que especificar qué representan. | 11.6 |
| 20 | **B** — Las barras de error graduadas muestran varios niveles de confianza simultáneamente (ej. 80% como línea fina clara, 95% como línea media, 99% como línea gruesa oscura), transmitiendo que la incertidumbre es un espectro, no un "adentro/afuera" binario. | 11.6 |
| 21 | **B** — Seaborn está construida sobre Matplotlib y proporciona una API de alto nivel optimizada para gráficos estadísticos (boxplots, violin plots, heatmaps, pair plots, etc.) con valores predeterminados visualmente atractivos. | 11.7 |
| 22 | **B** — `sns.histplot()` con el parámetro `kde=True` dibuja un histograma y superpone la curva de densidad estimada. `sns.displot()` es una interfaz más moderna que también lo permite. | 11.7 |
| 23 | **B** — El formato condicional permite aplicar escalas de color (degradados de 2 o 3 colores), barras de datos o conjuntos de íconos a celdas según su valor numérico, creando un efecto similar a un heatmap directamente en la hoja de cálculo. | 11.8 |
| 24 | **B** — Clic derecho sobre cualquier punto de la serie en un gráfico de dispersión abre un menú contextual con la opción "Agregar línea de tendencia". Desde ahí se puede elegir el tipo (lineal, exponencial, polinómica, etc.) y mostrar la ecuación y R². | 11.8 |
| 25 | **B** — Las barras horizontales permiten leer el nombre de la categoría de izquierda a derecha (dirección natural de lectura) antes de ver el dato. Con barras verticales y etiquetas largas, hay que rotar el texto o los lectores tuercen el cuello. | 11.8 y Knaflic cap. 2 |

---

## Interpretación de resultados

- **22-25 correctas:** Dominás el catálogo de gráficos. Podés elegir el gráfico correcto según el tipo de datos y la pregunta. Avanzá al Módulo 12.
- **17-21 correctas:** Buen conocimiento. Repasá las secciones donde fallaste (mirá la columna "Sección de referencia").
- **12-16 correctas:** Conocimiento básico. Releé las secciones donde tuviste más de un error antes de continuar.
- **Menos de 12 correctas:** Volvé a estudiar el módulo completo. La elección del gráfico correcto es una habilidad fundamental para todo lo que sigue.

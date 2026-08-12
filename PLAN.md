# PLAN — Curso de Analista de Datos

Plan de estudio para formar un **analista de datos de negocio**: alguien que limpia, describe, consulta, visualiza y comunica datos para ayudar a tomar decisiones. El curso **no cubre Machine Learning** (clasificación, clustering, redes neuronales, etc.) porque eso es terreno de un científico de datos, no de un analista de negocio.

Las fuentes de referencia están en [SOURCES.md](SOURCES.md). El contenido del curso está escrito con palabras y ejemplos propios, no es una copia de los libros.

Cada módulo incluye varias secciones y termina con una autoevaluación de selección múltiple para que midas tu progreso sin ayuda externa. El módulo 15 es la excepción: se evalúa con una rúbrica porque es un proyecto completo.

## Bloques del curso

El curso se organiza en 5 bloques, 16 módulos en total:

| Bloque | Módulos | Qué gana el estudiante |
|---|---|---|
| **Fundamentos** | 0 | Instalar y usar Python y SQL a nivel básico. Prerrequisito obligatorio. |
| **Principiante** | 1–3 | Entender el rol del analista, describir datos con números y detectar estadísticas engañosas. |
| **Intermedio** | 4–8 | Elegir métricas de negocio, consultar bases de datos con SQL, razonar con probabilidad e hipótesis, modelar relaciones entre variables. |
| **Avanzado** | 9–14 | Pronosticar series de negocio, dominar SQL avanzado, diseñar visualizaciones que comunican, ejecutar proyectos en Excel y entender la analítica como estrategia. |
| **Capstone** | 15 | Demostrar todas las habilidades juntas en un proyecto de principio a fin — el equivalente a una prueba técnica real. |

Un analista que complete Fundamentos + Principiante + Intermedio ya puede describir, consultar y explicar datos con rigor. Avanzado y Capstone agregan pronóstico, comunicación ejecutiva, visión estratégica y un entregable para tu portafolio.

## Cómo usar este plan

Regla de ritmo: una sección por día. Contá las secciones de un módulo y esos son los días que lleva.

1. Empezá por el Módulo 0 si no tenés experiencia previa con Python o SQL. Si ya sabés programar y escribir consultas básicas, podés saltarlo — pero resolvé el checkpoint de la sección 0.6 para confirmarlo.
2. Estudiá los módulos en orden, dentro de su bloque. Los bloques construyen uno sobre otro.
3. En cada módulo, las secciones van de lo general a lo específico. Las secciones marcadas con 🔧 son prácticas.
4. Reproducí el código de las prácticas en tu computadora. La práctica no es opcional.
5. Al terminar cada módulo, resolvé la autoevaluación sin mirar las respuestas.
6. Contrastá tus respuestas. Si fallás una pregunta, volvé a la sección correspondiente antes de avanzar.
7. El Módulo 15 se evalúa con la rúbrica de la sección 15.6, no con preguntas de selección múltiple.

---

# Fundamentos

## Módulo 0: Fundamentos de Python y SQL

**Concepto:** prerrequisito técnico obligatorio. Sin esto, el resto del curso no es viable — el Módulo 2 ya exige cargar datos con pandas y graficar. Este módulo es 100 % práctico.

**Referencias:** Python for Data Analysis (Computer Science Academy y Oscar Scratch) · SQL for Data Analysis: Beginner's Guide (Louis Johanson, capítulo 1).

 ### Sección 0.1: Instalación y entorno

- Instalar Python 3 y un editor (VS Code o Jupyter Notebook).
- Crear y activar un entorno virtual.
- Instalar librerías: pandas, numpy, matplotlib, seaborn, scipy.

### Sección 0.2: Fundamentos del lenguaje Python

- Variables y tipos de datos básicos.
- Estructuras: listas, diccionarios, tuplas.
- Condicionales y bucles.
- Funciones.
- Importar librerías.

### Sección 0.3: Primer contacto con pandas

- Series y DataFrame: las dos estructuras centrales.
- Leer archivos de datos.
- Explorar con `.head()`, `.info()`, `.describe()`.
- Seleccionar columnas y filas.

### Sección 0.4: Primer contacto con matplotlib

- Gráficos de línea, barra e histograma.
- Gráfico de dispersión.
- Guardar un gráfico como imagen.

### Sección 0.5: Fundamentos de SQL y SQLite

- Instalar SQLite.
- Crear una base de datos de ejemplo.
- Primeras consultas: `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`.

### Sección 0.6: 🔧 Checkpoint de salida

- Cargar datos con pandas, generar `.describe()` y un histograma, sin ayuda.
- Conectarse a una base SQLite y ejecutar un `SELECT` con `WHERE`, sin ayuda.
- Si completás esto sin trabarte, estás listo para el Módulo 1.

### Sección 0.7: Autoevaluación

---

# Nivel Principiante

## Módulo 1: El rol del analista de datos y el pensamiento con datos

**Concepto:** qué hace un analista, cómo se piensa con datos y por qué la analítica es una capacidad estratégica.

**Referencias:** Data Science for Business (Provost & Fawcett, capítulos 1 y 2) · Competing on Analytics (Davenport & Harris, capítulos 1 a 3).

### Sección 1.1: El analista en el ecosistema de datos

- Diferencia entre analista, científico e ingeniero de datos.
- La cadena de valor: dato → información → conocimiento → decisión.
- El analista como traductor entre datos, negocio y personas que deciden.
- Habilidades clave: estadística, SQL, visualización, curiosidad y comunicación.

### Sección 1.2: Decisiones basadas en datos

- Decidir con evidencia en vez de intuición.
- Por qué "los datos hablan solos" es falso: necesitan pregunta, contexto y análisis.
- Niveles de madurez: de no saber nada a predecir y optimizar.

### Sección 1.3: La analítica como ventaja competitiva

- Empresas que usan la analítica de forma distintiva en sus procesos clave.
- La analítica no es un reporte: es un proceso integrado en la operación.
- Evidencia de que la capacidad analítica mejora el rendimiento del negocio.

### Sección 1.4: Del problema de negocio a la pregunta analítica

- El ciclo de vida: entender el negocio → entender los datos → preparar → analizar → evaluar → comunicar.
- Preguntas descriptivas (qué pasó), diagnósticas (por qué pasó) y predictivas (qué va a pasar).
- El producto final: un reporte, un tablero, una recomendación o una decisión.

### Sección 1.5: Autoevaluación

---

## Módulo 2: Estadística descriptiva — resumir datos con números

**Concepto:** describir un conjunto de datos con medidas de centro, dispersión y forma. Una variable a la vez. La relación entre variables se cubre en el Módulo 8.

**Referencias:** Practical Statistics for Data Scientists (Bruce, Bruce & Gedeck, capítulo 1) · Beginning Statistics With Data Analysis (capítulos 1 a 4) · Naked Statistics (Charles Wheelan, capítulos 2 y 3).

### Sección 2.1: Tipos de datos y datos estructurados

- Variables numéricas (continuas y discretas) y categóricas (nominales y ordinales).
- Datos estructurados: formato de tabla con filas y columnas.
- Otros formatos: series temporales, texto (mención breve).

### Sección 2.2: Medidas de posición central

- Media: sensible a valores extremos.
- Mediana: resistente a valores atípicos.
- Moda: el valor más frecuente.
- Media recortada: punto medio entre media y mediana.
- Cuándo usar cada una.

### Sección 2.3: Medidas de dispersión

- Rango, rango intercuartílico y percentiles.
- Varianza y desviación estándar.
- Error estándar vs. desviación estándar.
- Coeficiente de variación para comparar escalas distintas.

### Sección 2.4: Explorar la distribución de los datos

- Tablas de frecuencia e histogramas.
- Diagramas de caja: mediana, cuartiles y valores atípicos.
- Gráficos de densidad.
- Distribuciones simétricas, asimétricas y bimodales.

### Sección 2.5: 🔧 Práctica — resúmenes estadísticos en Python

- Cargar datos con pandas.
- `describe()` para obtener medias, cuartiles y desviaciones.
- Calcular mediana, moda y percentiles.
- Generar histogramas, diagramas de caja y curvas de densidad.

### Sección 2.6: 🔧 Práctica — resúmenes estadísticos en Excel

- Tablas dinámicas para agrupar y resumir.
- Funciones: `PROMEDIO`, `MEDIANA`, `MODA.UNO`, `DESVEST.M`, `PERCENTIL`.
- Crear histogramas y diagramas de caja en Excel.

### Sección 2.7: Cómo las estadísticas descriptivas engañan

- Adelanto de las trampas clásicas: muestras sesgadas, promedios engañosos, cifras que faltan, gráficos tramposos. Se desarrollan en profundidad en el Módulo 3.
- Cambiar la unidad de análisis puede dar conclusiones opuestas.
- Comparaciones sin ajustar: inflación y estacionalidad.

### Sección 2.8: Autoevaluación

---

## Módulo 3: Escepticismo estadístico — cómo engañar con estadística (y cómo defenderte)

**Concepto:** reconocer los trucos y manipulaciones que distorsionan las estadísticas, y qué preguntas hacer para desenmascararlos. Se estudia temprano porque es la habilidad crítica que hace confiable todo lo que sigue.

**Referencias:** How to Lie with Statistics (Darrell Huff) · Naked Statistics (Charles Wheelan, capítulo 3).

### Sección 3.1: La muestra con sesgo incorporado

- Encuestas donde solo responde cierto tipo de persona.
- Sesgo de voluntariado: los que responden no representan al total.
- Cómo evaluar si una muestra es representativa.

### Sección 3.2: El promedio bien elegido

- Media, mediana y moda: mismos datos, tres historias distintas.
- "El salario promedio es X" — ¿cuál promedio?
- Por qué en ingresos la media siempre es mayor que la mediana.

### Sección 3.3: Las cifras que faltan

- Porcentajes sin base: "subió 50 %" — ¿de cuánto a cuánto?
- Sin medida de dispersión: la media sola no alcanza.
- Tamaño de muestra omitido.
- Precisión sin sentido: decimales que no vienen al caso.

### Sección 3.4: Mucho ruido y pocas nueces

- Diferencias que no son significativas presentadas como hallazgos.
- Ruido vs. señal: cómo distinguir un efecto real de la variación natural.
- El peligro de las muestras pequeñas.

### Sección 3.5: El gráfico engañoso

- Eje vertical truncado para exagerar diferencias.
- Escalas no lineales mal etiquetadas.
- Gráficos con objetos 3D que distorsionan la percepción.
- Gráficos que impresionan pero no informan.

### Sección 3.6: La cifra semiadjunta y la falacia post hoc

- Cifra semiadjunta: usar un dato real que no prueba lo que se afirma.
- Post hoc: asumir que si B ocurre después de A, A causó B.
- Cómo identificar cuándo una afirmación "basada en datos" no prueba lo que dice.

### Sección 3.7: Cómo "estadisticular"

- Técnicas de manipulación estadística:
  - Elegir la medida que favorece tu caso.
  - Cambiar la definición a mitad del estudio.
  - Seleccionar los datos que confirman tu hipótesis.
  - Confundir correlación con causalidad a propósito.
  - Extrapolar más allá de lo razonable.

### Sección 3.8: Cómo defenderte — las 5 preguntas

- ¿Quién lo dice? (fuente, intereses).
- ¿Cómo lo sabe? (método, muestra).
- ¿Qué falta? (información omitida).
- ¿Cambiaron de tema? (la conclusión no se sigue de los datos).
- ¿Tiene sentido? (la prueba de realidad).

### Sección 3.9: 🔧 Práctica — cazadores de malas estadísticas

- Buscar ejemplos reales de estadísticas engañosas en medios o publicidad.
- Aplicar las 5 preguntas a cada uno.
- Rediseñar el gráfico o reformular la afirmación de manera honesta.

### Sección 3.10: Autoevaluación

---

# Nivel Intermedio

## Módulo 4: Métricas de negocio — qué medir, no solo cómo

**Concepto:** el curso enseña *cómo* analizar. Pero sin saber *qué* medir, podés hacer estadística impecable sobre las métricas equivocadas. Este módulo enseña a razonar sobre indicadores de negocio.

**Referencias:** Data Science for Business (Provost & Fawcett, capítulos 1, 2 y 13) · Competing on Analytics (Davenport & Harris, capítulos 1 a 3).

### Sección 4.1: Qué es un KPI

- Definición y criterios para un buen indicador.
- Indicadores que anticipan (leading) vs. los que miran al pasado (lagging).
- Métrica de vanidad vs. métrica útil para decidir.

### Sección 4.2: Métricas por área funcional

- Marketing: costo de adquisición, retorno publicitario, tasa de conversión.
- Producto: usuarios activos, retención, tasa de abandono, satisfacción.
- Ventas: pipeline, tasa de cierre, ingreso recurrente, valor de vida del cliente.
- Finanzas: márgenes, rentabilidad, retorno de inversión.
- Operaciones: eficiencia, tiempos de entrega, tasa de defectos.

### Sección 4.3: Diseñar y segmentar una métrica

- Elegir el denominador correcto.
- Segmentar por grupo, canal o región.
- Cuidado al promediar tasas entre grupos de distinto tamaño.
- Lista de verificación para diseñar métricas.

### Sección 4.4: De la pregunta de negocio a la métrica

- Cinco preguntas para traducir un objetivo vago a métricas concretas.
- Métricas que compiten entre sí.
- Dos casos completos de aplicación.

### Sección 4.5: 🔧 Práctica — elegir y calcular métricas

- Caso de negocio con datos de clientes, pagos y marketing.
- Identificar métricas relevantes y justificar cuáles se descartan.
- Calcularlas y escribir una recomendación.

### Sección 4.6: Autoevaluación

---

## Módulo 5: SQL fundamental — consultar bases de datos

**Concepto:** extraer, filtrar, agrupar y combinar datos de bases de datos relacionales. La habilidad técnica más transversal del analista.

**Referencias:** SQL for Data Analysis: Beginner's Guide (Louis Johanson, capítulos 1 a 10) · Dive Into Data Science (Bradford Tuckfield, capítulo 11).

### Sección 5.1: Fundamentos de SQL

- Qué es una base de datos relacional: tablas, columnas, filas, claves.
- Sintaxis básica: `SELECT`, `FROM`, `WHERE`.
- Filtrar con condiciones.
- Ordenar y limitar resultados.

### Sección 5.2: Agregaciones y agrupamientos

- `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`.
- `GROUP BY`: calcular agregados por categoría.
- `HAVING`: filtrar grupos.
- Diferencia entre `WHERE` (filtra filas) y `HAVING` (filtra grupos).

### Sección 5.3: Unir tablas

- Por qué los datos viven en varias tablas.
- `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`.
- Unir más de dos tablas en una misma consulta.

### Sección 5.4: Subconsultas

- Subconsulta en `WHERE`.
- Subconsulta en `FROM`.
- Subconsultas correlacionadas.

### Sección 5.5: Funciones y expresiones

- Funciones de texto, fecha y condicionales.
- Manejo de valores nulos.

### Sección 5.6: Optimización y buenas prácticas

- Índices y cómo aceleran las búsquedas.
- Escribir consultas legibles: formato y buenos nombres.

### Sección 5.7: 🔧 Práctica — ejercicios SQL

- Crear una base de datos de ejemplo.
- Ejercicios progresivos: consultas simples, agregaciones, uniones, subconsultas.
- Usar SQL desde Python.
- Resolver problemas de negocio reales.

### Sección 5.8: Autoevaluación

---

## Módulo 6: Muestreo, distribuciones, probabilidad y el teorema de Bayes

**Concepto:** entender cómo una muestra se relaciona con su población, cómo estimar la incertidumbre, y cómo actualizar una creencia con evidencia nueva.

**Referencias:** Practical Statistics for Data Scientists (Bruce, Bruce & Gedeck, capítulo 2) · Beginning Statistics With Data Analysis (capítulos 5 a 8) · Naked Statistics (Charles Wheelan, capítulos 4 a 8) · Data Science for Business (Provost & Fawcett, capítulo 9).

### Sección 6.1: Población, muestra y muestreo aleatorio

- Población vs. muestra.
- Muestreo aleatorio simple.
- Sesgo de muestra.
- Regresión a la media.

### Sección 6.2: Sesgo de selección y calidad de los datos

- Sesgo de autoselección.
- Sesgo de supervivencia.
- Si los datos son malos, ningún análisis los salva.
- El tamaño de la muestra no compensa el sesgo.

### Sección 6.3: Distribuciones muestrales y el teorema central del límite

- Qué pasa si tomamos muchas muestras.
- El teorema central del límite.
- Cuándo aplicarlo.

### Sección 6.4: Probabilidad básica

- Espacio muestral, eventos y probabilidad.
- Probabilidad condicional.
- Independencia de eventos.
- Valor esperado.

### Sección 6.5: La distribución normal y otras distribuciones clave

- La curva normal.
- Puntuaciones z y estandarización.
- Otras distribuciones: binomial y Poisson.
- Distribuciones de cola larga.

### Sección 6.6: Intervalos de confianza y bootstrap

- Intervalo de confianza: rango plausible para el valor real.
- Bootstrap: remuestrear para estimar la distribución de un estadístico.

### Sección 6.7: El teorema de Bayes

- Fórmula de Bayes.
- Creencia antes de la evidencia vs. creencia actualizada.
- Uso en negocio: actualizar riesgo de fraude, abandono o falla con evidencia nueva.

### Sección 6.8: 🔧 Práctica — muestreo, bootstrap y probabilidad en Python

- Simular muestreo aleatorio.
- Visualizar el teorema central del límite.
- Bootstrap manual.
- Aplicar Bayes a un caso simple.

### Sección 6.9: 🔧 Checkpoint de salida

- Verificación conceptual de todos los temas del módulo.
- Puente hacia el Módulo 7: cada concepto se conecta con una herramienta de pruebas de hipótesis.

### Sección 6.10: Autoevaluación

---

## Módulo 7: Pruebas de hipótesis y experimentación

**Concepto:** decidir si un efecto observado es real o fruto del azar, mediante pruebas formales y experimentos controlados.

**Referencias:** Practical Statistics for Data Scientists (Bruce, Bruce & Gedeck, capítulo 3) · Dive Into Data Science (Bradford Tuckfield, capítulos 3 y 4) · Naked Statistics (Charles Wheelan, capítulos 9 a 13).

### Sección 7.1: El marco de la prueba de hipótesis

- Hipótesis nula (no hay efecto) e hipótesis alternativa (sí lo hay).
- El p-valor.
- Nivel de significancia.
- Errores tipo I (falso positivo) y tipo II (falso negativo).

### Sección 7.2: Pruebas basadas en remuestreo

- Prueba de permutación.
- Ventaja: no requiere supuestos fuertes sobre los datos.

### Sección 7.3: Pruebas estadísticas clásicas

- Prueba t para comparar dos grupos.
- ANOVA para comparar tres o más grupos.
- Prueba chi-cuadrado para variables categóricas.
- Cuándo usar cada una.

### Sección 7.4: Pruebas múltiples

- Al hacer muchas pruebas, aumenta la probabilidad de falsos positivos.
- Correcciones para controlar este riesgo.

### Sección 7.5: Experimentos A/B

- Grupo de control y grupo de tratamiento.
- Medir la métrica objetivo y calcular significancia.
- Tamaño de muestra necesario.
- Efecto práctico vs. significancia estadística.

### Sección 7.6: Evaluación de programas e inferencia causal

- El desafío del contrafactual: ¿qué habría pasado sin la intervención?
- Métodos cuando no se puede hacer un experimento controlado.

### Sección 7.7: 🔧 Práctica — pruebas de hipótesis y A/B en Python

- Prueba t, ANOVA, chi-cuadrado con Python.
- Simular un experimento A/B completo.

### Sección 7.8: 🔧 Práctica — pruebas en Excel

- Prueba t y ANOVA con las herramientas de Excel.
- Simular datos de un experimento A/B.

### Sección 7.9: Autoevaluación

---

## Módulo 8: Correlación y regresión

**Concepto:** modelar la relación entre variables para explicar y predecir con estadística, sin entrar en Machine Learning.

**Referencias:** Practical Statistics for Data Scientists (Bruce, Bruce & Gedeck, capítulo 4) · Naked Statistics (Charles Wheelan, capítulos 4, 11 y 12) · Dive Into Data Science (Bradford Tuckfield, capítulo 2).

### Sección 8.1: Correlación en profundidad

- Coeficiente de correlación: qué mide y cómo interpretarlo.
- Correlación de rangos para relaciones no lineales.
- Visualizar correlaciones.
- Correlación no implica causalidad.

### Sección 8.2: Regresión lineal simple

- La recta que mejor se ajusta a los datos.
- Ecuación de la recta e interpretación de coeficientes.
- R²: proporción de varianza explicada.
- Predecir vs. explicar.

### Sección 8.3: Regresión lineal múltiple

- Agregar más variables al modelo.
- Interpretación de cada coeficiente.
- Variables correlacionadas entre sí.
- Interacciones entre variables.

### Sección 8.4: Diagnóstico de la regresión

- Supuestos del modelo lineal.
- Detectar valores atípicos e influyentes.
- Verificar que los supuestos se cumplan.

### Sección 8.5: Errores comunes en regresión

- Extrapolar fuera del rango de los datos.
- No confundir regresión a la media con un efecto causal.
- Cifras semiadjuntas y falacias post hoc aplicadas a regresión.

### Sección 8.6: 🔧 Práctica — correlación y regresión en Python

- Matriz de correlación.
- Regresión lineal simple y múltiple.
- Diagnóstico visual.

### Sección 8.7: 🔧 Práctica — correlación y regresión en Excel

- Calcular correlaciones en Excel.
- Agregar línea de tendencia a un gráfico.
- Regresión con herramientas de análisis.

### Sección 8.8: Autoevaluación

---

# Nivel Avanzado

## Módulo 9: Series temporales y pronóstico de negocio

**Concepto:** analizar datos donde el orden temporal importa, detectar tendencias y estacionalidad, y pronosticar métricas de negocio.

**Referencias:** Dive Into Data Science (Bradford Tuckfield, capítulo 2) · Analyzing Panel Data (Gregory Markus) · Forecasting: Principles and Practice (Hyndman & Athanasopoulos, gratis en internet).

### Sección 9.1: Exploración y limpieza de series temporales

- Datos indexados por tiempo.
- Detectar y tratar datos erróneos en contexto temporal.
- Visualizar la serie.

### Sección 9.2: Descomposición de series temporales

- Componentes: tendencia, estacionalidad y residuo.
- Suavizado para aislar la tendencia.
- Detectar ciclos regulares.

### Sección 9.3: Modelado y pronóstico

- Modelar tendencia con regresión sobre el tiempo.
- Capturar estacionalidad.
- Comparar modelos por su error de pronóstico.
- Limitación: el pasado no siempre predice el futuro.

### Sección 9.4: Introducción a datos de panel

- Múltiples unidades observadas en múltiples periodos.
- Ventajas sobre series de tiempo puras.
- Aplicaciones: seguimiento de grupos, evaluación de cambios a lo largo del tiempo.

### Sección 9.5: 🔧 Práctica — series temporales en Python y Excel

- Manejo de fechas con pandas.
- Descomposición de series.
- Regresión con términos temporales.
- En Excel: gráficos de línea con tendencia.

### Sección 9.6: Autoevaluación

---

## Módulo 10: SQL avanzado y arquitectura de datos

**Concepto:** técnicas avanzadas de consulta, integración con grandes volúmenes de datos y responsabilidad ética en el manejo de datos.

**Referencias:** SQL for Data Analysis: Pro-Level Guide (Louis Johanson, capítulos 1 a 5, 12 a 14) · SQL for Data Analysis: Beginner's Guide (Louis Johanson, capítulos 11 a 13).

### Sección 10.1: Funciones de ventana

- Cálculos sobre grupos de filas sin colapsarlas.
- Numerar y ordenar dentro de grupos.
- Acceder a la fila anterior o siguiente.
- Acumulados.

### Sección 10.2: Tipos de datos complejos

- Datos semiestructurados (JSON) en SQL.
- Arreglos y cómo desanidarlos.
- Consultas geoespaciales básicas.

### Sección 10.3: Data warehousing y modelado dimensional

- Bases de datos transaccionales vs. analíticas.
- Esquema estrella: tabla de hechos y tablas de dimensión.
- Procesos de extracción, transformación y carga.

### Sección 10.4: SQL en la nube y grandes datos

- Data lakes vs. data warehouses.
- Panorama de herramientas para datos masivos.
- Integración SQL + Python.

### Sección 10.5: Ética de datos

- Responsabilidad al manejar datos personales.
- Anonimización y acceso con privilegio mínimo.
- Auditoría de consultas.

### Sección 10.6: 🔧 Práctica — consultas avanzadas

- Ejercicios con funciones de ventana.
- Diseñar un esquema estrella para un caso de ventas.

### Sección 10.7: Autoevaluación

---

## Módulo 11: Visualización I — catálogo de gráficos

**Concepto:** elegir el gráfico correcto según el tipo de datos y la pregunta que queremos responder.

**Referencias:** Fundamentals of Data Visualization (Claus Wilke, capítulos 1 a 16) · Storytelling with Data (Cole Nussbaumer Knaflic, capítulo 2).

### Sección 11.1: Del dato a la estética visual

- Mapear variables a atributos visuales: posición, tamaño, color, forma.
- Tipos de escalas y qué estéticas admiten.
- Sistemas de coordenadas.
- Ejes lineales y logarítmicos.

### Sección 11.2: Cantidades y distribuciones

- Barras y puntos para cantidades por categoría.
- Histogramas, curvas de densidad y diagramas de caja.
- Comparar múltiples distribuciones.

### Sección 11.3: Proporciones

- Gráficos de torta: cuándo sí y cuándo no.
- Barras apiladas como alternativa.
- Otras opciones para proporciones anidadas.

### Sección 11.4: Relaciones entre variables

- Gráfico de dispersión: la herramienta principal para dos variables.
- Mapas de calor para muchas variables.
- Datos pareados: antes y después.

### Sección 11.5: Series temporales

- Línea como gráfico por defecto para tiempo.
- Múltiples series en un mismo gráfico.
- Suavizado de tendencias.

### Sección 11.6: Datos geoespaciales e incertidumbre

- Mapas de regiones coloreadas por valor.
- Barras de error e intervalos de confianza.
- Presentar probabilidades como frecuencias.

### Sección 11.7: 🔧 Práctica — gráficos en Python

- Control detallado con matplotlib.
- API de alto nivel con seaborn.
- Crear cada tipo principal de gráfico.

### Sección 11.8: 🔧 Práctica — gráficos en Excel

- Insertar y personalizar gráficos.
- Gráficos combinados.
- Armar un tablero simple.

### Sección 11.9: Autoevaluación

---

## Módulo 12: Visualización II — diseño, narrativa y comunicación

**Concepto:** el gráfico no solo debe ser correcto; debe comunicar. Diseño limpio, foco visual y narrativa para convencer.

**Referencias:** Storytelling with Data (Cole Nussbaumer Knaflic, capítulos 1, 3 a 10) · Fundamentals of Data Visualization (Claus Wilke, capítulos 17 a 22) · The Visual Display of Quantitative Information (Edward Tufte).

### Sección 12.1: Contexto: análisis exploratorio vs. explicativo

- Explorar es para el analista; comunicar es para la audiencia.
- Tres preguntas antes de graficar: quién, qué necesitan saber, qué querés que hagan.
- Planificar la narrativa visual antes de tocar la herramienta.

### Sección 12.2: Eliminar el desorden

- Cada elemento que no suma, resta.
- Principios de percepción visual aplicados.
- Método paso a paso para limpiar un gráfico.

### Sección 12.3: Dirigir la atención

- El cerebro procesa algunos atributos antes de la atención consciente.
- Tamaño, color, posición para guiar la mirada.
- Un solo punto focal por gráfico.

### Sección 12.4: Tinta proporcional

- Lo que el ojo percibe debe ser proporcional al dato.
- Maximizar la tinta que representa datos, eliminar la decoración.
- El factor de mentira: cuando el gráfico exagera la diferencia real.

### Sección 12.5: Color

- Color para distinguir categorías.
- Color para representar valores.
- Diseñar para daltonismo.
- El color no debe ser el único canal de información.

### Sección 12.6: Múltiples paneles, títulos y tablas

- Repetir el mismo gráfico para distintas categorías.
- Títulos que declaran el hallazgo, no que describen el gráfico.
- Cuándo una tabla comunica mejor que un gráfico.

### Sección 12.7: Narrativa y storytelling

- Estructura con principio, desarrollo y final.
- Tensión narrativa: plantear un problema y mostrar cómo los datos lo resuelven.
- El gráfico debe provocar una decisión.

### Sección 12.8: Diseño integral

- Accesibilidad y simplicidad.
- La estética facilita la aceptación.
- El primer gráfico es un borrador; el quinto es comunicación.

### Sección 12.9: 🔧 Práctica — rediseñar un gráfico malo

- Tomar un gráfico desordenado y limpiarlo paso a paso.
- Crear la versión final en Python y en Excel.
- Preparar una presentación de 3 diapositivas que cuente la historia.

### Sección 12.10: Autoevaluación

---

## Módulo 13: Excel para el analista de datos

**Concepto:** Excel como herramienta de análisis — tablas dinámicas, fórmulas, limpieza y tableros. Integra estadística, correlación y diseño visual ya vistos, todo dentro de Excel.

**Referencias:** este módulo es aplicado. Los conceptos vienen de módulos anteriores.

### Sección 13.1: Tablas dinámicas

- Crear una tabla dinámica desde datos.
- Filas, columnas, valores y filtros.
- Agrupar por fecha.
- Campos calculados.

### Sección 13.2: Fórmulas esenciales del analista

- Búsqueda y referencia.
- Lógica condicional.
- Funciones de texto y fecha.
- Agregación condicional.

### Sección 13.3: Limpieza de datos en Excel

- Quitar duplicados, rellenar celdas vacías.
- Separar texto en columnas.
- Validación de datos.
- Formato condicional para detectar anomalías.

### Sección 13.4: Análisis estadístico en Excel

- Herramientas de análisis estadístico.
- Funciones para correlación y regresión.
- Análisis de sensibilidad.

### Sección 13.5: Tableros en Excel

- Combinar tablas dinámicas, gráficos y segmentación.
- Diseño limpio: eliminar lo que sobra.
- Preparar un tablero ejecutivo de una sola página.

### Sección 13.6: 🔧 Práctica — proyecto integral en Excel

- Recibir datos sin procesar.
- Limpiarlos, analizarlos y graficarlos.
- Crear un tablero resumen.
- Escribir conclusiones con recomendaciones.

### Sección 13.7: Autoevaluación

---

## Módulo 14: Estrategia analítica — del proyecto al negocio

**Concepto:** cómo las organizaciones construyen y sostienen su capacidad analítica. El marco para entender dónde encaja tu trabajo como analista.

**Referencias:** Competing on Analytics (Davenport & Harris, capítulos 6 a 9) · Data Science for Business (Provost & Fawcett, capítulos 13 y 14).

### Sección 14.1: El modelo DELTA

- Cinco pilares: Datos, Empresa, Liderazgo, Objetivos, Analistas.
- Evaluar la capacidad analítica de una organización.

### Sección 14.2: Etapas de madurez analítica

- De no tener nada a competir con analítica.
- Dos caminos para progresar: desde arriba o con proyectos chicos.
- La madurez no es solo técnica, es cultural.

### Sección 14.3: Trabajar con datos y con la gerencia

- Los tres grupos humanos: dirección, analistas profesionales, analistas aficionados.
- El analista como traductor entre datos y decisión.
- Cómo presentar hallazgos a quienes deciden.

### Sección 14.4: Arquitectura de datos (panorama)

- Componentes de una plataforma analítica.
- Data warehouse, data mart, data lake: cuándo usar cada uno.
- Gobierno de datos.

### Sección 14.5: Sostenibilidad de la ventaja competitiva

- Activos difíciles de replicar.
- La ventaja no está en la herramienta: está en los datos, el talento y la cultura.

### Sección 14.6: Ética, privacidad y responsabilidad

- Datos de personas: consentimiento y propósito legítimo.
- Sesgo en reportes y métricas.
- Transparencia: poder explicar de dónde sale cada número.

### Sección 14.7: Autoevaluación

---

# Capstone

## Módulo 15: Proyecto integrador — de los datos a la recomendación

**Concepto:** aplicar todo el curso en un solo proyecto de principio a fin, como lo harías en un trabajo real o una prueba técnica.

**Referencias:** ninguna nueva — integra todos los módulos anteriores.

### Sección 15.1: El caso de negocio

- Presentación del caso: un comercio electrónico con 3.5 años de datos.
- Cinco preguntas de negocio de la gerencia.
- Estructura completa de la base de datos.

### Sección 15.2: Extracción con SQL

- Crear la base de datos con datos realistas.
- Problemas de calidad incluidos a propósito.
- Consultas SQL para cada pregunta de negocio.

### Sección 15.3: Limpieza y transformación en Python

- Cargar e inspeccionar los datos.
- Detectar y corregir problemas de calidad.
- Crear variables derivadas.

### Sección 15.4: Análisis estadístico aplicado

- Estadística descriptiva, pruebas de hipótesis, correlación y regresión.
- Un análisis para cada una de las cinco preguntas.

### Sección 15.5: Visualización y comunicación

- Cinco gráficos con diseño limpio.
- Presentación ejecutiva de 5 diapositivas.
- Documento con metodología y limitaciones.

### Sección 15.6: Evaluación por rúbrica

Este módulo se evalúa contra una rúbrica de 5 criterios (mínimo 18 de 25 puntos para aprobar):

- Corrección del SQL.
- Calidad de la limpieza.
- Pertinencia del análisis estadístico.
- Efectividad de las visualizaciones.
- Calidad de las recomendaciones.

---

## Resumen del camino

| Bloque | Módulo | Concepto | Secciones (= días) |
|---|---|---|---|
| Fundamentos | 0 | Fundamentos de Python y SQL | 7 |
| Principiante | 1 | Pensamiento analítico y rol del analista | 5 |
| Principiante | 2 | Estadística descriptiva | 8 |
| Principiante | 3 | Escepticismo estadístico | 10 |
| Intermedio | 4 | Métricas de negocio | 6 |
| Intermedio | 5 | SQL fundamental | 8 |
| Intermedio | 6 | Muestreo, distribuciones, probabilidad y Bayes | 9 |
| Intermedio | 7 | Pruebas de hipótesis y experimentación | 9 |
| Intermedio | 8 | Correlación y regresión | 8 |
| Avanzado | 9 | Series temporales y pronóstico | 6 |
| Avanzado | 10 | SQL avanzado y arquitectura de datos | 7 |
| Avanzado | 11 | Visualización I — catálogo de gráficos | 9 |
| Avanzado | 12 | Visualización II — diseño y storytelling | 10 |
| Avanzado | 13 | Excel para el analista de datos | 7 |
| Avanzado | 14 | Estrategia analítica | 7 |
| Capstone | 15 | Proyecto integrador | 6 |

**Total: 122 secciones en 16 módulos · aproximadamente 24 semanas.**

Fundamentos 7 días · Principiante 23 días · Intermedio 40 días · Avanzado 46 días · Capstone 6 días.

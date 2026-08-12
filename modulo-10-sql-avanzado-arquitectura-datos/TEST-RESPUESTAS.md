# Respuestas — Test de autoevaluación: Módulo 10

**Importante:** leé estas respuestas solo después de haber completado el test sin ayuda. Si fallaste alguna pregunta, la tabla indica a qué sección volver para repasar.

---

| # | Respuesta | Sección | Explicación breve |
|---|---|---|---|
| 1 | B | 10.1 | `RANK()` asigna el mismo número a filas empatadas y produce un salto. Los dos 500 comparten ranking 1, y el 300 recibe ranking 3 (saltó el 2). |
| 2 | C | 10.1 | `GROUP BY` colapsa todas las filas de un grupo en una sola fila. Las window functions mantienen cada fila individual y agregan columnas con cálculos sobre la ventana. |
| 3 | B | 10.1 | `LAG(columna, 2, 0)` mira 2 filas hacia atrás. El tercer parámetro (`0`) es el valor por defecto cuando no existe fila previa. |
| 4 | B | 10.1 | `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` define un frame de 3 filas: la actual más las 2 anteriores. Se usa para promedios móviles y sumas acumuladas de ventana corta. |
| 5 | B | 10.1 | El orden lógico es: FROM → WHERE → GROUP BY → window functions → ORDER BY → LIMIT. Por eso no se pueden filtrar window functions en WHERE. |
| 6 | B | 10.2 | JSONB es la versión binaria de JSON en PostgreSQL. Permite índices GIN para búsquedas rápidas y ya está parseado. JSON es texto plano; se parsea en cada consulta. |
| 7 | B | 10.2 | `jsonb_array_elements()` expande un array JSON en múltiples filas, una por elemento. Se usa con `LATERAL` para cruzar cada fila padre con los elementos de su array. |
| 8 | B | 10.2 | GEOGRAPHY calcula sobre la esfera terrestre considerando la curvatura. Para distancias cortas (< 100 km) GEOMETRY es suficiente y más rápido; para distancias entre ciudades, usá GEOGRAPHY. |
| 9 | B | 10.3 | OLTP (Online Transaction Processing) maneja la operación diaria: muchas transacciones pequeñas y rápidas. OLAP (Online Analytical Processing) analiza grandes volúmenes históricos con consultas complejas. |
| 10 | B | 10.3 | La tabla de hechos contiene claves foráneas (referencias a dimensiones) y medidas numéricas (monto, cantidad, costo). Las descripciones van en las tablas de dimensión. |
| 11 | C | 10.3 | SCD Tipo 2 preserva la historia completa. Cuando un atributo cambia, se inserta una nueva fila con `fecha_inicio`/`fecha_fin`. Permite consultar "¿cómo era este cliente en 2023?" |
| 12 | B | 10.3 | La `dim_fecha` precalcula atributos temporales para evitar hacer `EXTRACT()` en cada consulta sobre millones de filas. También centraliza la lógica de feriados y estacionalidad. |
| 13 | B | 10.4 | Data lake = repositorio de datos crudos en cualquier formato (schema-on-read). Data warehouse = datos limpios, modelados y optimizados para consultas (schema-on-write). Son complementarios. |
| 14 | B | 10.4 | En BigQuery serverless no provisionás ni administrás servidores. Escribís la consulta y Google asigna recursos automáticamente. Pagás por datos leídos, no por hora de servidor. |
| 15 | B | 10.4 | Presto/Trino es un motor de consulta federada. Conecta múltiples fuentes de datos y permite consultarlas unificadas con SQL, sin necesidad de mover los datos a un solo lugar. |
| 16 | B | 10.5 | Cada usuario recibe solo los permisos estrictamente necesarios para su función. Un analista de marketing no necesita ver salarios; un pasante no necesita acceso de escritura. |
| 17 | C | 10.5 | Las consultas parametrizadas (prepared statements) separan el código SQL de los valores. El motor nunca interpreta el valor del parámetro como código, bloqueando la inyección. |
| 18 | B | 10.5 | Si los valores posibles son pocos (ej: los 20 departamentos de Paraguay), un atacante puede hashear los 20 valores y comparar. La solución es usar salt (valor aleatorio por fila) o directamente no exponer el hash. |
| 19 | A | 10.5 | El k-anonimato requiere que cada grupo agregado tenga al menos k individuos. Si k=5 y una celda representa 1 persona, el "promedio" revela el valor exacto de esa persona. |
| 20 | B | 10.2, 10.3 | La arquitectura moderna tiene capas: OLTP (transaccional) → ETL → OLAP (warehouse analítico). El data lake complementa almacenando datos crudos para ciencia de datos y auditoría a largo plazo. |

---

## Resultado

| Correctas | Diagnóstico |
|---|---|
| 18–20 | Dominás SQL avanzado y arquitectura de datos. Pasá al Módulo 11. |
| 14–17 | Buen nivel. Repasá las secciones de las preguntas falladas. |
| 10–13 | Necesitás reforzar. Releé las secciones con errores y rehacé los ejercicios prácticos. |
| 0–9 | Volvé a estudiar el módulo completo. Asegurate de hacer todos los ejercicios de la sección 10.6 antes de reintentar. |

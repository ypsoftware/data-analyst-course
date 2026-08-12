# Test de autoevaluación — Módulo 13: Excel para el analista de datos

**Instrucciones:** elegí la mejor respuesta para cada pregunta. Hay una sola respuesta correcta. Al finalizar, compará con `TEST-RESPUESTAS.md`. Si fallás una pregunta, volvé a la sección indicada antes de avanzar.

> ⬅ [Volver a 13.6 Práctica: proyecto integral en Excel](06-practica-proyecto-integral-excel.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

---

**1.** (Sección 13.1) ¿Cuál de estos formatos de datos fuente es correcto para crear una tabla dinámica?

A) Una tabla con subtotales intercalados por región y filas vacías para separar visualmente.
B) Una tabla con una fila por registro, una columna por variable, sin filas vacías y con encabezados únicos.
C) Una tabla con los meses como columnas repetidas (Ene Ventas, Ene Costo, Feb Ventas, Feb Costo).
D) Una tabla con celdas combinadas para mostrar jerarquías de categorías.

---

**2.** (Sección 13.1) ¿Qué sucede si intentás agrupar por meses un campo de fecha en una tabla dinámica y la opción "Agrupar" no aparece en el menú contextual?

A) La versión de Excel no soporta agrupación de fechas en tablas dinámicas.
B) Significa que la tabla dinámica tiene más de 10,000 filas y Excel limita la agrupación.
C) El campo de Fecha debe estar en la zona de Filtros, no en Filas ni en Columnas.
D) Probablemente hay una o más celdas vacías o con texto en la columna de fechas fuente, lo cual impide que Excel la reconozca como campo de fecha.

---

**3.** (Sección 13.1) ¿Cuál es la diferencia entre un campo calculado y una columna calculada en la tabla fuente?

A) No hay diferencia: ambos producen el mismo resultado.
B) El campo calculado opera sobre los totales agregados de la tabla dinámica; la columna calculada opera sobre cada fila individual en los datos fuente.
C) El campo calculado es más rápido porque no modifica los datos fuente.
D) La columna calculada solo puede contener fórmulas de texto.

---

**4.** (Sección 13.1) ¿Cuál es una ventaja de los segmentadores de datos (slicers) sobre los filtros tradicionales de una tabla dinámica?

A) Los segmentadores permiten filtrar por más de dos campos simultáneamente.
B) Los segmentadores se actualizan automáticamente cuando cambian los datos fuente, a diferencia de los filtros tradicionales.
C) Los segmentadores muestran visualmente qué filtros están activos y permiten seleccionar o deseleccionar valores con un clic.
D) Los segmentadores funcionan en cualquier versión de Excel, mientras que los filtros tradicionales solo están en Excel 2016+.

---

**5.** (Sección 13.2) Recibiste una tabla de Ventas con ID_Producto y necesitás traer el nombre del producto desde una tabla Productos donde la columna A tiene ID y la columna D tiene el nombre. ¿Qué fórmula de búsqueda usarías?

A) `=BUSCARV(A2; Productos!A:D; 4; FALSO)` — es la más rápida y no se rompe al insertar columnas.
B) `=BUSCARX(A2; Productos!A:A; Productos!D:D; "No encontrado")` — busca a la izquierda o derecha y maneja el error integrado.
C) `=INDICE(Productos!A:A; COINCIDIR(A2; Productos!D:D; 0))` — invierte la búsqueda automáticamente.
D) `=TRANSPONER(Productos!A:D)` — convierte filas en columnas para buscar.

---

**6.** (Sección 13.2) ¿Cuál es la principal limitación de `BUSCARV` que `BUSCARX` resuelve?

A) `BUSCARV` no puede buscar valores numéricos, solo texto.
B) `BUSCARV` solo busca hacia la derecha (la columna de búsqueda debe ser la primera del rango) y se rompe si insertás columnas.
C) `BUSCARV` no puede devolver más de una celda por llamada.
D) `BUSCARV` solo funciona en Excel en inglés.

---

**7.** (Sección 13.2) ¿Qué devuelve la siguiente fórmula aplicada sobre una fecha de alta de cliente?

`=SIFECHA(B2; HOY(); "YM")`

A) La cantidad total de meses entre la fecha de alta y hoy.
B) La cantidad de años completos entre ambas fechas.
C) La cantidad de meses sobrantes después de haber contado los años completos.
D) La cantidad de días entre la fecha de alta y hoy.

---

**8.** (Sección 13.2) ¿Por qué `SUMAR.SI.CONJUNTO` coloca el rango a sumar como primer argumento, a diferencia de `SUMAR.SI` que lo coloca al final?

A) Es un error histórico de Microsoft que nunca se corrigió.
B) Porque `SUMAR.SI` solo acepta un par (rango_criterio, criterio) mientras que `SUMAR.SI.CONJUNTO` acepta múltiples pares; poner el rango_suma primero evita ambigüedad sobre cuál es el rango a sumar y cuáles son los criterios.
C) Porque `SUMAR.SI.CONJUNTO` fue diseñado para reemplazar a `SUMAR.SI` y Microsoft quiso diferenciar las sintaxis.
D) En realidad `SUMAR.SI.CONJUNTO` también coloca el rango_suma al final.

---

**9.** (Sección 13.2) Tenés que clasificar clientes en "Nuevo" (menos de 6 meses desde el alta) o "Recurrente" (6 meses o más). La fecha de alta está en B2 y la fecha del pedido en A2. ¿Cuál es la fórmula correcta?

A) `=SI(A2 - B2 < 180; "Nuevo"; "Recurrente")`
B) `=SI(BUSCARX(B2; Clientes!A:A; Clientes!C:C) < 6; "Nuevo"; "Recurrente")`
C) `=SI(SIFECHA(BUSCARX(B2; Clientes!A:A; Clientes!C:C); A2; "M") < 6; "Nuevo"; "Recurrente")`
D) `=SI(DIAS.LAB(B2; A2) < 180; "Nuevo"; "Recurrente")`

---

**10.** (Sección 13.3) ¿Por qué es mala práctica eliminar duplicados directamente sobre los datos originales sin antes hacer una copia?

A) Porque Quitar Duplicados no funciona correctamente si hay más de 10,000 filas.
B) Porque la operación es irreversible: las filas eliminadas desaparecen para siempre y no se pueden recuperar con Deshacer si cerrás y reabrís el archivo.
C) Porque Excel no permite quitar duplicados en la hoja activa.
D) Porque los duplicados siempre son un error de carga y deben eliminarse de inmediato.

---

**11.** (Sección 13.3) ¿Cuál de las siguientes NO es una causa típica de celdas vacías en un dataset de negocio?

A) Un sistema exporta jerarquías mostrando la región una vez y dejando las filas siguientes en blanco.
B) Un formulario tiene campos opcionales que no todos los usuarios completan.
C) `PROMEDIO` devuelve error cuando encuentra celdas vacías y las deja en blanco.
D) Un CSV mal formado con delimitadores inconsistentes deja celdas desplazadas.

---

**12.** (Sección 13.3) Tenés una columna con códigos como "P001", "P002", etc. Al usar Texto en columnas para separar por delimitador, ¿qué configuración es crítica para no perder información?

A) Marcar la casilla "Considerar delimitadores consecutivos como uno solo".
B) Elegir formato "General" para la columna resultante, porque es el más flexible.
C) Elegir formato "Texto" para la columna resultante, para que los códigos como "001" no pierdan los ceros a la izquierda.
D) Elegir formato "Fecha" para que Excel interprete correctamente los códigos.

---

**13.** (Sección 13.3) ¿Cuál es el propósito principal de documentar cada paso de limpieza en una hoja aparte?

A) Cumplir con un requisito formal sin utilidad práctica.
B) Poder justificar ante tu gerente por qué los datos finales difieren de los originales y permitir que otra persona (o vos mismo meses después) entienda qué se hizo.
C) Que Excel recalcule automáticamente las fórmulas basándose en la documentación.
D) Exportar la documentación a un formato compatible con bases de datos SQL.

---

**14.** (Sección 13.4) Aplicás estadística descriptiva del ToolPak a la columna Importe y obtenés: media = $1,285, mediana = $1,050, asimetría = 1.87. ¿Cuál es la conclusión correcta?

A) La distribución es simétrica; la media y la mediana deberían ser iguales; hay un error en los datos.
B) La asimetría positiva indica que hay valores muy altos que tiran la media hacia arriba; para describir el centro de esta distribución conviene reportar la mediana ($1,050).
C) Como la media es mayor que la mediana, la mayoría de los valores están por encima del promedio; el negocio está muy bien.
D) La asimetría de 1.87 indica curtosis alta; los datos no sirven para ningún análisis.

---

**15.** (Sección 13.4) En una salida de regresión del ToolPak, el coeficiente de "Metros²" es 2,340 con un p-valor de 2.1E-55. ¿Cuál es la interpretación correcta?

A) Por cada metro cuadrado adicional, el precio aumenta exactamente $2,340 en todos los casos.
B) Hay una relación causal comprobada: aumentar los metros cuadrados causa el aumento de precio.
C) Por cada metro cuadrado adicional, el precio aumenta en promedio $2,340, manteniendo constantes las demás variables del modelo. El p-valor extremadamente bajo indica que la relación es estadísticamente significativa.
D) El valor 2.1E-55 es un error de Excel; los p-valores siempre están entre 0 y 1.

---

**16.** (Sección 13.4) ¿Cuál es la diferencia entre `DESVEST.M` y `DESVEST.P`?

A) `DESVEST.M` es para datos manuales y `DESVEST.P` para datos provenientes de Python.
B) `DESVEST.M` divide por n−1 (muestral, para inferir sobre una población desde una muestra) y `DESVEST.P` divide por n (poblacional, cuando tenés todos los datos).
C) No hay diferencia: ambas devuelven el mismo valor si n > 30.
D) `DESVEST.M` devuelve la mediana de las desviaciones y `DESVEST.P` el promedio.

---

**17.** (Sección 13.4) Construís una tabla de datos de dos variables para analizar la ganancia total variando Precio y Cantidad. ¿Qué representa la celda superior izquierda del rango (intersección de la fila de precios y la columna de cantidades)?

A) Debe estar vacía para que Excel sepa dónde empieza la tabla.
B) Debe contener una referencia a la celda que calcula la ganancia total (=B4, donde B4 tiene la fórmula de ganancia).
C) Debe contener el promedio de todos los precios y cantidades.
D) Debe contener el texto "Precio \ Cantidad" como etiqueta.

---

**18.** (Sección 13.5) ¿Cuál de los siguientes es uno de los seis principios del dashboard efectivo enunciados en el módulo?

A) Usar al menos tres colores de acento para diferenciar claramente las categorías.
B) Los títulos de los gráficos deben ser descriptivos, nunca declarativos.
C) Todos los gráficos deben tener bordes visibles para separar visualmente cada sección.
D) Un solo foco de color: gris para el contexto y un solo color de acento para lo que requiere atención.

---

**19.** (Sección 13.5) ¿Cuál es la función de los segmentadores en un dashboard de Excel?

A) Dividir el dashboard en secciones visuales independientes.
B) Actuar como botones interactivos que filtran simultáneamente todas las tablas dinámicas a las que están conectados, actualizando todos los gráficos a la vez.
C) Automatizar la exportación del dashboard a PDF cada vez que cambian los datos.
D) Separar los datos fuente de las tablas dinámicas para evitar corrupción del archivo.

---

**20.** (Sección 13.5) ¿Por qué se recomienda usar barras horizontales (en lugar de verticales) para rankings de productos en un dashboard?

A) Porque las barras horizontales son más fáciles de leer cuando las etiquetas (nombres de productos) son largas.
B) Porque Excel solo permite gráficos de barras horizontales en tablas dinámicas.
C) Porque las barras horizontales ocupan menos espacio vertical.
D) Porque las barras verticales no pueden ordenarse de mayor a menor.

---

**21.** (Sección 13.6) En el proyecto integral GreenGrocery, ¿por qué es necesario crear una columna `Verif_Importe` que compare el Importe original con `Cantidad × Precio_Unitario`?

A) Para cumplir con un requisito estético del dashboard.
B) Porque la columna Importe del archivo fuente podría tener errores y no coincidir con el cálculo real. Si hay discrepancias, se debe confiar en `Cantidad × Precio_Unitario` y descartar la columna original.
C) Porque `Cantidad × Precio_Unitario` siempre es más rápido de calcular que leer la columna Importe.
D) Para detectar qué productos tienen el precio más alto.

---

**22.** (Sección 13.6) ¿Cuál de las siguientes es una característica de una buena recomendación de negocio según los criterios del módulo?

A) Ser genérica para aplicar a cualquier empresa, sin necesidad de datos concretos.
B) Mencionar una meta numérica específica, estar respaldada por datos del análisis e indicar quién o qué área debería ejecutarla.
C) Limitarse a describir lo que muestran los gráficos, sin proponer acciones.
D) Usar la mayor cantidad posible de términos técnicos para demostrar dominio del tema.

---

**23.** (Todas las secciones) Un analista recibe un dataset con 50,000 filas de ventas. ¿Cuál es el flujo correcto de trabajo en Excel?

A) Dashboard → Limpieza → Análisis estadístico → Conclusiones.
B) Limpieza (corregir tipos, vacíos, duplicados, texto) → Análisis exploratorio con tablas dinámicas → Análisis estadístico con ToolPak → Dashboard → Conclusiones y recomendaciones.
C) Fórmulas avanzadas → Dashboard → Presentación al gerente.
D) Análisis estadístico → Limpieza → Tablas dinámicas → Dashboard.

---

**24.** (Secciones 13.2 y 13.3) Al limpiar una columna de nombres de clientes, encontrás "María Gómez", "maría gómez", "Maria Gomez" y "María  Gómez" (con doble espacio). ¿Cuál es la secuencia correcta de operaciones para unificarlos?

A) `=MAYUSC(A2)` primero, luego `=ESPACIOS()`.
B) `=ESPACIOS(A2)` primero (elimina espacios dobles), luego `=NOMPROPIO(A2)` (convierte a formato nombre propio) y finalmente reemplazar manualmente "Maria" por "María" si hubiera diferencias de acentuación.
C) `=CONCAT(A2; B2)` para unir las variantes en una sola.
D) Eliminar todas las filas con variantes y conservar solo una versión.

---

**25.** (Secciones 13.1, 13.4 y 13.5) ¿Cuál es la relación entre una tabla dinámica, un gráfico dinámico y un segmentador en un dashboard?

A) Son tres elementos independientes que casualmente se usan en la misma hoja.
B) El segmentador filtra la tabla dinámica → la tabla dinámica recalcula sus valores → el gráfico dinámico (vinculado a la tabla dinámica) se actualiza automáticamente para reflejar los nuevos valores.
C) El gráfico dinámico filtra el segmentador, que a su vez modifica la tabla dinámica.
D) Los tres elementos compiten por los mismos recursos de memoria; solo uno puede estar activo a la vez.

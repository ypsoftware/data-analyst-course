# Respuestas del test — Módulo 0

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md)

*Esto es un test de autoevaluación. Al hacer trampa solo te engañarías a ti mismo ;)*

---

### Sección 0.1 — Instalación y entorno

**1.** Respuesta: **b) No marcaste la casilla *Add Python to PATH* durante la instalación.**

Sin esa casilla, Windows no sabe dónde está el ejecutable `python.exe`. Solución: reinstalar Python y esta vez marcar la casilla, o agregar la ruta manualmente en las variables de entorno. Alternativas incorrectas: Python funciona en Windows 11 sin problemas (a); en Windows el comando es `python`, no `python3` (c); pip se instala junto con Python, no antes (d).

**Sección de referencia:** 0.1.

---

**2.** Respuesta: **b) Para instalar librerías aisladas del sistema y de otros proyectos.**

Un entorno virtual crea una carpeta con su propia instalación de Python y sus propias librerías. Si dos proyectos necesitan versiones distintas de pandas, cada uno tiene su `.venv` sin conflicto. No tiene nada que ver con modo seguro (a), simulación de SO (c) ni reconocimiento de VS Code (d).

**Sección de referencia:** 0.1.

---

### Sección 0.2 — Fundamentos de Python

**3.** Respuesta: **b) 40**

Los índices negativos cuentan desde el final: `-1` es el último (50), `-2` es el penúltimo (40). No hay error porque Python permite índices negativos en listas.

**Sección de referencia:** 0.2 (Listas y tuplas).

---

**4.** Respuesta: **c) `print(producto.categoria)`**

Los diccionarios acceden a sus valores con corchetes, no con notación de punto. La forma correcta sería `producto["categoria"]` (que además no existe como clave, pero el error de sintaxis ocurre antes). Las demás líneas son válidas: (a) accede a una clave existente, (b) agrega una clave nueva, (d) elimina una clave.

**Sección de referencia:** 0.2 (Diccionarios).

---

**5.** Respuesta: **c) `1 4 7`**

`range(inicio, fin, paso)` genera números desde `inicio` (inclusivo) hasta `fin` (exclusivo) con el paso indicado. `range(1, 10, 3)` produce 1, 4, 7. El 10 no se incluye porque es el límite exclusivo. Un error común es pensar que incluye el límite final (b).

**Sección de referencia:** 0.2 (Loops).

---

**6.** Respuesta: **a) `return`**

`return` termina la ejecución de la función y devuelve el valor al código que la llamó. `yield` se usa en generadores (no visto en este módulo). `break` sale de un loop. `pass` es una instrucción nula (no hace nada).

**Sección de referencia:** 0.2 (Funciones).

---

### Sección 0.3 — Primer contacto con pandas

**7.** Respuesta: **c) Muestra estadísticos (media, desviación, cuartiles) de las columnas numéricas.**

`.describe()` devuelve count, mean, std, min, 25%, 50%, 75% y max para cada columna numérica. La opción (a) es `.head()`, la (b) es `.info()`. No genera gráficos (d).

**Sección de referencia:** 0.3.

---

**8.** Respuesta: **b) `.iloc[2]` selecciona por posición numérica; `.loc[2]` selecciona por etiqueta del índice.**

Cuando el índice es la numeración por defecto (0, 1, 2...), ambos coinciden. Pero si cambiás el índice (ej: `df.set_index("producto")`), `.iloc[2]` sigue yendo a la tercera fila, mientras que `.loc[2]` buscaría la etiqueta `2` en el índice — y podría fallar si el índice ahora contiene strings.

**Sección de referencia:** 0.3.

---

**9.** Respuesta: **c) `&`**

En pandas, las condiciones booleanas combinadas usan `&` (AND), `|` (OR) y `~` (NOT). El `and` de Python (a) no funciona sobre Series porque no se puede evaluar una Serie entera como `True`/`False` de una sola vez. Cada condición debe ir entre paréntesis: `df[(cond1) & (cond2)]`.

**Sección de referencia:** 0.3.

---

### Sección 0.4 — Primer contacto con matplotlib

**10.** Respuesta: **c) Histograma**

El histograma agrupa los valores en intervalos (bins) y muestra cuántos datos caen en cada uno. Es la herramienta por excelencia para ver la distribución de una variable numérica. El gráfico de línea (a) es para tendencias, el scatter (b) para relaciones entre dos variables, el de barra (d) para comparar categorías.

**Sección de referencia:** 0.4.

---

**11.** Respuesta: **b) Hace los puntos semitransparentes.**

`alpha` controla la opacidad: `1.0` = completamente opaco, `0.0` = invisible. Un valor como `0.5` es útil cuando hay muchos puntos superpuestos — las zonas más densas se ven más oscuras. El tamaño se controla con `s`, la forma con `marker`.

**Sección de referencia:** 0.4.

---

**12.** Respuesta: **b) `fig.savefig("grafico.png", dpi=150, bbox_inches="tight")`**

`fig.savefig()` es el método correcto de la figura de matplotlib. `dpi=150` da buena resolución para impresión/informe. `bbox_inches="tight"` elimina el espacio en blanco innecesario. Las otras opciones (a, c, d) no existen en matplotlib.

**Sección de referencia:** 0.4.

---

### Sección 0.5 — Fundamentos de SQL

**13.** Respuesta: **b) `FROM → WHERE → SELECT → ORDER BY → LIMIT`**

El motor primero identifica la tabla (`FROM`), luego filtra filas (`WHERE`), después selecciona columnas y calcula expresiones (`SELECT`), luego ordena (`ORDER BY`) y finalmente trunca el resultado (`LIMIT`). Este orden de ejecución explica por qué no podés usar un alias definido en `SELECT` dentro del `WHERE` — porque `WHERE` se ejecuta antes.

**Sección de referencia:** 0.5.

---

**14.** Respuesta: **c) Vincular una columna de una tabla con la clave primaria de otra tabla.**

La clave foránea establece una relación entre tablas. Por ejemplo: `pedidos.cliente_id` referencia `clientes.id`. La opción (a) describe `UNIQUE`, la (b) describe `PRIMARY KEY`. La FK no ordena datos (d).

**Sección de referencia:** 0.5.

---

**15.** Respuesta: **b) Los 3 pedidos más caros, siempre que superen los 100.**

La consulta primero filtra pedidos con monto > 100 (`WHERE`), luego los ordena de mayor a menor (`ORDER BY monto DESC`), y finalmente se queda con los primeros 3 (`LIMIT 3`). La opción (a) invierte el orden (ASC en vez de DESC). La opción (d) ordena por fecha, no por monto.

**Sección de referencia:** 0.5.

---

**16.** Respuesta: **a) Busca clientes cuya ciudad termine exactamente en "ción".**

`LIKE '%ción'` significa: cualquier secuencia de caracteres (`%`) seguida de "ción" al final. El `%` es el comodín que representa cero, uno o varios caracteres. Para buscar al principio sería `'ción%'`, para contener sería `'%ción%'`.

**Sección de referencia:** 0.5 (aunque `LIKE` se menciona brevemente; esta pregunta verifica comprensión lectora de código SQL).

---

### Sección 0.6 — Checkpoint integrador

**17.** Respuesta: **b) La cuenta promedio por día de la semana.**

`.groupby("day")` agrupa las filas por día; `["total_bill"].mean()` calcula el promedio de la columna `total_bill` dentro de cada grupo. La opción (a) sería `.sum()`, no `.mean()`.

**Sección de referencia:** 0.6.

---

**18.** Respuesta: **b) `WHERE` filtra filas; `HAVING` filtra grupos después de la agregación.**

`WHERE` se aplica antes de `GROUP BY` y filtra filas individuales. `HAVING` se aplica después de `GROUP BY` y filtra grupos basándose en el resultado de funciones de agregación como `SUM()` o `COUNT()`. En esta consulta, no podrías usar `WHERE total_gastado > 500` porque `total_gastado` no existe hasta que se ejecuta `GROUP BY`.

**Sección de referencia:** 0.5 y 0.6.

---

### Preguntas de integración

**19.** Respuesta: **c) `df["columna"].hist()` o `plt.hist(df["columna"])`**

Ambas son válidas. `df["columna"].hist()` usa el método de pandas (que internamente llama a matplotlib). `plt.hist()` es la función directa de matplotlib. La opción (a) intenta graficar barras con datos sin categorías definidas, (b) no existe, (d) usa `value_counts()` que cuenta frecuencias de valores únicos, no hace un histograma.

**Sección de referencia:** 0.3 y 0.4.

---

**20.** Respuesta: **c) `df.info()` muestra estadísticos como media y desviación.**

Esta es la afirmación **falsa**. `df.info()` muestra tipos de datos, cantidad de no-nulos y uso de memoria — **no** muestra estadísticos. El método que sí muestra media, desviación y cuartiles es `df.describe()`. Todas las demás afirmaciones son verdaderas.

**Sección de referencia:** 0.3.

---

## Resultado

| Correctas | Diagnóstico |
|---|---|
| 18–20 | Listo para el Módulo 1. Excelente base. |
| 14–17 | Buen nivel. Repasá las secciones de las preguntas falladas antes de avanzar. |
| 10–13 | Base frágil. Volvé a las secciones donde fallaste y rehacé los ejercicios de verificación. |
| 0–9 | Necesitás repasar el módulo completo. No avances al Módulo 1 todavía. |

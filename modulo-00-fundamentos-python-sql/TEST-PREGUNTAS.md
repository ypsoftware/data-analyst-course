# Test de autoevaluación — Módulo 0

> ⬅ [Volver al checkpoint](06-checkpoint.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

*Esto es un test de autoevaluación. Al hacer trampa solo te engañarías a ti mismo ;)*

---

Resolvé estas 20 preguntas sin mirar las respuestas. Al final, contrastá con `TEST-RESPUESTAS.md`. Si fallás una, volvé a la sección indicada antes de avanzar al Módulo 1.

---

### Sección 0.1 — Instalación y entorno

**1.** Acabás de instalar Python en Windows. Abrís la terminal y escribís `python --version`, pero el sistema responde `'python' is not recognized`. ¿Cuál es la causa más probable?

- a) El instalador de Python no funciona en Windows 11.
- b) No marcaste la casilla *Add Python to PATH* durante la instalación.
- c) Python solo funciona con `python3` en Windows.
- d) Hay que instalar pip antes de poder usar Python.

---

**2.** ¿Para qué sirve un entorno virtual (`.venv`)?

- a) Para ejecutar Python en modo seguro sin acceso a internet.
- b) Para instalar librerías aisladas del sistema y de otros proyectos.
- c) Para simular un sistema operativo distinto dentro de tu máquina.
- d) Para que VS Code reconozca automáticamente los archivos `.py`.

---

### Sección 0.2 — Fundamentos de Python

**3.** ¿Qué imprime este código?

```python
valores = [10, 20, 30, 40, 50]
print(valores[-2])
```

- a) 30
- b) 40
- c) 50
- d) Error: índice negativo no válido

---

**4.** Tenés este diccionario: `producto = {"nombre": "laptop", "precio": 1200, "stock": 5}`. ¿Qué línea **falla**?

- a) `print(producto["precio"])`
- b) `producto["color"] = "gris"`
- c) `print(producto.categoria)`
- d) `del producto["stock"]`

---

**5.** ¿Qué imprime este código?

```python
for i in range(1, 10, 3):
    print(i, end=" ")
```

- a) `1 3 5 7 9`
- b) `1 4 7 10`
- c) `1 4 7`
- d) `1 3 6 9`

---

**6.** ¿Qué palabra reservada le indica a una función que devuelva un valor al código que la llamó?

- a) `return`
- b) `yield`
- c) `break`
- d) `pass`

---

### Sección 0.3 — Primer contacto con pandas

**7.** Cargaste un CSV con `df = pd.read_csv("ventas.csv")`. ¿Qué hace `df.describe()`?

- a) Muestra las primeras 5 filas del DataFrame.
- b) Muestra el tipo de dato y cantidad de no-nulos de cada columna.
- c) Muestra estadísticos (media, desviación, cuartiles) de las columnas numéricas.
- d) Muestra un gráfico de barras de cada columna.

---

**8.** ¿Cuál es la diferencia entre `df.iloc[2]` y `df.loc[2]`?

- a) Ninguna, son idénticos.
- b) `.iloc[2]` selecciona por posición numérica; `.loc[2]` selecciona por etiqueta del índice.
- c) `.iloc[2]` devuelve una fila; `.loc[2]` devuelve una columna.
- d) `.iloc[2]` es para columnas categóricas; `.loc[2]` para numéricas.

---

**9.** ¿Qué operador lógico usás en pandas para combinar dos condiciones de filtrado (ej: `region == "Norte"` **y** `cantidad > 10`)?

- a) `and`
- b) `&&`
- c) `&`
- d) `AND`

---

### Sección 0.4 — Primer contacto con matplotlib

**10.** ¿Cuál es el gráfico correcto para mostrar la distribución de una variable numérica como la edad de clientes?

- a) Gráfico de línea
- b) Gráfico de dispersión (scatter)
- c) Histograma
- d) Gráfico de barra

---

**11.** ¿Qué hace el parámetro `alpha=0.5` en `ax.scatter(x, y, alpha=0.5)`?

- a) Define el tamaño de los puntos.
- b) Hace los puntos semitransparentes.
- c) Establece la forma de los marcadores.
- d) Aplica un filtro de suavizado a los datos.

---

**12.** Querés guardar un gráfico como imagen de alta resolución para un informe. ¿Qué línea es correcta?

- a) `plt.export("grafico.png", size=150)`
- b) `fig.savefig("grafico.png", dpi=150, bbox_inches="tight")`
- c) `ax.download("grafico.png", quality=150)`
- d) `plt.to_image("grafico.png", dpi=150)`

---

### Sección 0.5 — Fundamentos de SQL

**13.** ¿Cuál es el orden en que el motor SQL **ejecuta** una consulta?

- a) `SELECT → FROM → WHERE → ORDER BY → LIMIT`
- b) `FROM → WHERE → SELECT → ORDER BY → LIMIT`
- c) `WHERE → FROM → SELECT → LIMIT → ORDER BY`
- d) `FROM → SELECT → ORDER BY → WHERE → LIMIT`

---

**14.** ¿Cuál es la función de una clave foránea (FOREIGN KEY)?

- a) Garantizar que no haya valores duplicados en una columna.
- b) Identificar de forma única cada fila de una tabla.
- c) Vincular una columna de una tabla con la clave primaria de otra tabla.
- d) Ordenar automáticamente los registros alfabéticamente.

---

**15.** Escribiste esta consulta en SQLite. ¿Qué devuelve?

```sql
SELECT producto, monto
FROM pedidos
WHERE monto > 100
ORDER BY monto DESC
LIMIT 3;
```

- a) Los 3 productos más baratos que cuestan más de 100.
- b) Los 3 pedidos más caros, siempre que superen los 100.
- c) Los primeros 3 pedidos de la tabla, sin importar el monto.
- d) Todos los pedidos de más de 100, ordenados por fecha.

---

**16.** ¿Qué hace el símbolo `%` en esta consulta?

```sql
SELECT nombre FROM clientes WHERE ciudad LIKE '%ción';
```

- a) Busca clientes cuya ciudad termine exactamente en "ción".
- b) Busca clientes cuya ciudad **contenga** "ción".
- c) Busca clientes cuyo nombre empiece con "ción".
- d) Devuelve un error de sintaxis.

---

### Sección 0.6 — Checkpoint integrador

**17.** En la práctica de checkpoint, usaste `pd.DataFrame(df.groupby("day")["total_bill"].mean())`. ¿Qué calcula esto?

- a) La cuenta total facturada cada día.
- b) La cuenta promedio por día de la semana.
- c) La cantidad de clientes atendidos por día.
- d) El día con la cuenta más alta.

---

**18.** Escribiste esta consulta en el checkpoint de SQL:

```sql
SELECT c.nombre, COUNT(p.id) as total_pedidos, SUM(p.monto) as total_gastado
FROM clientes c
INNER JOIN pedidos p ON c.id = p.cliente_id
GROUP BY c.id
HAVING total_gastado > 500
ORDER BY total_gastado DESC;
```

¿Cuál es la diferencia entre `WHERE` y `HAVING` en esta consulta?

- a) No hay diferencia, son intercambiables.
- b) `WHERE` filtra filas; `HAVING` filtra grupos después de la agregación.
- c) `WHERE` es estándar; `HAVING` es exclusivo de SQLite.
- d) `WHERE` va antes de `GROUP BY`; `HAVING` va después de `ORDER BY`.

---

### Preguntas de integración

**19.** Acabás de leer un CSV con pandas y querés hacer un histograma de una columna. ¿Cuál es la secuencia correcta?

- a) `plt.bar(df["columna"])`
- b) `df["columna"].describe("histogram")`
- c) `df["columna"].hist()` o `plt.hist(df["columna"])`
- d) `df["columna"].value_counts().plot.hist()`

---

**20.** ¿Cuál de estas afirmaciones sobre pandas y SQL es **falsa**?

- a) `pd.read_csv()` lee un archivo CSV y devuelve un DataFrame.
- b) `pd.read_sql_query()` ejecuta una consulta SQL y devuelve un DataFrame.
- c) `df.info()` muestra estadísticos como media y desviación.
- d) `.head()` muestra las primeras filas de un DataFrame o el resultado de una consulta SQL.

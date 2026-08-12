# 0.5: Fundamentos de SQL y SQLite

**Concepto:** entender qué es una base de datos relacional, crear tablas, insertar datos, y escribir consultas `SELECT` con `WHERE`, `ORDER BY` y `LIMIT`. También vas a aprender a ejecutar SQL desde Python y a cargar resultados directamente en un DataFrame de pandas.

> ⬅ [Anterior: 0.4 Matplotlib](04-matplotlib.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.6 Checkpoint](06-checkpoint.md)

---

## ¿Qué es SQL y por qué importa?

SQL (*Structured Query Language*, Lenguaje de Consulta Estructurado) es el idioma universal de las bases de datos relacionales. Nació en los años 70 en IBM, se estandarizó en 1986, y hoy lo hablan MySQL, PostgreSQL, Oracle, SQL Server y SQLite. Si sabés SQL, podés trabajar con cualquiera de ellas con ajustes mínimos.

Como analista de datos, SQL es tu segunda herramienta más importante después de pandas. La mayoría de los datos del mundo real viven en bases de datos, no en archivos CSV. Para extraerlos, necesitás SQL.

SQL es un lenguaje **declarativo**: vos decís *qué* querés obtener, no *cómo* obtenerlo. El motor de la base de datos decide la estrategia más eficiente. Esto lo hace distinto a Python, donde controlás cada paso del proceso.

---

## Conceptos fundamentales de bases de datos relacionales

Antes de escribir una sola línea de SQL, necesitás tener claros estos términos:

| Concepto | Significado | Ejemplo cotidiano |
|---|---|---|
| **Base de datos** | Conjunto de tablas relacionadas, guardadas en un archivo o servidor | `negocio.db` |
| **Tabla** | Datos organizados en filas (registros) y columnas (atributos) | Una hoja de Excel |
| **Fila / Registro** | Un elemento individual de la tabla | Un cliente: María Gómez |
| **Columna / Campo** | Una característica o atributo de cada registro | La edad del cliente |
| **Clave primaria (PK)** | Columna que identifica cada fila de forma única | `id` en la tabla `clientes` |
| **Clave foránea (FK)** | Columna que referencia la PK de otra tabla, creando una relación | `cliente_id` en `pedidos` apunta a `id` en `clientes` |
| **Índice** | Estructura auxiliar que acelera las búsquedas sobre una columna | El índice alfabético de un libro |
| **Normalización** | Principio de diseño: cada dato se guarda una sola vez, en el lugar que le corresponde | Los datos del cliente están en `clientes`, no repetidos en cada pedido |

### ¿Por qué separar los datos en varias tablas?

Imaginá que tenés 10.000 pedidos de 50 clientes. Si guardaras todo en una sola tabla, repetirías el nombre, email y dirección del cliente en cada uno de sus pedidos. Eso ocupa espacio, pero peor aún: si un cliente cambia su teléfono, tenés que actualizarlo en cientos de filas. Si te olvidás de una, los datos quedan inconsistentes.

La solución es **normalizar**: guardás los datos del cliente en una tabla (`clientes`) y en la tabla de pedidos (`pedidos`) solo ponés el `id` del cliente. Para saber a qué cliente pertenece un pedido, unís las tablas con un `JOIN`. Modificar el teléfono del cliente ahora es cambiar **un solo valor** en **una sola fila**.

---

## ¿Qué es SQLite?

SQLite es un motor de base de datos relacional que guarda toda la base en **un solo archivo** con extensión `.db` o `.sqlite`. No necesita servidor, no necesita instalación, no necesita configuración. Viene incluido en Python (módulo `sqlite3`) y en los sistemas operativos modernos.

**Ventajas para aprender y para proyectos chicos/medianos:**
- Cero configuración: creás un archivo y ya tenés una base de datos.
- Portable: copiás el archivo `.db` a otra computadora y funciona igual.
- Rápido para lecturas: ideal para análisis.

**Limitaciones frente a PostgreSQL o MySQL:**
- No soporta múltiples usuarios concurrentes escribiendo (un solo escritor a la vez).
- No tiene tipos de datos estrictos (una columna `INTEGER` puede contener texto).
- No soporta `RIGHT JOIN` ni `FULL OUTER JOIN`.

Para el 90% del trabajo de un analista —consultar, filtrar, agrupar, unir tablas— SQLite es perfecto. En el Módulo 10 vas a profundizar en bases de datos más potentes.

---

## Instalar DB Browser for SQLite (opcional pero recomendado)

DB Browser for SQLite es una interfaz visual gratuita que te permite ver tablas, explorar datos, ejecutar consultas y diseñar esquemas sin escribir código. Es especialmente útil cuando estás aprendiendo porque podés ver inmediatamente el resultado de tus consultas y explorar la estructura de la base visualmente.

1. Descargalo de [sqlitebrowser.org](https://sqlitebrowser.org).
2. Instalalo normalmente.

Lo vas a usar en esta sección para verificar que la base se creó correctamente y para probar consultas interactivamente antes de pasarlas a Python.

---

## Crear una base de datos de ejemplo

Vamos a crear una base con dos tablas: `clientes` y `pedidos`. Cada cliente puede tener varios pedidos (relación uno a muchos). Ejecutá este script **una sola vez**:

```python
import sqlite3

# Conectarse. Si el archivo no existe, SQLite lo crea automáticamente.
conn = sqlite3.connect("negocio.db")
cursor = conn.cursor()

# Crear tabla clientes
cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        ciudad TEXT NOT NULL,
        antiguedad INTEGER
    )
""")

# Crear tabla pedidos
cursor.execute("""
    CREATE TABLE IF NOT EXISTS pedidos (
        id INTEGER PRIMARY KEY,
        cliente_id INTEGER,
        producto TEXT NOT NULL,
        monto REAL NOT NULL,
        fecha TEXT NOT NULL,
        FOREIGN KEY (cliente_id) REFERENCES clientes(id)
    )
""")

# Insertar datos en clientes
clientes = [
    (1, "María Gómez",     "Asunción",          3),
    (2, "Carlos López",    "Ciudad del Este",   5),
    (3, "Ana Martínez",    "Asunción",          1),
    (4, "Pedro Ramírez",   "Encarnación",       7),
    (5, "Laura Díaz",      "Asunción",          2),
]
cursor.executemany(
    "INSERT INTO clientes VALUES (?, ?, ?, ?)", clientes
)

# Insertar datos en pedidos
pedidos = [
    (1,  1, "laptop",  1200.00, "2025-01-15"),
    (2,  1, "mouse",   25.00,   "2025-01-16"),
    (3,  2, "teclado", 45.00,   "2025-02-01"),
    (4,  3, "monitor", 300.00,  "2025-02-10"),
    (5,  2, "laptop",  1150.00, "2025-02-20"),
    (6,  4, "mouse",   22.00,   "2025-03-05"),
    (7,  5, "teclado", 48.00,   "2025-03-10"),
    (8,  3, "laptop",  1300.00, "2025-03-15"),
    (9,  1, "monitor", 310.00,  "2025-03-20"),
    (10, 2, "mouse",   30.00,   "2025-04-01"),
]
cursor.executemany(
    "INSERT INTO pedidos VALUES (?, ?, ?, ?, ?)", pedidos
)

# Guardar los cambios permanentemente
conn.commit()
conn.close()
print("Base de datos creada: negocio.db")
```

### ¿Qué hace cada línea?

- `sqlite3.connect("negocio.db")`: abre una conexión al archivo. Si no existe, lo crea.
- `conn.cursor()`: crea un cursor, el objeto que ejecuta las instrucciones SQL y recorre los resultados.
- `CREATE TABLE IF NOT EXISTS`: define la estructura de una tabla (columnas y tipos). El `IF NOT EXISTS` evita errores si la tabla ya existe.
- `PRIMARY KEY`: garantiza que cada fila tenga un `id` único.
- `NOT NULL`: la columna no acepta valores vacíos.
- `FOREIGN KEY (... ) REFERENCES ...`: establece que `cliente_id` en `pedidos` debe corresponder a un `id` que exista en `clientes`. Esto se llama **integridad referencial**.
- `INSERT INTO tabla VALUES (?, ?, ...)`: inserta una fila. Los `?` son **placeholders**: Python los reemplaza por los valores de forma segura.
- `executemany()`: ejecuta la misma instrucción para cada tupla en la lista. Mucho más rápido que insertar una por una.
- `conn.commit()`: guarda los cambios. Sin commit, los datos se pierden al cerrar la conexión.
- `conn.close()`: cierra la conexión. Buen hábito, aunque Python la cierra automáticamente al terminar el script.

> **¿Por qué placeholders `?` en vez de concatenar strings?** Por seguridad. Si construís una consulta concatenando strings (`f"INSERT INTO clientes VALUES ({id}, '{nombre}')"`), un atacante puede inyectar código SQL malicioso a través del valor de `nombre`. Los placeholders envían los valores por separado, haciendo imposible la inyección. **Nunca concatenes strings para armar consultas.**

En este ejemplo usamos SQL estándar. Como usamos SQLite —que es más flexible con los tipos de datos— la columna `fecha` la definimos como `TEXT`. En un sistema de producción usarías `DATE`.

---

## `SELECT`: la consulta fundamental

`SELECT` recupera datos de una o más tablas. Es la instrucción que más vas a escribir.

### Sintaxis básica

```sql
SELECT columna1, columna2
FROM tabla
WHERE condicion
ORDER BY columna ASC|DESC
LIMIT n;
```

**Importante:** las cláusulas se escriben en este orden, pero el motor las **ejecuta** en otro orden. Esto lo vas a entender mejor en un rato.

### Seleccionar columnas

```sql
-- Todas las columnas (evitalo en producción, usalo solo para explorar)
SELECT * FROM clientes;

-- Solo algunas columnas
SELECT nombre, ciudad FROM clientes;
```

En Python:

```python
import sqlite3

conn = sqlite3.connect("negocio.db")
cursor = conn.cursor()

cursor.execute("SELECT nombre, ciudad FROM clientes")
resultados = cursor.fetchall()
for fila in resultados:
    print(f"{fila[0]} vive en {fila[1]}")

conn.close()

# María Gómez vive en Asunción
# Carlos López vive en Ciudad del Este
# Ana Martínez vive en Asunción
# Pedro Ramírez vive en Encarnación
# Laura Díaz vive en Asunción
```

`fetchall()` devuelve todos los resultados como una lista de tuplas. Si la consulta devuelve millones de filas, usá `fetchmany(n)` para traerlas de a bloques.

---

## `WHERE`: filtrar filas

`WHERE` se ejecuta antes que `SELECT` (en el orden lógico de ejecución) y descarta las filas que no cumplen la condición.

```sql
-- Clientes de Asunción
SELECT nombre FROM clientes WHERE ciudad = 'Asunción';

-- Pedidos con monto mayor a 500
SELECT * FROM pedidos WHERE monto > 500;

-- Pedidos en un rango de fechas
SELECT * FROM pedidos
WHERE fecha >= '2025-02-01' AND fecha < '2025-03-01';
```

### Operadores en WHERE

| Operador | Significado | Ejemplo |
|---|---|---|
| `=` | Igual a | `ciudad = 'Asunción'` |
| `<>` o `!=` | Distinto de | `ciudad <> 'Asunción'` |
| `>` | Mayor que | `monto > 500` |
| `<` | Menor que | `antiguedad < 3` |
| `>=` | Mayor o igual | `monto >= 1000` |
| `<=` | Menor o igual | `antiguedad <= 5` |
| `BETWEEN` | En un rango (inclusivo) | `monto BETWEEN 100 AND 500` |
| `IN (...)` | Coincide con algún valor de una lista | `ciudad IN ('Asunción', 'Encarnación')` |
| `LIKE` | Coincide con un patrón de texto | `nombre LIKE 'M%'` (nombres que empiezan con M) |
| `IS NULL` | Es nulo | `email IS NULL` |
| `IS NOT NULL` | No es nulo | `email IS NOT NULL` |

### Combinar condiciones con AND, OR, NOT

```sql
-- Clientes de Asunción con antigüedad mayor a 2 años
SELECT * FROM clientes
WHERE ciudad = 'Asunción' AND antiguedad > 2;

-- Productos laptop o monitor
SELECT * FROM pedidos
WHERE producto = 'laptop' OR producto = 'monitor';

-- Lo mismo, más limpio con IN
SELECT * FROM pedidos
WHERE producto IN ('laptop', 'monitor');

-- Negación
SELECT * FROM clientes
WHERE NOT ciudad = 'Asunción';
```

### El patrón LIKE

`LIKE` busca texto que coincida con un patrón. Usa dos comodines:
- `%` representa cualquier secuencia de caracteres (incluyendo vacía).
- `_` representa exactamente un carácter.

```sql
-- Nombres que empiezan con M
SELECT * FROM clientes WHERE nombre LIKE 'M%';   -- María Gómez

-- Nombres que contienen 'ar' en cualquier posición
SELECT * FROM clientes WHERE nombre LIKE '%ar%'; -- María Gómez, Carlos López

-- Nombres de exactamente 4 letras que terminan en 'a'
SELECT * FROM clientes WHERE nombre LIKE '___a';  -- (tres guiones bajos + a)
```

---

## `ORDER BY`: ordenar resultados

```sql
-- Clientes del más antiguo al más nuevo
SELECT nombre, antiguedad FROM clientes ORDER BY antiguedad DESC;

-- Pedidos del más barato al más caro
SELECT producto, monto FROM pedidos ORDER BY monto ASC;

-- Ordenar por múltiples columnas
SELECT * FROM pedidos ORDER BY producto ASC, monto DESC;
```

- `ASC` (ascending): ascendente. Es el valor por defecto, podés omitirlo.
- `DESC` (descending): descendente.

En el último ejemplo: primero ordena alfabéticamente por producto, y dentro de cada producto, ordena por monto de mayor a menor.

---

## `LIMIT`: restringir la cantidad de filas

```sql
-- Los 3 pedidos más caros
SELECT * FROM pedidos ORDER BY monto DESC LIMIT 3;

-- Saltear los primeros 2 y devolver los siguientes 5
SELECT * FROM clientes ORDER BY id LIMIT 5 OFFSET 2;
```

`LIMIT` sin `ORDER BY` devuelve filas en orden impredecible. Siempre usalo con `ORDER BY` si esperás un resultado específico.

---

## El orden de ejecución de una consulta

Vos escribís la consulta en este orden:

```sql
SELECT columna FROM tabla WHERE condicion ORDER BY columna LIMIT n;
```

Pero el motor la **ejecuta** en este orden lógico:

```
FROM → WHERE → SELECT → ORDER BY → LIMIT
```

1. **FROM:** identifica la(s) tabla(s) fuente.
2. **WHERE:** filtra las filas según las condiciones.
3. **SELECT:** elige las columnas pedidas y calcula expresiones (como `monto * 1.1`).
4. **ORDER BY:** ordena el conjunto de resultados.
5. **LIMIT:** trunca a las primeras N filas.

**¿Por qué importa esto?** Porque explica una restricción importante: no podés usar un alias definido en `SELECT` dentro del `WHERE`. Cuando el motor ejecuta `WHERE`, el alias todavía no fue creado.

```sql
-- Esto FUNCIONA:
SELECT producto, monto * 1.1 AS monto_con_iva
FROM pedidos
WHERE monto > 500;

-- Esto NO FUNCIONA (monto_con_iva no existe todavía en WHERE):
SELECT producto, monto * 1.1 AS monto_con_iva
FROM pedidos
WHERE monto_con_iva > 500;
```

---

## Consultar múltiples tablas con `JOIN`

Hasta ahora consultamos una tabla por vez. Pero la gracia de una base relacional es justamente combinar datos de varias tablas. Para eso existe `JOIN`.

### `INNER JOIN`: solo las filas que coinciden

```sql
SELECT c.nombre, p.producto, p.monto
FROM clientes c
INNER JOIN pedidos p ON c.id = p.cliente_id;
```

Esto devuelve todas las combinaciones donde `c.id = p.cliente_id`. Los clientes sin pedidos **no** aparecen. Los pedidos sin cliente válido (no deberían existir si respetaste la FK) tampoco.

**¿Qué son `c` y `p`?** Son **alias** de tabla. `clientes c` le da a la tabla `clientes` el nombre corto `c`. Esto hace la consulta más legible y evita escribir `clientes.nombre` cada vez.

### `LEFT JOIN`: todas las filas de la izquierda

```sql
-- Todos los clientes, incluso los que no tienen pedidos
SELECT c.nombre, p.producto, p.monto
FROM clientes c
LEFT JOIN pedidos p ON c.id = p.cliente_id;
```

Para clientes sin pedidos, las columnas de `pedidos` aparecen como `NULL`.

### Ejemplo: JOIN con agregación

```sql
-- Cuánto gastó cada cliente
SELECT
    c.nombre,
    COUNT(p.id) AS cantidad_pedidos,
    SUM(p.monto) AS total_gastado
FROM clientes c
INNER JOIN pedidos p ON c.id = p.cliente_id
GROUP BY c.id, c.nombre
ORDER BY total_gastado DESC;
```

En Python:

```python
import sqlite3

conn = sqlite3.connect("negocio.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT
        c.nombre,
        COUNT(p.id) AS cantidad_pedidos,
        SUM(p.monto) AS total_gastado
    FROM clientes c
    INNER JOIN pedidos p ON c.id = p.cliente_id
    GROUP BY c.id, c.nombre
    ORDER BY total_gastado DESC
""")

for fila in cursor.fetchall():
    print(f"{fila[0]}: {fila[1]} pedidos, ${fila[2]:.2f} total")

conn.close()

# María Gómez: 3 pedidos, $1535.00 total
# Ana Martínez: 2 pedidos, $1600.00 total
# Carlos López: 3 pedidos, $1225.00 total
# Pedro Ramírez: 1 pedidos, $22.00 total
# Laura Díaz: 1 pedidos, $48.00 total
```

---

## Funciones de agregación

Las funciones de agregación colapsan muchas filas en un solo valor resumen:

| Función | Qué hace | Ejemplo |
|---|---|---|
| `COUNT(*)` | Cuenta filas | `SELECT COUNT(*) FROM pedidos` |
| `COUNT(columna)` | Cuenta valores no nulos en la columna | `SELECT COUNT(email) FROM clientes` |
| `SUM(columna)` | Suma valores | `SELECT SUM(monto) FROM pedidos` |
| `AVG(columna)` | Promedio | `SELECT AVG(monto) FROM pedidos` |
| `MIN(columna)` | Valor mínimo | `SELECT MIN(monto) FROM pedidos` |
| `MAX(columna)` | Valor máximo | `SELECT MAX(monto) FROM pedidos` |

Todas las funciones de agregación **ignoran NULLs** excepto `COUNT(*)`.

### `GROUP BY`: agrupar antes de agregar

```sql
-- Ventas totales por producto
SELECT producto, SUM(monto) AS venta_total
FROM pedidos
GROUP BY producto;

-- Cantidad de pedidos y monto promedio por cliente
SELECT cliente_id, COUNT(*) AS pedidos, AVG(monto) AS ticket_promedio
FROM pedidos
GROUP BY cliente_id;
```

### `HAVING`: filtrar después de agrupar

`HAVING` es a `GROUP BY` lo que `WHERE` es a `FROM`: un filtro. La diferencia es que `WHERE` filtra filas **antes** de agrupar, y `HAVING` filtra grupos **después** de agrupar.

```sql
-- Solo mostrar clientes que gastaron más de $1000 en total
SELECT
    c.nombre,
    SUM(p.monto) AS total_gastado
FROM clientes c
INNER JOIN pedidos p ON c.id = p.cliente_id
GROUP BY c.id, c.nombre
HAVING SUM(p.monto) > 1000
ORDER BY total_gastado DESC;
```

**Regla:** si el filtro involucra columnas crudas de la tabla, usá `WHERE`. Si involucra el resultado de una agregación (`SUM`, `COUNT`, `AVG`), usá `HAVING`.

---

## `CASE WHEN`: lógica condicional en SQL

`CASE WHEN` es el equivalente al `if`/`elif`/`else` de Python, pero dentro de una consulta SQL:

```sql
SELECT
    producto,
    monto,
    CASE
        WHEN monto > 1000 THEN 'Grande'
        WHEN monto > 100  THEN 'Mediano'
        ELSE 'Chico'
    END AS categoria
FROM pedidos
ORDER BY monto DESC;
```

Muy útil para clasificar datos directamente en la consulta, sin necesidad de procesarlos después en pandas.

---

## Subconsultas

Una subconsulta es una consulta dentro de otra. Se encierra entre paréntesis y puede aparecer en `WHERE`, `FROM` o `SELECT`.

### Subconsulta en WHERE

```sql
-- Productos con precio mayor al promedio
SELECT producto, monto
FROM pedidos
WHERE monto > (SELECT AVG(monto) FROM pedidos);
```

### Subconsulta en FROM

```sql
-- Usar una consulta como si fuera una tabla temporal
SELECT producto, SUM(ventas) AS total
FROM (
    SELECT producto, monto AS ventas
    FROM pedidos
    WHERE fecha >= '2025-02-01'
) AS ventas_recientes
GROUP BY producto;
```

---

## SQLite desde pandas: `read_sql_query`

pandas puede ejecutar consultas SQL y devolver el resultado directamente como DataFrame. Esto es extremadamente útil: escribís la consulta en SQL (que es más expresivo para filtrar y unir) y manipulás el resultado en pandas (que es más flexible para analizar y visualizar).

```python
import pandas as pd
import sqlite3

conn = sqlite3.connect("negocio.db")

df = pd.read_sql_query("""
    SELECT
        producto,
        COUNT(*) AS cantidad_pedidos,
        SUM(monto) AS venta_total,
        AVG(monto) AS venta_promedio
    FROM pedidos
    GROUP BY producto
    ORDER BY venta_total DESC
""", conn)

print(df)
conn.close()

#   producto  cantidad_pedidos  venta_total  venta_promedio
# 0   laptop                 3       3650.0     1216.666667
# 1  monitor                 2        610.0      305.000000
# 2  teclado                 2         93.0       46.500000
# 3    mouse                 3         77.0       25.666667
```

### Ejemplo: análisis completo con SQL + pandas + matplotlib

```python
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

conn = sqlite3.connect("negocio.db")

# 1. Ventas mensuales: consulta SQL
df_mensual = pd.read_sql_query("""
    SELECT
        SUBSTR(fecha, 1, 7) AS mes,
        SUM(monto) AS venta_total
    FROM pedidos
    GROUP BY mes
    ORDER BY mes
""", conn)

# 2. Ranking de clientes
df_clientes = pd.read_sql_query("""
    SELECT
        c.nombre,
        COUNT(p.id) AS pedidos,
        SUM(p.monto) AS total_gastado
    FROM clientes c
    INNER JOIN pedidos p ON c.id = p.cliente_id
    GROUP BY c.id, c.nombre
    ORDER BY total_gastado DESC
""", conn)

conn.close()

# 3. Visualizar
print("=== Ventas mensuales ===")
print(df_mensual)
print()

print("=== Top clientes ===")
print(df_clientes)
print()

# Gráfico de ventas mensuales
fig, ax = plt.subplots()
ax.bar(df_mensual["mes"], df_mensual["venta_total"], color="steelblue")
ax.set_title("Ventas mensuales")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas ($)")
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.show()

# === Ventas mensuales ===
#       mes  venta_total
# 0  2025-01       1225.0
# 1  2025-02       1495.0
# 2  2025-03       1680.0
# 3  2025-04         30.0
#
# === Top clientes ===
#           nombre  pedidos  total_gastado
# 0     Ana Martínez        2         1600.0
# 1    María Gómez        3         1535.0
# 2   Carlos López        3         1225.0
# 3      Laura Díaz        1           48.0
# 4  Pedro Ramírez        1           22.0
```

---

## Consultas útiles para inspeccionar la base

```sql
-- Listar todas las tablas
SELECT name FROM sqlite_master WHERE type='table';

-- Ver la estructura de una tabla
PRAGMA table_info(clientes);

-- Ver los índices de una tabla
PRAGMA index_list(pedidos);
```

---

## Verificación

Creá un archivo `prueba_sql.py` que:

1. Se conecte a `negocio.db`.
2. Muestre todos los clientes de Asunción (`WHERE ciudad = 'Asunción'`).
3. Muestre los 5 pedidos más caros (`ORDER BY monto DESC LIMIT 5`).
4. Muestre cuántos pedidos hizo cada cliente y el monto total gastado (`JOIN` + `GROUP BY`).
5. Use `pd.read_sql_query()` para cargar los pedidos del producto "laptop" en un DataFrame y mostrar las columnas `producto`, `monto`, `fecha`.

Si las consultas devuelven resultados coherentes, **pasá a la sección 0.6**.

---

⬅ [Anterior: 0.4 Matplotlib](04-matplotlib.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.6 Checkpoint](06-checkpoint.md)

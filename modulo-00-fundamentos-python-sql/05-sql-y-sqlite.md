# 0.5: Fundamentos de SQL y SQLite

**Concepto:** instalar SQLite, crear una base de datos con tablas relacionadas, y escribir consultas `SELECT` con `WHERE`, `ORDER BY` y `LIMIT`.

> ⬅ [Anterior: 0.4 Matplotlib](04-matplotlib.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.6 Checkpoint](06-checkpoint.md)

---

## ¿Qué es SQLite?

SQLite es un motor de base de datos relacional que guarda toda la base en **un solo archivo**. No necesita servidor, no necesita configuración. Viene incluido con Python (módulo `sqlite3`). Es perfecto para aprender y para proyectos chicos/medianos.

### Instalar DB Browser for SQLite (opcional)

Esta herramienta te permite ver y editar la base visualmente, sin escribir código. Ayuda mucho cuando estás aprendiendo.

1. Descargalo de [sqlitebrowser.org](https://sqlitebrowser.org).
2. Instalalo normalmente.

No es obligatorio — podés hacer todo desde Python. Pero ver las tablas, los datos y las relaciones visualmente acelera el aprendizaje.

---

## Conceptos básicos de bases de datos relacionales

Antes de escribir SQL, entendé estas cuatro ideas:

| Concepto | Significado | Ejemplo |
|---|---|---|
| **Base de datos** | Archivo que contiene tablas | `negocio.db` |
| **Tabla** | Datos organizados en filas y columnas | `clientes`, `pedidos` |
| **Fila (registro)** | Un elemento individual | Un cliente: María Gómez |
| **Columna (campo)** | Un atributo | La edad del cliente |
| **Clave primaria (PK)** | Identificador único de cada fila | `id_cliente` |
| **Clave foránea (FK)** | Columna que referencia la PK de otra tabla | `cliente_id` en `pedidos` → `id` en `clientes` |

La PK garantiza que cada fila tenga una identidad única. La FK establece relaciones: "este pedido pertenece a este cliente".

---

## Crear una base de datos de ejemplo

Vamos a crear una base con dos tablas: `clientes` y `pedidos`. Ejecutá este script **una sola vez** para crear la base:

```python
import sqlite3

# Conectarse (crea el archivo si no existe)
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
    (1, "María Gómez", "Asunción", 3),
    (2, "Carlos López", "Ciudad del Este", 5),
    (3, "Ana Martínez", "Asunción", 1),
    (4, "Pedro Ramírez", "Encarnación", 7),
    (5, "Laura Díaz", "Asunción", 2),
]
cursor.executemany("INSERT INTO clientes VALUES (?, ?, ?, ?)", clientes)

# Insertar datos en pedidos
pedidos = [
    (1, 1, "laptop", 1200.00, "2025-01-15"),
    (2, 1, "mouse", 25.00, "2025-01-16"),
    (3, 2, "teclado", 45.00, "2025-02-01"),
    (4, 3, "monitor", 300.00, "2025-02-10"),
    (5, 2, "laptop", 1150.00, "2025-02-20"),
    (6, 4, "mouse", 22.00, "2025-03-05"),
    (7, 5, "teclado", 48.00, "2025-03-10"),
    (8, 3, "laptop", 1300.00, "2025-03-15"),
    (9, 1, "monitor", 310.00, "2025-03-20"),
    (10, 2, "mouse", 30.00, "2025-04-01"),
]
cursor.executemany("INSERT INTO pedidos VALUES (?, ?, ?, ?, ?)", pedidos)

conn.commit()
conn.close()
print("Base de datos creada: negocio.db")
```

> Los `?` en las instrucciones SQL son **marcadores de posición**. Python los reemplaza por los valores de las tuplas de forma segura, evitando inyección SQL. **Nunca** concatenes strings para armar consultas.

Ejecutá este script una vez. El archivo `negocio.db` aparece en tu carpeta. Podés abrirlo con DB Browser for SQLite para ver las tablas visualmente.

---

## Primeras consultas SQL

### Sintaxis básica

```sql
SELECT columna1, columna2   -- ¿qué columnas querés ver?
FROM tabla                  -- ¿de qué tabla?
WHERE condicion             -- ¿qué filas te interesan?
ORDER BY columna ASC|DESC   -- ¿en qué orden?
LIMIT n;                    -- ¿cuántas filas como máximo?
```

### `SELECT` — elegir columnas

```sql
-- Todas las columnas
SELECT * FROM clientes;

-- Solo algunas columnas
SELECT nombre, ciudad FROM clientes;
```

Ejecutar una consulta desde Python:

```python
import sqlite3

conn = sqlite3.connect("negocio.db")
cursor = conn.cursor()

cursor.execute("SELECT nombre, ciudad FROM clientes")
resultados = cursor.fetchall()
for fila in resultados:
    print(fila)
# ('María Gómez', 'Asunción')
# ('Carlos López', 'Ciudad del Este')
# ...
```

### `WHERE` — filtrar filas

```sql
-- Clientes de Asunción
SELECT nombre FROM clientes WHERE ciudad = 'Asunción';

-- Pedidos con monto mayor a 500
SELECT * FROM pedidos WHERE monto > 500;

-- Pedidos de febrero 2025 (rango de fechas)
SELECT * FROM pedidos WHERE fecha >= '2025-02-01' AND fecha < '2025-03-01';
```

**Operadores comunes:** `=`, `<>` (distinto), `>`, `<`, `>=`, `<=`, `LIKE`, `IN`, `BETWEEN`.

### `ORDER BY` — ordenar resultados

```sql
-- Clientes del más antiguo al más nuevo
SELECT nombre, antiguedad FROM clientes ORDER BY antiguedad DESC;

-- Pedidos del más barato al más caro
SELECT producto, monto FROM pedidos ORDER BY monto ASC;
```

`ASC` = ascendente (por defecto), `DESC` = descendente.

### `LIMIT` — limitar filas devueltas

```sql
-- Los 3 pedidos más caros
SELECT * FROM pedidos ORDER BY monto DESC LIMIT 3;

-- Los 5 clientes más recientes, salteando los primeros 2
SELECT * FROM clientes ORDER BY id DESC LIMIT 5 OFFSET 2;
```

### Ejemplo: consulta combinada

```python
import sqlite3

conn = sqlite3.connect("negocio.db")
cursor = conn.cursor()

# Top 3 productos más caros comprados por clientes de Asunción
cursor.execute("""
    SELECT p.producto, p.monto, c.nombre
    FROM pedidos p
    INNER JOIN clientes c ON p.cliente_id = c.id
    WHERE c.ciudad = 'Asunción'
    ORDER BY p.monto DESC
    LIMIT 3
""")

for fila in cursor.fetchall():
    print(f"{fila[0]} — ${fila[1]:.2f} — {fila[2]}")
# laptop — $1300.00 — Ana Martínez
# laptop — $1200.00 — María Gómez
# monitor — $310.00 — María Gómez

conn.close()
```

---

## Orden de ejecución de una consulta

Vos escribís la consulta en este orden:

```sql
SELECT columna FROM tabla WHERE condicion ORDER BY columna LIMIT n;
```

Pero el motor SQL la **ejecuta** en este orden:

```
FROM → WHERE → SELECT → ORDER BY → LIMIT
```

1. `FROM`: identifica la tabla.
2. `WHERE`: filtra las filas.
3. `SELECT`: selecciona las columnas y calcula expresiones.
4. `ORDER BY`: ordena el resultado.
5. `LIMIT`: trunca el resultado.

**¿Por qué importa?** Porque explica por qué no podés usar un alias definido en `SELECT` dentro del `WHERE`: cuando el motor ejecuta `WHERE`, el alias todavía no existe.

---

## Consultar SQLite desde pandas

pandas puede ejecutar consultas SQL y devolver el resultado directamente como DataFrame:

```python
import pandas as pd
import sqlite3

conn = sqlite3.connect("negocio.db")

df = pd.read_sql_query("SELECT * FROM pedidos WHERE monto > 100", conn)
print(df.head())

conn.close()
```

Esto combina lo mejor de dos mundos: extraés datos con SQL y los manipulás con pandas.

### Ejemplo

```python
import pandas as pd
import sqlite3

conn = sqlite3.connect("negocio.db")

# Consulta: ventas totales por producto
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

---

## Consultas útiles para inspeccionar la base

```sql
-- Listar todas las tablas de la base
SELECT name FROM sqlite_master WHERE type='table';

-- Ver la estructura (esquema) de una tabla
PRAGMA table_info(clientes);
```

---

## Verificación

Creá un archivo `prueba_sql.py` que:

1. Se conecte a `negocio.db`.
2. Muestre todos los clientes de Asunción (`WHERE ciudad = 'Asunción'`).
3. Muestre los 5 pedidos más caros (`ORDER BY monto DESC LIMIT 5`).
4. Use `pd.read_sql_query()` para cargar todos los pedidos en un DataFrame y mostrarlos.

Si las tres consultas devuelven resultados correctos, **pasá a la sección 0.6**.

---

⬅ [Anterior: 0.4 Matplotlib](04-matplotlib.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.6 Checkpoint](06-checkpoint.md)

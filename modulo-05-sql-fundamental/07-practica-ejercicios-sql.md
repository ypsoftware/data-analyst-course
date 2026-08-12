# 5.7: 🔧 Práctica — ejercicios SQL

**Concepto:** aplicar los conocimientos de las secciones anteriores para crear una base de datos, poblarla con datos realistas y resolver problemas de negocio con consultas SQL — usando tanto SQLite puro como la integración SQL + Python con pandas.

> ⬅ [Anterior: 5.6 Optimización y buenas prácticas](06-optimizacion-y-buenas-practicas.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

Esta práctica está dividida en cuatro partes. Cada parte construye sobre la anterior. No saltes ninguna.

---

## Parte 1: Crear la base de datos

Vas a crear una base de datos para una cadena de librerías llamada **Librolandia**. El esquema tiene 5 tablas:

```
sucursales              empleados                  clientes
┌─────────────┐        ┌──────────────┐          ┌──────────────┐
│ sucursal_id │        │ empleado_id  │          │ cliente_id   │
│ nombre      │        │ nombre       │          │ nombre       │
│ ciudad      │        │ sucursal_id  │───FK     │ email        │
└─────────────┘        │ puesto       │          │ fecha_alta   │
        │              │ salario      │          └──────────────┘
        │              └──────────────┘                 │
        │                                               │
        │    ventas                                     │
        │   ┌──────────────────────────┐                │
        └───│ sucursal_id              │                │
            │ venta_id                 │                │
            │ cliente_id ──────────────┘                │
            │ empleado_id ──────────────────────────────┘
            │ fecha                    │
            │ monto_total              │
            └──────────────────────────┘
                              │
                    ┌─────────┴──────────┐
                    │ detalle_ventas     │
                    │ detalle_id         │
                    │ venta_id      ─────┘
                    │ libro_id           │
                    │ cantidad           │
                    │ precio_unitario    │
                    │ subtotal           │
                    └────────────────────┘
                               │
                    ┌──────────┴──────────┐
                    │ libros              │
                    │ libro_id            │
                    │ titulo              │
                    │ autor               │
                    │ genero              │
                    │ precio              │
                    │ stock               │
                    └─────────────────────┘
```

### Paso 1: Abrí tu entorno

Abrí VS Code, creá un archivo nuevo llamado `practica_sql.py` y empezá con esto:

```python
import sqlite3
import pandas as pd
import os

# Crear (o conectar a) la base de datos
conn = sqlite3.connect('librolandia.db')
cursor = conn.cursor()

print("Base de datos conectada. ¡Empecemos!")
```

Ejecutalo. Si no da error, avanzamos.

### Paso 2: Crear las tablas

Agregá esto a tu script:

```python
# === DDL: Crear tablas ===

cursor.executescript('''
    CREATE TABLE IF NOT EXISTS sucursales (
        sucursal_id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        ciudad TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS empleados (
        empleado_id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        sucursal_id INTEGER NOT NULL,
        puesto TEXT NOT NULL,
        salario REAL NOT NULL,
        FOREIGN KEY (sucursal_id) REFERENCES sucursales(sucursal_id)
    );

    CREATE TABLE IF NOT EXISTS clientes (
        cliente_id INTEGER PRIMARY KEY,
        nombre TEXT NOT NULL,
        email TEXT,
        fecha_alta TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS libros (
        libro_id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        autor TEXT NOT NULL,
        genero TEXT NOT NULL,
        precio REAL NOT NULL,
        stock INTEGER NOT NULL
    );

    CREATE TABLE IF NOT EXISTS ventas (
        venta_id INTEGER PRIMARY KEY,
        sucursal_id INTEGER NOT NULL,
        cliente_id INTEGER NOT NULL,
        empleado_id INTEGER NOT NULL,
        fecha TEXT NOT NULL,
        monto_total REAL NOT NULL,
        FOREIGN KEY (sucursal_id) REFERENCES sucursales(sucursal_id),
        FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id),
        FOREIGN KEY (empleado_id) REFERENCES empleados(empleado_id)
    );

    CREATE TABLE IF NOT EXISTS detalle_ventas (
        detalle_id INTEGER PRIMARY KEY,
        venta_id INTEGER NOT NULL,
        libro_id INTEGER NOT NULL,
        cantidad INTEGER NOT NULL,
        precio_unitario REAL NOT NULL,
        subtotal REAL NOT NULL,
        FOREIGN KEY (venta_id) REFERENCES ventas(venta_id),
        FOREIGN KEY (libro_id) REFERENCES libros(libro_id)
    );
''')

conn.commit()
print("Tablas creadas.")
```

### Paso 3: Insertar datos

Ahora poblá las tablas. Copiá y ejecutá esto:

```python
# === DML: Insertar datos ===

# Sucursales
sucursales = [
    (1, 'Librolandia Centro', 'Asunción'),
    (2, 'Librolandia Shopping', 'Asunción'),
    (3, 'Librolandia Este', 'Ciudad del Este'),
    (4, 'Librolandia Sur', 'Encarnación'),
]
cursor.executemany(
    'INSERT OR REPLACE INTO sucursales VALUES (?, ?, ?)', sucursales
)

# Empleados
empleados = [
    (1, 'Carlos Méndez', 1, 'Vendedor', 2800),
    (2, 'Laura Ramírez', 1, 'Cajera', 2500),
    (3, 'Roberto Ayala', 1, 'Gerente', 5000),
    (4, 'Ana Torres', 2, 'Vendedora', 2800),
    (5, 'Pedro Lugo', 2, 'Cajero', 2500),
    (6, 'Marta Núñez', 2, 'Gerenta', 5000),
    (7, 'Diego Cáceres', 3, 'Vendedor', 2700),
    (8, 'Lucía Franco', 3, 'Cajera', 2400),
    (9, 'Gustavo Rivas', 4, 'Vendedor', 2700),
    (10, 'Sofía Peralta', 4, 'Gerenta', 4800),
]
cursor.executemany(
    'INSERT OR REPLACE INTO empleados VALUES (?, ?, ?, ?, ?)', empleados
)

# Clientes
clientes = [
    (1, 'María Benítez', 'maria@email.com', '2024-01-15'),
    (2, 'Juan Vera', 'juan@email.com', '2024-02-20'),
    (3, 'Ana Rojas', 'ana@email.com', '2024-03-10'),
    (4, 'Pedro Núñez', 'pedro@email.com', '2024-04-05'),
    (5, 'Carmen López', 'carmen@email.com', '2024-05-12'),
    (6, 'Diego Alarcón', NULL, '2024-06-18'),
    (7, 'Laura Sosa', 'laura@email.com', '2024-07-22'),
    (8, 'Roberto Franco', 'roberto@email.com', '2024-08-30'),
    (9, 'Marta Ortiz', NULL, '2024-09-14'),
    (10, 'Carlos Ruiz', 'carlos@email.com', '2024-10-01'),
    (11, 'Gabriela Ayala', 'gabriela@email.com', '2024-11-05'),
    (12, 'Hugo Duarte', 'hugo@email.com', '2024-12-20'),
]
cursor.executemany(
    'INSERT OR REPLACE INTO clientes VALUES (?, ?, ?, ?)', clientes
)

# Libros
libros = [
    (1, 'Cien años de soledad', 'Gabriel García Márquez', 'Novela', 85000, 15),
    (2, 'El principito', 'Antoine de Saint-Exupéry', 'Infantil', 45000, 30),
    (3, '1984', 'George Orwell', 'Ciencia Ficción', 72000, 12),
    (4, 'Don Quijote de la Mancha', 'Miguel de Cervantes', 'Clásico', 95000, 8),
    (5, 'El Alquimista', 'Paulo Coelho', 'Novela', 55000, 20),
    (6, 'Padre rico, padre pobre', 'Robert Kiyosaki', 'Finanzas', 68000, 25),
    (7, 'Sapiens', 'Yuval Noah Harari', 'Historia', 89000, 10),
    (8, 'Clean Code', 'Robert C. Martin', 'Tecnología', 78000, 5),
    (9, 'La sombra del viento', 'Carlos Ruiz Zafón', 'Novela', 62000, 18),
    (10, 'El poder del ahora', 'Eckhart Tolle', 'Autoayuda', 51000, 22),
]
cursor.executemany(
    'INSERT OR REPLACE INTO libros VALUES (?, ?, ?, ?, ?, ?)', libros
)

# Ventas
ventas = [
    (1, 1, 1, 1, '2025-01-10', 130000),
    (2, 1, 2, 1, '2025-01-12', 72000),
    (3, 2, 3, 4, '2025-01-15', 195000),
    (4, 2, 4, 5, '2025-02-03', 55000),
    (5, 1, 5, 2, '2025-02-10', 89000),
    (6, 3, 1, 7, '2025-02-14', 147000),
    (7, 4, 6, 9, '2025-02-20', 68000),
    (8, 1, 7, 3, '2025-03-01', 212000),
    (9, 2, 2, 4, '2025-03-05', 123000),
    (10, 3, 8, 8, '2025-03-10', 45000),
    (11, 1, 9, 1, '2025-03-15', 170000),
    (12, 4, 10, 10, '2025-03-20', 95000),
    (13, 2, 3, 6, '2025-03-25', 78000),
    (14, 1, 4, 2, '2025-04-01', 62000),
    (15, 3, 5, 7, '2025-04-05', 134000),
]
cursor.executemany(
    'INSERT OR REPLACE INTO ventas VALUES (?, ?, ?, ?, ?, ?)', ventas
)

# Detalle de ventas
detalle_ventas = [
    (1, 1, 1, 1, 85000, 85000),
    (2, 1, 2, 1, 45000, 45000),
    (3, 2, 3, 1, 72000, 72000),
    (4, 3, 4, 1, 95000, 95000),
    (5, 3, 5, 1, 55000, 55000),
    (6, 3, 2, 1, 45000, 45000),
    (7, 4, 5, 1, 55000, 55000),
    (8, 5, 7, 1, 89000, 89000),
    (9, 6, 1, 1, 85000, 85000),
    (10, 6, 6, 1, 62000, 62000),
    (11, 7, 6, 1, 68000, 68000),
    (12, 8, 4, 1, 95000, 95000),
    (13, 8, 8, 1, 78000, 78000),
    (14, 8, 9, 1, 39000, 39000),
    (15, 9, 3, 1, 72000, 72000),
    (16, 9, 10, 1, 51000, 51000),
    (17, 10, 2, 1, 45000, 45000),
    (18, 11, 1, 1, 85000, 85000),
    (19, 11, 7, 1, 85000, 85000),
    (20, 12, 4, 1, 95000, 95000),
    (21, 13, 8, 1, 78000, 78000),
    (22, 14, 9, 1, 62000, 62000),
    (23, 15, 7, 1, 89000, 89000),
    (24, 15, 2, 1, 45000, 45000),
]
cursor.executemany(
    'INSERT OR REPLACE INTO detalle_ventas VALUES (?, ?, ?, ?, ?, ?)',
    detalle_ventas,
)

conn.commit()
print("Datos insertados.")
```

Ejecutá el script completo. No deberías ver errores.

---

## Parte 2: Ejercicios progresivos

Resolvé cada consulta en orden. Escribí la respuesta SQL y probala en tu script usando `cursor.execute()` y `cursor.fetchall()`. Después comparala con las soluciones al final de esta sección.

### Nivel 1: Consultas básicas (repaso 5.1)

**E1.** Listá todos los libros con precio mayor a 60.000, ordenados de más caro a más barato.

**E2.** Listá los clientes que se registraron en el primer semestre de 2024 (enero a junio). Mostrá solo nombre y fecha de alta, ordenados por fecha.

**E3.** Listá los empleados cuyo puesto **no** sea 'Vendedor'.

**E4.** Buscá los libros cuyo autor contenga 'García'. Usá `LIKE`.

**E5.** Listá las sucursales de Asunción.

📝 *Escribí tus respuestas antes de seguir.*

### Nivel 2: Agregaciones (repaso 5.2)

**E6.** ¿Cuántos libros hay en total?

**E7.** ¿Cuál es el precio promedio de los libros? ¿Y el precio del libro más caro y del más barato? (Todo en una sola consulta.)

**E8.** ¿Cuántos empleados hay por sucursal? Mostrá el nombre de la sucursal y la cantidad.

**E9.** ¿Cuál es la facturación total (suma de `monto_total`) de cada sucursal? Ordená de mayor a menor facturación.

**E10.** ¿Cuántos clientes no tienen email registrado?

**E11.** ¿Qué géneros de libros tienen un precio promedio superior a 70.000?

**E12.** ¿Cuál fue el mes con mayor facturación? Mostrá mes (`YYYY-MM`) y total facturado.

📝 *Escribí tus respuestas antes de seguir.*

### Nivel 3: Joins (repaso 5.3)

**E13.** Listá todas las ventas mostrando: número de venta, fecha, nombre del cliente y nombre del empleado que atendió.

**E14.** Listá los libros que se vendieron junto con la cantidad total vendida de cada uno. Ordená por cantidad vendida descendente. (Pista: necesitás `JOIN` entre `detalle_ventas` y `libros`, y `GROUP BY`.)

**E15.** ¿Qué clientes **nunca** compraron? Usá `LEFT JOIN`.

**E16.** ¿Qué empleados no realizaron ninguna venta? Mostrá su nombre y puesto.

**E17.** ¿Qué libros **nunca** se vendieron? Mostrá título y stock disponible.

**E18.** ¿Cuál es el ticket promedio por sucursal? (Suma de `monto_total` dividido por cantidad de ventas, por sucursal.)

📝 *Escribí tus respuestas antes de seguir.*

### Nivel 4: Subconsultas (repaso 5.4)

**E19.** Listá los libros que tienen un precio mayor al precio promedio de todos los libros.

**E20.** Listá los clientes que gastaron más de 150.000 en total (sumando todas sus compras). Usá una subconsulta en `WHERE`.

**E21.** ¿Qué sucursal(es) tuvo(ieron) la mayor facturación? Usá una subconsulta.

**E22.** Listá los empleados que ganan más que el salario promedio de su propia sucursal. (Subconsulta correlacionada.)

📝 *Escribí tus respuestas antes de seguir.*

### Nivel 5: Funciones y expresiones (repaso 5.5)

**E23.** Agregá una columna que clasifique cada venta como 'Grande' (monto_total >= 150000), 'Mediana' (entre 70000 y 149999) o 'Chica' (< 70000). Mostrá `venta_id`, `fecha`, `monto_total` y la clasificación.

**E24.** Listá los clientes con su email. Si no tienen email, mostrá 'Sin email registrado' en su lugar.

**E25.** Extraé de cada venta: el año y el mes por separado como columnas. Usá `strftime`.

**E26.** Mostrá el nombre completo de cada empleado en mayúsculas y su puesto con la primera letra en mayúscula y el resto en minúsculas (asumiendo que vienen en formato inconsistente).

---

## Parte 3: SQL desde Python con pandas

Ahora vamos a integrar SQL con pandas, como harías en un proyecto real.

### Ejecutar consultas y convertir a DataFrame

```python
def consultar(query):
    """Ejecuta una consulta SQL y devuelve un DataFrame de pandas."""
    return pd.read_sql_query(query, conn)

# Probemos con una consulta simple
df_sucursales = consultar("SELECT * FROM sucursales")
print(df_sucursales)
print()
```

`pd.read_sql_query` ejecuta la consulta y devuelve el resultado directamente como DataFrame. Sin cursores, sin `fetchall()`, sin loops. Esto es lo que vas a usar en el día a día.

### Análisis completo en Python con datos de SQL

```python
# 1. Obtener los datos desde SQL
df_ventas = consultar("""
    SELECT v.venta_id, v.fecha, v.monto_total,
           c.nombre AS cliente, s.nombre AS sucursal,
           e.nombre AS empleado
    FROM ventas v
    JOIN clientes c ON v.cliente_id = c.cliente_id
    JOIN sucursales s ON v.sucursal_id = s.sucursal_id
    JOIN empleados e ON v.empleado_id = e.empleado_id
    ORDER BY v.fecha
""")

print("Primeras 5 ventas:")
print(df_ventas.head())
print()

# 2. Facturación diaria
df_ventas['fecha'] = pd.to_datetime(df_ventas['fecha'])
facturacion_diaria = df_ventas.groupby('fecha')['monto_total'].sum().reset_index()
print("Facturación diaria:")
print(facturacion_diaria)
print()

# 3. Facturación por sucursal
facturacion_sucursal = (
    df_ventas.groupby('sucursal')['monto_total']
    .agg(['sum', 'mean', 'count'])
    .rename(columns={'sum': 'total', 'mean': 'ticket_promedio', 'count': 'cantidad_ventas'})
    .sort_values('total', ascending=False)
)
print("Facturación por sucursal:")
print(facturacion_sucursal)
print()

# 4. Top 5 clientes
top_clientes = (
    df_ventas.groupby('cliente')['monto_total']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("Top 5 clientes por gasto total:")
print(top_clientes)
```

---

## Parte 4: Problemas de negocio

Ahora resolvé estos problemas como si te los pidiera un gerente. Escribí la consulta SQL y después mostrá el resultado.

**PB1. Ranking de vendedores.** El gerente regional quiere saber qué empleados vendieron más (en monto total), pero solo de los vendedores (no cajeros ni gerentes). Mostrá nombre, sucursal y total vendido. Ordená descendente.

**PB2. Libros con bajo rendimiento.** El encargado de compras quiere identificar libros con mucho stock y pocas ventas para considerar no reponerlos. Listá los libros que tienen stock >= 10 y se vendieron menos de 3 unidades en total. Incluí el stock actual y la cantidad vendida.

**PB3. Sucursales eficientes.** El director financiero quiere comparar sucursales por su ticket promedio (facturación total / cantidad de ventas). Mostralas de mayor a menor ticket promedio.

**PB4. Clientes para campaña de fidelización.** Marketing quiere clientes que hayan comprado más de una vez y cuyo gasto total supere 100.000. Mostrá nombre, email, cantidad de compras y gasto total.

---

## Soluciones a los ejercicios

No mires esta sección hasta haber intentado cada ejercicio por tu cuenta. El aprendizaje está en el intento, no en la respuesta correcta.

<details>
<summary>Click para ver soluciones</summary>

### Nivel 1

**E1.**
```sql
SELECT titulo, precio
FROM libros
WHERE precio > 60000
ORDER BY precio DESC;
```

**E2.**
```sql
SELECT nombre, fecha_alta
FROM clientes
WHERE fecha_alta BETWEEN '2024-01-01' AND '2024-06-30'
ORDER BY fecha_alta;
```

**E3.**
```sql
SELECT nombre, puesto
FROM empleados
WHERE puesto != 'Vendedor';
```

**E4.**
```sql
SELECT titulo, autor
FROM libros
WHERE autor LIKE '%García%';
```

**E5.**
```sql
SELECT nombre, ciudad
FROM sucursales
WHERE ciudad = 'Asunción';
```

### Nivel 2

**E6.**
```sql
SELECT COUNT(*) AS total_libros FROM libros;
-- Resultado: 10
```

**E7.**
```sql
SELECT
    ROUND(AVG(precio), 0) AS precio_promedio,
    MAX(precio) AS mas_caro,
    MIN(precio) AS mas_barato
FROM libros;
-- Resultado: 69800 | 95000 | 45000
```

**E8.**
```sql
SELECT s.nombre, COUNT(e.empleado_id) AS total_empleados
FROM sucursales s
LEFT JOIN empleados e ON s.sucursal_id = e.sucursal_id
GROUP BY s.sucursal_id, s.nombre;
```

**E9.**
```sql
SELECT s.nombre, SUM(v.monto_total) AS facturacion_total
FROM sucursales s
JOIN ventas v ON s.sucursal_id = v.sucursal_id
GROUP BY s.sucursal_id, s.nombre
ORDER BY facturacion_total DESC;
```

**E10.**
```sql
SELECT COUNT(*) AS sin_email
FROM clientes
WHERE email IS NULL;
-- Resultado: 2 (Diego Alarcón y Marta Ortiz)
```

**E11.**
```sql
SELECT genero, ROUND(AVG(precio), 0) AS precio_promedio
FROM libros
GROUP BY genero
HAVING AVG(precio) > 70000;
```

**E12.**
```sql
SELECT strftime('%Y-%m', fecha) AS mes, SUM(monto_total) AS facturacion
FROM ventas
GROUP BY mes
ORDER BY facturacion DESC
LIMIT 1;
```

### Nivel 3

**E13.**
```sql
SELECT v.venta_id, v.fecha, c.nombre AS cliente, e.nombre AS empleado
FROM ventas v
JOIN clientes c ON v.cliente_id = c.cliente_id
JOIN empleados e ON v.empleado_id = e.empleado_id
ORDER BY v.fecha;
```

**E14.**
```sql
SELECT l.titulo, SUM(dv.cantidad) AS unidades_vendidas
FROM libros l
JOIN detalle_ventas dv ON l.libro_id = dv.libro_id
GROUP BY l.libro_id, l.titulo
ORDER BY unidades_vendidas DESC;
```

**E15.**
```sql
SELECT c.nombre, c.email
FROM clientes c
LEFT JOIN ventas v ON c.cliente_id = v.cliente_id
WHERE v.venta_id IS NULL;
-- Resultado: clientes 11 (Gabriela Ayala) y 12 (Hugo Duarte)
```

**E16.**
```sql
SELECT e.nombre, e.puesto
FROM empleados e
LEFT JOIN ventas v ON e.empleado_id = v.empleado_id
WHERE v.venta_id IS NULL;
-- Resultado: ningún empleado sin ventas en este dataset
```

**E17.**
```sql
SELECT l.titulo, l.stock
FROM libros l
LEFT JOIN detalle_ventas dv ON l.libro_id = dv.libro_id
WHERE dv.detalle_id IS NULL;
-- Resultado: depende de los datos. Revisá.
```

**E18.**
```sql
SELECT s.nombre,
       COUNT(v.venta_id) AS cantidad_ventas,
       ROUND(AVG(v.monto_total), 0) AS ticket_promedio
FROM sucursales s
JOIN ventas v ON s.sucursal_id = v.sucursal_id
GROUP BY s.sucursal_id, s.nombre
ORDER BY ticket_promedio DESC;
```

### Nivel 4

**E19.**
```sql
SELECT titulo, precio
FROM libros
WHERE precio > (SELECT AVG(precio) FROM libros)
ORDER BY precio DESC;
```

**E20.**
```sql
SELECT c.nombre, c.email
FROM clientes c
WHERE c.cliente_id IN (
    SELECT cliente_id
    FROM ventas
    GROUP BY cliente_id
    HAVING SUM(monto_total) > 150000
);
```

**E21.**
```sql
SELECT s.nombre, SUM(v.monto_total) AS facturacion
FROM sucursales s
JOIN ventas v ON s.sucursal_id = v.sucursal_id
GROUP BY s.sucursal_id, s.nombre
HAVING SUM(v.monto_total) = (
    SELECT MAX(total)
    FROM (
        SELECT SUM(monto_total) AS total
        FROM ventas
        GROUP BY sucursal_id
    )
);
```

**E22.**
```sql
SELECT e.nombre, e.salario, s.nombre AS sucursal
FROM empleados e
JOIN sucursales s ON e.sucursal_id = s.sucursal_id
WHERE e.salario > (
    SELECT AVG(e2.salario)
    FROM empleados e2
    WHERE e2.sucursal_id = e.sucursal_id
);
```

### Nivel 5

**E23.**
```sql
SELECT
    venta_id,
    fecha,
    monto_total,
    CASE
        WHEN monto_total >= 150000 THEN 'Grande'
        WHEN monto_total >= 70000  THEN 'Mediana'
        ELSE 'Chica'
    END AS clasificacion
FROM ventas
ORDER BY monto_total DESC;
```

**E24.**
```sql
SELECT
    nombre,
    COALESCE(email, 'Sin email registrado') AS email
FROM clientes
ORDER BY nombre;
```

**E25.**
```sql
SELECT
    venta_id,
    fecha,
    strftime('%Y', fecha) AS anio,
    strftime('%m', fecha) AS mes
FROM ventas;
```

**E26.**
```sql
SELECT
    UPPER(nombre) AS nombre_mayuscula,
    UPPER(SUBSTR(puesto, 1, 1)) || LOWER(SUBSTR(puesto, 2)) AS puesto_normalizado
FROM empleados;
```

</details>

### Soluciones a los problemas de negocio

<details>
<summary>Click para ver soluciones</summary>

**PB1.**
```sql
SELECT e.nombre, s.nombre AS sucursal, SUM(v.monto_total) AS total_vendido
FROM empleados e
JOIN ventas v ON e.empleado_id = v.empleado_id
JOIN sucursales s ON e.sucursal_id = s.sucursal_id
WHERE e.puesto = 'Vendedor'
GROUP BY e.empleado_id, e.nombre, s.nombre
ORDER BY total_vendido DESC;
```

**PB2.**
```sql
SELECT l.titulo, l.stock, COALESCE(SUM(dv.cantidad), 0) AS vendidos
FROM libros l
LEFT JOIN detalle_ventas dv ON l.libro_id = dv.libro_id
GROUP BY l.libro_id, l.titulo, l.stock
HAVING l.stock >= 10 AND vendidos < 3
ORDER BY vendidos ASC;
```

**PB3.**
```sql
SELECT s.nombre,
       COUNT(v.venta_id) AS operaciones,
       ROUND(SUM(v.monto_total) / COUNT(v.venta_id), 0) AS ticket_promedio
FROM sucursales s
JOIN ventas v ON s.sucursal_id = v.sucursal_id
GROUP BY s.sucursal_id, s.nombre
ORDER BY ticket_promedio DESC;
```

**PB4.**
```sql
SELECT c.nombre,
       COALESCE(c.email, 'Sin email') AS email,
       COUNT(v.venta_id) AS compras,
       SUM(v.monto_total) AS gasto_total
FROM clientes c
JOIN ventas v ON c.cliente_id = v.cliente_id
GROUP BY c.cliente_id, c.nombre, c.email
HAVING COUNT(v.venta_id) > 1 AND SUM(v.monto_total) > 100000
ORDER BY gasto_total DESC;
```

</details>

---

## Verificación

Al final de esta práctica deberías poder:

- [ ] Crear una base de datos SQLite con varias tablas relacionadas.
- [ ] Insertar datos con `INSERT` y `executemany`.
- [ ] Escribir consultas con `WHERE`, `ORDER BY`, `LIMIT`, `LIKE`, `BETWEEN`, `IN`.
- [ ] Usar las 5 funciones de agregación (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`).
- [ ] Agrupar con `GROUP BY` y filtrar grupos con `HAVING`.
- [ ] Unir tablas con `INNER JOIN` y `LEFT JOIN`.
- [ ] Identificar registros sin correspondencia (`LEFT JOIN ... WHERE ... IS NULL`).
- [ ] Escribir subconsultas en `WHERE`, `FROM` y `SELECT`.
- [ ] Escribir subconsultas correlacionadas.
- [ ] Usar `CASE WHEN` para clasificar datos.
- [ ] Manejar `NULL` con `COALESCE`.
- [ ] Extraer partes de fechas con `strftime`.
- [ ] Ejecutar consultas SQL desde Python y convertir los resultados a DataFrames de pandas.
- [ ] Resolver problemas de negocio combinando todas las técnicas anteriores.

Si algo no te salió, volvé a la sección correspondiente, repasá el concepto y reintentá el ejercicio. La práctica hace al analista.

---

⬅ [Anterior: 5.6 Optimización y buenas prácticas](06-optimizacion-y-buenas-practicas.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

# 5.3: Joins — combinar tablas

**Concepto:** unir datos de dos o más tablas mediante columnas compartidas para obtener una visión completa que ninguna tabla individual puede dar.

> ⬅ [Anterior: 5.2 Agregaciones y agrupamientos](02-agregaciones-y-agrupamientos.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.4 Subconsultas](04-subconsultas.md)

---

## ¿Por qué necesitamos unir tablas?

Volvamos a nuestras tablas de ejemplo:

**Tabla `customers`:**

| customer_id | nombre | ciudad |
|---|---|---|
| 1 | María Gómez | Asunción |
| 2 | Juan Pérez | Encarnación |
| 3 | Ana López | Ciudad del Este |

**Tabla `orders`:**

| order_id | customer_id | monto |
|---|---|---|
| 101 | 1 | 250 |
| 102 | 1 | 180 |
| 103 | 3 | 420 |

La tabla `orders` tiene `customer_id` pero no el **nombre** del cliente. Si queremos un reporte que diga "María Gómez compró por $430 en total", necesitamos combinar información de ambas tablas. Para eso existen los **JOIN**.

Un JOIN conecta dos tablas mediante una condición, típicamente la igualdad entre una clave primaria y una clave foránea. El resultado es una tabla temporal que contiene columnas de ambas tablas para las filas que coinciden.

---

## INNER JOIN: solo lo que coincide en ambas

`INNER JOIN` (o simplemente `JOIN`) devuelve únicamente las filas que tienen correspondencia en **ambas** tablas.

```sql
SELECT c.nombre, o.order_id, o.monto
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id;
```

Traducción: "para cada fila de `customers`, buscá filas en `orders` donde el `customer_id` coincida. Si encontrás, combiná ambas filas en una. Si no, descartá esa fila."

Resultado:

| nombre | order_id | monto |
|---|---|---|
| María Gómez | 101 | 250 |
| María Gómez | 102 | 180 |
| Ana López | 103 | 420 |

Fijate que **Juan Pérez no aparece**. No tiene pedidos registrados, así que el `INNER JOIN` lo excluye. Y si hubiera un pedido con `customer_id = 99` que no existe en `customers`, también quedaría excluido.

### Anatomía visual de un INNER JOIN

```
customers              orders
┌────┬──────────┐      ┌──────┬──────┐
│ 1  │ María    │      │ 101  │ 1    │  → coincide en customer_id=1 ✓
│ 2  │ Juan     │      │ 102  │ 1    │  → coincide en customer_id=1 ✓
│ 3  │ Ana      │      │ 103  │ 3    │  → coincide en customer_id=3 ✓
└────┴──────────┘      │ 104  │ 99   │  → no coincide ✗ (no hay 99 en customers)
                       └──────┴──────┘

INNER JOIN → 3 filas resultado
Juan (customer_id=2) queda fuera porque no tiene pedidos.
```

### La sintaxis del JOIN

```sql
SELECT columnas
FROM tabla_izquierda
INNER JOIN tabla_derecha ON condicion;
```

- `tabla_izquierda` y `tabla_derecha` son las tablas a unir.
- `ON` especifica la condición de unión. Casi siempre es una igualdad entre claves.
- La palabra `INNER` es opcional: `JOIN` a secas hace lo mismo que `INNER JOIN`.

### Alias de tabla

Cuando trabajás con JOINs, los alias de tabla son indispensables para no repetir nombres largos:

```sql
-- Sin alias (verboso)
SELECT customers.nombre, orders.order_id, orders.monto
FROM customers
INNER JOIN orders ON customers.customer_id = orders.customer_id;

-- Con alias (limpio)
SELECT c.nombre, o.order_id, o.monto
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id;
```

El alias se define después del nombre de la tabla y un espacio: `customers c`. A partir de ahí, `c` significa `customers` en toda la consulta.

> En columnas que existen en una sola tabla podés omitir el prefijo (`c.nombre`). Pero si una columna existe en ambas (`customer_id`), **estás obligado** a especificar a cuál tabla te referís: `c.customer_id` u `o.customer_id`.

### JOIN con agregaciones

El verdadero poder del JOIN aparece cuando lo combinás con `GROUP BY`:

```sql
-- Total gastado por cliente
SELECT c.nombre, SUM(o.monto) AS total_gastado
FROM customers c
INNER JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.nombre
ORDER BY total_gastado DESC;
```

Resultado:

| nombre | total_gastado |
|---|---|
| María Gómez | 430 |
| Ana López | 420 |

---

## LEFT JOIN: todo de la izquierda, más lo que coincida

`LEFT JOIN` (o `LEFT OUTER JOIN`) devuelve **todas** las filas de la tabla izquierda, más las coincidencias con la derecha. Donde no hay coincidencia, las columnas de la derecha aparecen como `NULL`.

```sql
SELECT c.nombre, o.order_id, o.monto
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id;
```

Resultado:

| nombre | order_id | monto |
|---|---|---|
| María Gómez | 101 | 250 |
| María Gómez | 102 | 180 |
| Juan Pérez | NULL | NULL |
| Ana López | 103 | 420 |

**Juan Pérez ahora sí aparece**, pero con `NULL` en las columnas de `orders` porque no tiene pedidos. El `LEFT JOIN` garantiza que **ninguna fila de la izquierda se pierda**.

### Visualización del LEFT JOIN

```
customers              orders
┌────┬──────────┐      ┌──────┬──────┐
│ 1  │ María    │      │ 101  │ 1    │  → match ✓
│ 2  │ Juan     │      │ 102  │ 1    │  → match ✓
│ 3  │ Ana      │      │ 103  │ 3    │  → match ✓
└────┴──────────┘      │ 104  │ 99   │  → no está en customers → no se incluye
                       └──────┴──────┘

LEFT JOIN → 4 filas resultado
Juan (customer_id=2) aparece con NULLs.
```

### Caso típico de LEFT JOIN: encontrar lo que falta

```sql
-- Clientes que NUNCA compraron
SELECT c.nombre, c.ciudad
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;
```

Traducción: "traeme todos los clientes con sus pedidos (si tienen). Después filtrá y quedate solo con los que no tienen ningún pedido (`order_id IS NULL`)."

Resultado:

| nombre | ciudad |
|---|---|
| Juan Pérez | Encarnación |

Este es un patrón clásico: `LEFT JOIN ... WHERE columna_de_la_derecha IS NULL`. Es la forma de preguntar "qué hay en A que no está en B".

---

## RIGHT JOIN: todo de la derecha

`RIGHT JOIN` es el espejo del `LEFT JOIN`: garantiza que todas las filas de la tabla derecha aparezcan, con `NULL` en las columnas de la izquierda si no hay coincidencia.

```sql
SELECT c.nombre, o.order_id, o.monto
FROM customers c
RIGHT JOIN orders o ON c.customer_id = o.customer_id;
```

Si hubiera un pedido con `customer_id = 99` que no existe en `customers`, aparecería con `NULL` en `nombre` y las demás columnas de cliente.

En la práctica, `RIGHT JOIN` se usa poco. Casi todo lo que hacés con `RIGHT JOIN` podés hacerlo con `LEFT JOIN` invirtiendo el orden de las tablas. Es más natural pensar "lo principal a la izquierda, lo secundario a la derecha".

### Equivalencia LEFT / RIGHT

```sql
-- Estas dos consultas son equivalentes:
SELECT * FROM A LEFT JOIN B ON A.id = B.id;
SELECT * FROM B RIGHT JOIN A ON A.id = B.id;
```

---

## FULL OUTER JOIN: todo de ambas

`FULL OUTER JOIN` (o `FULL JOIN`) devuelve **todas** las filas de ambas tablas. Donde hay coincidencia, combina. Donde no, llena con `NULL`.

```sql
SELECT c.nombre, o.order_id, o.monto
FROM customers c
FULL OUTER JOIN orders o ON c.customer_id = o.customer_id;
```

Resultado:

| nombre | order_id | monto |
|---|---|---|
| María Gómez | 101 | 250 |
| María Gómez | 102 | 180 |
| Juan Pérez | NULL | NULL |
| Ana López | 103 | 420 |
| NULL | 104 | 500 | ← pedido sin cliente (si existiera)

`FULL OUTER JOIN` es útil para auditorías: "mostrame todo lo que está en cualquiera de las dos tablas, y señalame dónde falta información."

> **SQLite no soporta `FULL OUTER JOIN` directamente.** Se puede simular con `UNION` de un `LEFT JOIN` y un `RIGHT JOIN`, pero es avanzado para este momento. PostgreSQL, MySQL y SQL Server sí lo soportan nativamente.

---

## Unir más de dos tablas

No hay límite. Podés encadenar JOINs para combinar 3, 4 o más tablas:

```sql
-- Unir customers → orders → order_items → products
SELECT
    c.nombre AS cliente,
    o.order_id,
    p.nombre AS producto,
    oi.cantidad,
    oi.precio_unitario
FROM customers c
JOIN orders o      ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p    ON oi.product_id = p.product_id
ORDER BY c.nombre, o.order_id;
```

Cada JOIN agrega columnas de una nueva tabla. El resultado es una tabla plana (desnormalizada) que contiene toda la información junta.

El orden de los JOINs importa. Cada JOIN conecta la tabla que se está agregando con **alguna de las anteriores** mediante una clave. No podés hacer `JOIN products` sin haber hecho antes `JOIN order_items`, porque necesitás la columna `product_id` que trae `order_items`.

### JOIN con GROUP BY en múltiples tablas

```sql
-- Total gastado por cliente, incluyendo los que no compraron
SELECT
    c.nombre,
    c.ciudad,
    COUNT(o.order_id) AS cantidad_pedidos,
    COALESCE(SUM(o.monto), 0) AS total_gastado
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.nombre, c.ciudad
ORDER BY total_gastado DESC;
```

`COALESCE(SUM(o.monto), 0)` convierte los `NULL` (clientes sin pedidos) en `0`. Así el reporte muestra "$0" en vez de un espacio vacío.

---

## Claves para un buen JOIN

### 1. La condición del JOIN debe ser correcta

El error más común es unir tablas por la columna equivocada. SQL no te avisa si unís `c.customer_id = o.order_id`; simplemente te da resultados sin sentido. **Verificá siempre que las columnas que unís representen lo mismo.**

### 2. Cuidado con la duplicación de filas

Si la tabla derecha tiene múltiples filas para la misma clave, el JOIN **duplica** las filas de la izquierda:

```sql
-- Si María Gómez tiene 2 pedidos, aparecerá 2 veces en el resultado.
-- Esto es correcto. Está diseñado así.
```

Pero si accidentalmente unís tablas que generan un producto cartesiano (cada fila de A con cada fila de B), el resultado explota:

```sql
-- ❌ JOIN sin condición = producto cartesiano
SELECT * FROM customers, orders;
-- Si customers tiene 7 filas y orders 7, el resultado tiene 49 filas (7×7).
```

### 3. Unir por igualdad de claves es el caso normal

En el 95% de los casos, unís por `tabla1.clave_foranea = tabla2.clave_primaria`. Pero podés unir por cualquier condición que tenga sentido:

```sql
-- Unir pedidos con promociones vigentes por rango de fechas
SELECT o.order_id, p.promocion
FROM orders o
JOIN promociones p ON o.fecha BETWEEN p.fecha_inicio AND p.fecha_fin;
```

No es común, pero es posible y a veces necesario.

### 4. Índices en las columnas de JOIN

Si vas a hacer JOINs sobre tablas grandes, asegurate de que las columnas involucradas en la condición `ON` tengan índices. Esto acelera la consulta drásticamente (lo vemos en detalle en la sección 5.6).

---

## Tabla comparativa de JOINs

```mermaid
flowchart LR
    subgraph INNER["🔗 INNER JOIN"]
        A1["A ∩ B<br/>solo registros<br/>con match en ambas"]
    end
    subgraph LEFT["⬅ LEFT JOIN"]
        A2["Todo A<br/>+ matches de B<br/>nulos donde no hay match"]
    end
    subgraph RIGHT["➡ RIGHT JOIN"]
        A3["Todo B<br/>+ matches de A<br/>nulos donde no hay match"]
    end
```

| JOIN | Filas de la izquierda | Filas de la derecha | Qué pasa sin coincidencia |
|---|---|---|---|
| `INNER JOIN` | Solo las que coinciden | Solo las que coinciden | Se descartan |
| `LEFT JOIN` | **Todas** | Solo las que coinciden | NULL en columnas derechas |
| `RIGHT JOIN` | Solo las que coinciden | **Todas** | NULL en columnas izquierdas |
| `FULL JOIN` | **Todas** | **Todas** | NULL donde falte |

---

## Resumen

- `INNER JOIN` devuelve solo las filas que tienen correspondencia en ambas tablas. Es el más común.
- `LEFT JOIN` devuelve todas las filas de la izquierda, con `NULL` si no hay match en la derecha. Ideal para "qué clientes no compraron".
- `RIGHT JOIN` es el espejo de `LEFT JOIN`. Poco usado; se prefiere `LEFT JOIN` intercambiando tablas.
- `FULL OUTER JOIN` devuelve todo de ambas tablas. SQLite no lo soporta directamente.
- Se pueden encadenar múltiples JOINs para unir 3 o más tablas.
- Usá alias de tabla (`FROM customers c`) para mantener legible la consulta.
- La condición del JOIN casi siempre es `tabla1.clave_foranea = tabla2.clave_primaria`.
- `LEFT JOIN + WHERE columna_derecha IS NULL` es el patrón para encontrar registros huérfanos.

---

⬅ [Anterior: 5.2 Agregaciones y agrupamientos](02-agregaciones-y-agrupamientos.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.4 Subconsultas](04-subconsultas.md)

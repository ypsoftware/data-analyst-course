# 5.4: Subconsultas

**Concepto:** usar el resultado de una consulta dentro de otra consulta — una herramienta para resolver preguntas que no se pueden responder con una sola operación de filtro o agregación.

> ⬅ [Anterior: 5.3 Joins — combinar tablas](03-joins-combinar-tablas.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.5 Funciones y expresiones](05-funciones-y-expresiones.md)

---

## ¿Qué es una subconsulta?

Una subconsulta es una consulta `SELECT` dentro de otra consulta `SELECT` (o `INSERT`, `UPDATE`, `DELETE`). La subconsulta se ejecuta **primero**, y su resultado alimenta a la consulta externa.

```sql
SELECT nombre
FROM customers
WHERE customer_id IN (
    SELECT customer_id
    FROM orders
    WHERE monto > 300
);
```

Traducción: "dame los nombres de los clientes cuyo `customer_id` esté en la lista de `customer_id` que gastaron más de 300 en algún pedido."

Flujo de ejecución:
1. La subconsulta interna se ejecuta: `SELECT customer_id FROM orders WHERE monto > 300` → devuelve `(1, 3)`.
2. La consulta externa se ejecuta: `SELECT nombre FROM customers WHERE customer_id IN (1, 3)` → devuelve `María Gómez, Ana López`.

---

## Subconsultas en WHERE: filtrar con el resultado de otra consulta

Es la forma más común. La subconsulta produce una lista de valores que `WHERE` usa para filtrar.

### Con IN

```sql
-- Productos que aparecen en al menos un pedido
SELECT nombre, precio
FROM products
WHERE product_id IN (
    SELECT DISTINCT product_id
    FROM order_items
);
```

`DISTINCT` dentro de la subconsulta es buena práctica: evita que la lista de IDs tenga duplicados, lo que haría la comparación más lenta.

### Con operadores de comparación

Si la subconsulta devuelve un **único valor** (subconsulta escalar), podés usar `=`, `>`, `<`, etc.:

```sql
-- Productos con precio mayor al precio promedio
SELECT nombre, precio
FROM products
WHERE precio > (SELECT AVG(precio) FROM products);
```

La subconsulta devuelve `147.50` (el promedio). La consulta externa selecciona los productos con precio superior a ese valor.

### Con NOT IN

```sql
-- Clientes que NUNCA hicieron un pedido
SELECT nombre
FROM customers
WHERE customer_id NOT IN (
    SELECT DISTINCT customer_id FROM orders
);
```

Esto es equivalente al patrón `LEFT JOIN ... WHERE ... IS NULL` que vimos en la sección 5.3. Ambos funcionan. `LEFT JOIN` suele ser más rápido en tablas grandes; `NOT IN` es más legible para muchos.

> **Trampa clásica de `NOT IN` con NULL:** si la subconsulta devuelve **un solo** NULL entre sus resultados, `NOT IN` deja de devolver filas — todas, no solo las relacionadas al NULL. Esto pasa porque SQL evalúa `x NOT IN (a, b, NULL)` como `x <> a AND x <> b AND x <> NULL`, y `x <> NULL` es siempre indeterminado (ni verdadero ni falso), lo que arrastra todo el `AND` a indeterminado. Si `orders.customer_id` pudiera tener NULL, la consulta de arriba devolvería **cero filas**, sin ningún error visible. Para evitarlo: agregá `WHERE customer_id IS NOT NULL` dentro de la subconsulta, o usá directamente `NOT EXISTS` (que no tiene este problema).

### Con NOT EXISTS

`EXISTS` verifica si la subconsulta devuelve **alguna** fila. Es especialmente eficiente porque el motor puede dejar de buscar en cuanto encuentra la primera coincidencia:

```sql
-- Clientes que tienen al menos un pedido
SELECT nombre
FROM customers c
WHERE EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

`SELECT 1` es una convención: no nos importa qué columnas devuelve la subconsulta, solo si existe al menos una fila.

`NOT EXISTS` es el opuesto:

```sql
-- Clientes sin ningún pedido
SELECT nombre
FROM customers c
WHERE NOT EXISTS (
    SELECT 1
    FROM orders o
    WHERE o.customer_id = c.customer_id
);
```

---

## Subconsultas en FROM: la subconsulta como tabla temporal

Una subconsulta en `FROM` produce una tabla derivada que la consulta externa puede tratar como cualquier tabla normal. Es obligatorio darle un **alias**:

```sql
-- Ticket promedio por ciudad (usando subconsulta en FROM)
SELECT ciudad, AVG(total_gastado) AS ticket_promedio
FROM (
    SELECT c.customer_id, c.nombre, c.ciudad, SUM(o.monto) AS total_gastado
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.nombre, c.ciudad
) AS resumen_cliente   -- ← alias obligatorio
GROUP BY ciudad
ORDER BY ticket_promedio DESC;
```

La subconsulta (en negrita arriba) calcula primero el gasto total por cliente. La consulta externa toma ese resultado y calcula el promedio por ciudad.

### Cuándo usar subconsulta en FROM

- Cuando necesitás hacer **agregaciones en dos niveles** (primero agrupás por cliente, después por ciudad, como en el ejemplo).
- Cuando la lógica es tan compleja que escribirla en un solo nivel la haría inentendible.
- Cuando querés reutilizar un cálculo en varias partes de la consulta (aunque para eso también existen los CTEs — *Common Table Expressions* — que veremos en el módulo 10).

### CTE: una alternativa más limpia

Un CTE (`WITH`) es una subconsulta en `FROM` pero declarada al principio, antes del `SELECT` principal:

```sql
WITH resumen_cliente AS (
    SELECT c.customer_id, c.nombre, c.ciudad, SUM(o.monto) AS total_gastado
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.nombre, c.ciudad
)
SELECT ciudad, AVG(total_gastado) AS ticket_promedio
FROM resumen_cliente
GROUP BY ciudad
ORDER BY ticket_promedio DESC;
```

Los CTEs son más legibles que las subconsultas en `FROM` porque el flujo de lectura es natural: primero definís las tablas temporales, después las consultás. Los veremos a fondo en el módulo 10.

---

## Subconsultas en SELECT: calcular una columna

Una subconsulta en `SELECT` debe devolver **exactamente un valor** (subconsulta escalar) por cada fila de la consulta externa:

```sql
SELECT
    nombre,
    ciudad,
    (SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.customer_id) AS total_pedidos
FROM customers c
ORDER BY total_pedidos DESC;
```

Para cada cliente, la subconsulta cuenta sus pedidos. El resultado es similar a un `LEFT JOIN` con `GROUP BY`, pero expresado de otra forma.

> **Cuidado con el rendimiento:** una subconsulta en `SELECT` se ejecuta una vez **por cada fila** de la consulta externa. Para 1000 clientes, la subconsulta corre 1000 veces. Si la tabla de pedidos tiene millones de filas, esto puede ser muy lento. En general, un `JOIN` con `GROUP BY` es más eficiente para este patrón.

---

## Subconsultas correlacionadas

Una subconsulta **correlacionada** referencia una columna de la consulta externa. Esto significa que la subconsulta **no puede ejecutarse de forma independiente** — depende de cada fila de la consulta externa.

```sql
-- Empleados que ganan más que el promedio de su propio departamento
SELECT nombre, salario, departamento
FROM empleados e
WHERE salario > (
    SELECT AVG(salario)
    FROM empleados e2
    WHERE e2.departamento = e.departamento
);
```

Acá `e.departamento` en la subconsulta referencia a la fila actual de la consulta externa. El motor:
1. Toma la primera fila de `empleados` (digamos, Ana, Ventas, $5000).
2. Ejecuta la subconsulta: `AVG(salario)` de todos los empleados de Ventas → digamos $4200.
3. Compara: ¿5000 > 4200? Sí → incluye a Ana.
4. Pasa a la siguiente fila y repite.

### Subconsultas correlacionadas vs. JOIN

Muchas subconsultas correlacionadas pueden reescribirse como JOINs, y viceversa. La elección depende de:
- **Legibilidad:** ¿cuál expresa mejor la intención?
- **Rendimiento:** el optimizador del motor puede ejecutar JOINs más eficientemente.

El ejemplo anterior también puede escribirse con un JOIN y una subconsulta en `FROM`:

```sql
SELECT e.nombre, e.salario, e.departamento
FROM empleados e
JOIN (
    SELECT departamento, AVG(salario) AS salario_promedio
    FROM empleados
    GROUP BY departamento
) AS promedios ON e.departamento = promedios.departamento
WHERE e.salario > promedios.salario_promedio;
```

Esta versión calcula el promedio **una sola vez por departamento** (con `GROUP BY`), y después compara. Para tablas grandes, esta segunda versión es mucho más rápida que la subconsulta correlacionada.

---

## Subconsultas en HAVING

Funcionan igual que en `WHERE`, pero filtran grupos en vez de filas:

```sql
-- Departamentos cuya facturación supera a la facturación promedio de todos los departamentos
SELECT departamento, SUM(monto) AS facturacion
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY departamento
HAVING SUM(monto) > (
    SELECT AVG(facturacion)
    FROM (
        SELECT SUM(monto) AS facturacion
        FROM orders o2
        JOIN customers c2 ON o2.customer_id = c2.customer_id
        GROUP BY departamento
    )
);
```

Este es un ejemplo extremo de anidación (subconsulta dentro de subconsulta). En la práctica, un CTE sería mucho más legible.

---

## Tipos de subconsulta por resultado

| Tipo | Qué devuelve | Se usa en | Ejemplo |
|---|---|---|---|
| **Escalar** | Un solo valor (1 fila, 1 columna) | `WHERE`, `SELECT`, `HAVING` | `WHERE precio > (SELECT AVG(precio) FROM products)` |
| **Columna** | Múltiples filas, 1 columna | `WHERE ... IN` | `WHERE id IN (SELECT id FROM orders)` |
| **Fila** | 1 fila, múltiples columnas | `WHERE (col1, col2) = (...)` | Poco común |
| **Tabla** | Múltiples filas y columnas | `FROM` | `FROM (SELECT ...) AS t` |

---

## Buenas prácticas con subconsultas

### 1. Legibilidad primero

Si una subconsulta tiene más de 5 líneas, considerá extraerla a un CTE (`WITH`). Tu "yo del futuro" te lo va a agradecer.

### 2. Cuidado con el rendimiento

- Las subconsultas en `WHERE ... IN` son generalmente eficientes (se ejecutan una vez).
- Las subconsultas en `SELECT` se ejecutan por cada fila → pueden ser muy lentas.
- Las subconsultas correlacionadas también se ejecutan por fila → usalas con moderación en tablas grandes.

### 3. Verificá que la subconsulta no devuelva NULL

```sql
-- ❌ Si la subconsulta devuelve NULL, la condición es NULL,
--    y NULL en WHERE se evalúa como FALSE (no como TRUE).
SELECT nombre FROM products
WHERE precio > (SELECT precio FROM products WHERE product_id = 9999);
-- Si product_id=9999 no existe, la subconsulta devuelve NULL y nada cumple la condición.

-- ✅ Usá COALESCE para asignar un valor por defecto si la subconsulta es NULL
SELECT nombre FROM products
WHERE precio > COALESCE((SELECT precio FROM products WHERE product_id = 9999), 0);
```

### 4. Evitá subconsultas innecesarias

```sql
-- ❌ Subconsulta innecesaria
SELECT * FROM customers
WHERE customer_id IN (SELECT customer_id FROM customers WHERE ciudad = 'Asunción');

-- ✅ Consulta directa equivalente
SELECT * FROM customers WHERE ciudad = 'Asunción';
```

Suena obvio, pero sucede.

---

## Resumen

- Una **subconsulta** es un `SELECT` dentro de otro. Se ejecuta primero y su resultado alimenta la consulta externa.
- **En WHERE:** filtrá filas con `IN`, `NOT IN`, `EXISTS`, `NOT EXISTS`, o con operadores de comparación si la subconsulta es escalar.
- **En FROM:** usá el resultado de la subconsulta como tabla temporal. Obligatorio darle alias.
- **En SELECT:** calculá una columna con una subconsulta escalar. Una por fila — cuidado con el rendimiento.
- **Subconsulta correlacionada:** depende de la fila actual de la consulta externa. Potente pero potencialmente lenta.
- **CTE (`WITH ... AS`):** alternativa a subconsultas en `FROM`; más legible para lógica compleja.
- `EXISTS` es generalmente más rápido que `IN` para subconsultas correlacionadas, porque el motor puede frenar al primer match.
- Ni `NOT IN` ni `NOT EXISTS` son siempre mejores. Conocé ambos y elegí según el contexto.

---

⬅ [Anterior: 5.3 Joins — combinar tablas](03-joins-combinar-tablas.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.5 Funciones y expresiones](05-funciones-y-expresiones.md)

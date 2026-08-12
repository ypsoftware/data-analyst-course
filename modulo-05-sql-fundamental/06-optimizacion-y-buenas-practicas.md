# 5.6: Optimización y buenas prácticas

**Concepto:** escribir consultas que no solo devuelvan el resultado correcto, sino que lo hagan rápido y sean fáciles de leer, mantener y depurar.

> ⬅ [Anterior: 5.5 Funciones y expresiones](05-funciones-y-expresiones.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.7 Práctica — ejercicios SQL](07-practica-ejercicios-sql.md)

---

## ¿Por qué optimizar?

Una consulta que tarda 50 milisegundos contra 1.000 filas puede tardar 5 minutos contra 10 millones. La diferencia entre ambas no es solo paciencia: en un dashboard que ejecuta 20 consultas al cargar, 5 minutos se convierten en pesadilla. En un proceso batch que corre cada hora, una consulta lenta puede encimar ejecuciones y tumbar el servidor.

Optimizar no es "escribir código críptico para arañar milisegundos". Es entender cómo piensa el motor de base de datos y darle las condiciones para que trabaje eficientemente. La buena noticia: el 80% de las mejoras vienen de aplicar 5 principios simples.

---

## Índices: el atajo que acelera todo

### El problema sin índices

Imaginá una guía telefónica de 500.000 nombres. Si querés encontrar "Gómez, María" y las páginas no están en orden alfabético, tenés que leer las 500.000 entradas una por una. Eso se llama **full table scan** (barrido completo de tabla), y es la operación más costosa de una base de datos.

Un **índice** es como el orden alfabético de la guía: una estructura auxiliar que el motor consulta primero para saber exactamente dónde está lo que buscás, sin recorrer toda la tabla.

### Crear un índice

```sql
-- Índice sobre una columna
CREATE INDEX idx_customers_ciudad ON customers(ciudad);

-- Índice sobre múltiples columnas (índice compuesto)
CREATE INDEX idx_orders_cliente_fecha ON orders(customer_id, fecha);
```

A partir de ese momento, las consultas que filtran por `ciudad` o que unen por `customer_id` se aceleran drásticamente.

### ¿Cuándo indexar?

Creá índices para:
- **Claves primarias:** automáticamente indexadas por todo motor.
- **Claves foráneas:** las columnas que usás en `JOIN`.
- **Columnas que aparecen en `WHERE` con frecuencia.**
- **Columnas que usás en `ORDER BY` o `GROUP BY`** sobre tablas grandes.

No indexes:
- **Tablas chicas** (menos de unos pocos miles de filas): el full table scan es más rápido que mantener un índice.
- **Columnas con poca variedad de valores** (ej: una columna `genero` con solo `'M'`, `'F'` y `'Otro'`). El índice no reduce mucho la búsqueda.
- **Tablas con muchas inserciones/actualizaciones/eliminaciones:** cada modificación tiene que actualizar también los índices, y eso tiene costo.

### El costo de los índices

Un índice **acelera lecturas** pero **frena escrituras**. Cada `INSERT`, `UPDATE` o `DELETE` sobre una tabla indexada obliga al motor a actualizar también el índice. En una tabla de log que recibe 10.000 inserciones por minuto, demasiados índices pueden degradar el rendimiento en vez de mejorarlo.

> Regla de oro: indexá lo que consultás con frecuencia. No indexés "por las dudas". Medí el impacto.

### Índices compuestos

Cuando filtrás por múltiples columnas juntas, un índice compuesto es más eficiente que varios índices individuales:

```sql
-- Consulta frecuente
SELECT * FROM orders
WHERE customer_id = 5 AND fecha >= '2025-01-01';

-- Índice pensado para esta consulta (customer_id primero, fecha después)
CREATE INDEX idx_orders_cust_date ON orders(customer_id, fecha);
```

El orden de las columnas en el índice importa. Un índice sobre `(customer_id, fecha)` sirve para búsquedas por `customer_id` solo, pero **no** sirve para búsquedas por `fecha` solo. Si también buscás por fecha sola, necesitás otro índice. Por eso los índices se diseñan observando los patrones de consulta reales, no adivinando.

---

## EXPLAIN: ver cómo piensa el motor

`EXPLAIN` (o `EXPLAIN QUERY PLAN` en SQLite) te muestra el plan de ejecución: qué operaciones va a hacer el motor para resolver tu consulta, en qué orden, y qué índices va a usar.

### SQLite: EXPLAIN QUERY PLAN

```sql
EXPLAIN QUERY PLAN
SELECT c.nombre, SUM(o.monto) AS total
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.fecha >= '2025-01-01'
GROUP BY c.customer_id, c.nombre
ORDER BY total DESC;
```

El resultado en SQLite se ve más o menos así:

```
SCAN orders USING INDEX idx_orders_fecha
SEARCH customers USING INTEGER PRIMARY KEY (rowid=?)
USE TEMP B-TREE FOR ORDER BY
```

Lectura:
- Primero barre `orders` usando el índice `idx_orders_fecha` (bien, está usando un índice).
- Para cada fila de `orders`, busca el cliente correspondiente en `customers` por clave primaria (bien, eso es rápido).
- Para el `ORDER BY`, necesita una estructura temporal (menos ideal, pero aceptable).

### PostgreSQL: EXPLAIN ANALYZE

```sql
EXPLAIN ANALYZE
SELECT c.nombre, SUM(o.monto)
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.nombre;
```

`ANALYZE` ejecuta la consulta de verdad y reporta tiempos reales:

```
HashAggregate  (cost=1.15..1.20 rows=5 width=64) (actual time=0.045..0.048 rows=3 loops=1)
  ->  Hash Join  (cost=0.25..1.05 rows=7 width=64) (actual time=0.020..0.035 rows=7 loops=1)
        ->  Seq Scan on customers c  (cost=0.00..0.70 rows=7 width=64)
        ->  Hash  (cost=0.18..0.18 rows=7 width=72)
              ->  Seq Scan on orders o  (cost=0.00..0.18 rows=7 width=72)
```

Interpretación:
- `Seq Scan`: barrido secuencial (sin índice). Para tablas chicas es lo correcto.
- `Hash Join`: el motor decidió usar un algoritmo de hash para el JOIN.
- `cost`: costo estimado en unidades arbitrarias del motor.
- `actual time`: tiempo real de ejecución.

### Cómo usar EXPLAIN para mejorar

1. Ejecutá `EXPLAIN` sobre tu consulta.
2. Buscá `SCAN TABLE` (SQLite) o `Seq Scan` (PostgreSQL) sobre tablas grandes.
3. Si una tabla tiene millones de filas y está haciendo `Seq Scan`, necesita un índice.
4. Creá el índice y volvé a ejecutar `EXPLAIN`. Deberías ver `SEARCH` o `Index Scan` en su lugar.
5. Compará los tiempos con `ANALYZE`.

---

## Buenas prácticas de escritura

### 1. Especificá columnas, no uses `*`

```sql
-- ❌
SELECT * FROM customers;

-- ✅
SELECT customer_id, nombre, ciudad FROM customers;
```

Razones: (1) menos datos transferidos, (2) si alguien agrega columnas a la tabla tu consulta no cambia, (3) quien lee la consulta sabe exactamente qué datos esperás.

### 2. Usá alias de tabla significativos

```sql
-- ❌ Alias de una letra sin criterio
SELECT a.nombre, b.cantidad FROM tabla_a a JOIN tabla_b b ON a.id = b.aid;

-- ✅ Alias mnemotécnicos
SELECT c.nombre, oi.cantidad
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id;

-- En consultas cortas, una letra está bien si es obvia:
SELECT c.nombre, o.monto FROM customers c JOIN orders o ON c.customer_id = o.customer_id;
```

### 3. Formateá la consulta en múltiples líneas

```sql
-- ❌ Ilegible
SELECT c.nombre, o.monto, o.fecha FROM customers c JOIN orders o ON c.customer_id=o.customer_id WHERE o.fecha>='2025-01-01' ORDER BY o.monto DESC LIMIT 10;

-- ✅ Cada cláusula en su línea
SELECT c.nombre, o.monto, o.fecha
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.fecha >= '2025-01-01'
ORDER BY o.monto DESC
LIMIT 10;
```

En una consulta de 20 líneas con 4 JOINs, el formato es la diferencia entre entenderla en 10 segundos o en 5 minutos.

### 4. Preferí JOIN explícito sobre JOIN implícito

```sql
-- ❌ JOIN implícito (estilo antiguo, evitalo)
SELECT c.nombre, o.monto
FROM customers c, orders o
WHERE c.customer_id = o.customer_id;

-- ✅ JOIN explícito
SELECT c.nombre, o.monto
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id;
```

El JOIN explícito separa claramente **qué tablas se cruzan** (`JOIN ... ON`) de **qué filas se filtran** (`WHERE`). En el implícito, todo se mezcla en el `WHERE`.

### 5. Filtra temprano con WHERE

Antes de hacer un JOIN sobre una tabla de 10 millones de filas, reducí el conjunto con `WHERE` si es posible:

```sql
-- ✅ Filtra orders antes de joinear, no después
SELECT c.nombre, o.monto
FROM customers c
JOIN (
    SELECT customer_id, monto
    FROM orders
    WHERE fecha >= '2025-01-01'   -- Filtro aplicado ANTES del JOIN
) o ON c.customer_id = o.customer_id;
```

Aunque muchos motores modernos reordenan automáticamente las operaciones para optimizar, ser explícito no hace daño y a veces ayuda.

### 6. Cuidado con funciones en WHERE

Aplicar una función a una columna en el `WHERE` puede impedir que el motor use un índice sobre esa columna:

```sql
-- ❌ La función UPPER() sobre ciudad puede anular el uso del índice
SELECT * FROM customers WHERE UPPER(ciudad) = 'ASUNCIÓN';

-- ✅ Mejor: comparar directamente si los datos ya están normalizados
SELECT * FROM customers WHERE ciudad = 'Asunción';
```

Si necesitás buscar sin distinguir mayúsculas y tenés un motor que lo soporta, usá `ILIKE` (PostgreSQL) o creá un índice funcional.

### 7. Preferí EXISTS sobre IN para subconsultas correlacionadas

```sql
-- EXISTS: el motor puede detenerse al primer match
SELECT nombre FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id);

-- IN: el motor debe evaluar la subconsulta entera (en teoría)
SELECT nombre FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders);
```

En la práctica, muchos motores modernos optimizan `IN` para que sea tan eficiente como `EXISTS`. Pero `EXISTS` expresa mejor la intención: "¿existe al menos un pedido para este cliente?".

### 8. Limitá los resultados mientras desarrollás

```sql
-- Durante el desarrollo, LIMIT evita saturar tu cliente y el servidor
SELECT * FROM orders LIMIT 100;
```

Cuando estés depurando una consulta sobre datos reales, `LIMIT` es tu amigo. Nada peor que lanzar un `SELECT * FROM tabla_gigante` y quedarte mirando la pantalla 10 minutos.

---

## Transacciones: todo o nada

Aunque como analista rara vez vas a modificar datos, entender las transacciones te ayuda a entender por qué tu consulta a veces tiene que esperar.

Una **transacción** es un conjunto de operaciones que se ejecutan como una unidad indivisible. Se rige por las propiedades **ACID**:

| Propiedad | Significado |
|---|---|
| **A**tomicity | Todo el bloque se ejecuta por completo o no se ejecuta nada. |
| **C**onsistency | La base de datos pasa de un estado válido a otro estado válido. |
| **I**solation | Las transacciones concurrentes no se interfieren entre sí. |
| **D**urability | Una vez confirmada (`COMMIT`), la transacción sobrevive a caídas del sistema. |

```sql
BEGIN TRANSACTION;

UPDATE accounts SET balance = balance - 500 WHERE account_id = 10;
UPDATE accounts SET balance = balance + 500 WHERE account_id = 20;

COMMIT;   -- Si todo salió bien, confirmo los cambios
-- o
ROLLBACK; -- Si algo falló, deshago todo
```

Si la segunda actualización falla (ej: `account_id = 20` no existe), el `ROLLBACK` deshace también la primera. Sin transacciones, la plata desaparecería de la cuenta 10 pero nunca llegaría a la 20.

---

## Resumen de buenas prácticas

| Práctica | Por qué |
|---|---|
| No usar `SELECT *` | Menos datos, más claridad, código más estable |
| Formatear consultas en múltiples líneas | Legibilidad |
| Usar alias significativos | Legibilidad |
| JOIN explícito (`JOIN ... ON`) | Separa unión de filtro |
| Indexar columnas de JOIN y WHERE | Velocidad |
| `EXPLAIN` antes de optimizar | No adivinar, medir |
| Filtrar temprano con WHERE | Reduce datos antes de operaciones costosas |
| `LIMIT` durante desarrollo | No saturar el servidor |
| Evitar funciones sobre columnas en WHERE | Permite usar índices |
| Preferir `EXISTS` sobre `IN` para subconsultas correlacionadas | Eficiencia potencial |

---

## Resumen

- Un **índice** es una estructura auxiliar que acelera búsquedas, JOINs y ordenamientos. Se crea con `CREATE INDEX`. Indexá columnas de `WHERE` y `JOIN`, pero no indexes todo: cada índice frena las escrituras.
- **EXPLAIN** (o `EXPLAIN QUERY PLAN`) te muestra cómo el motor planea ejecutar tu consulta. Usalo para detectar full table scans y verificar que los índices se estén usando.
- **Formato de consulta:** una cláusula por línea, alias significativos, JOIN explícito, sin `SELECT *`. Tu yo del futuro lo agradece.
- **Funciones en WHERE** pueden deshabilitar el uso de índices. Si necesitás `UPPER(ciudad) = 'ASUNCIÓN'`, considerá normalizar los datos al insertar.
- Las **transacciones** garantizan atomicidad con `BEGIN`, `COMMIT` y `ROLLBACK`. Como analista rara vez las escribís, pero entenderlas ayuda a entender bloqueos y tiempos de espera.

---

⬅ [Anterior: 5.5 Funciones y expresiones](05-funciones-y-expresiones.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.7 Práctica — ejercicios SQL](07-practica-ejercicios-sql.md)

# 5.2: Agregaciones y agrupamientos

**Concepto:** resumir conjuntos de datos con funciones que calculan totales, promedios, conteos y extremos — y agrupar esos cálculos por categoría para responder preguntas de negocio.

> ⬅ [Anterior: 5.1 Fundamentos de SQL](01-fundamentos-de-sql.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.3 Joins — combinar tablas](03-joins-combinar-tablas.md)

---

## ¿Por qué agregar?

Hasta ahora nuestras consultas devolvían filas individuales: "dame los clientes de Asunción", "dame los pedidos de marzo". Pero un gerente nunca pregunta eso. Un gerente pregunta:

- "¿Cuánto vendimos en marzo?"
- "¿Cuál es el ticket promedio por sucursal?"
- "¿Cuántos clientes nuevos tuvimos este mes?"

Todas estas preguntas requieren **resumir** muchas filas en un solo número. Para eso existen las funciones de agregación.

---

## Las cinco funciones de agregación

### COUNT: contar filas

`COUNT` te dice *cuántas* filas cumplen una condición. Es la función más usada en análisis.

```sql
-- ¿Cuántos clientes hay en total?
SELECT COUNT(*) FROM customers;
-- Resultado: 7
```

`COUNT(*)` cuenta todas las filas, incluyendo las que tienen `NULL`. `COUNT(columna)` cuenta solo las filas donde esa columna **no** es `NULL`:

```sql
-- Si algunos clientes no tienen teléfono registrado (NULL)
SELECT COUNT(*) FROM customers;         -- 7 (todas las filas)
SELECT COUNT(telefono) FROM customers;   -- 5 (solo los que tienen teléfono)
```

`COUNT(DISTINCT columna)` cuenta cuántos **valores distintos** hay en una columna:

```sql
-- ¿En cuántas ciudades distintas tengo clientes?
SELECT COUNT(DISTINCT ciudad) FROM customers;
-- Resultado: 4 (Asunción, Encarnación, Ciudad del Este, Luque)
```

### SUM: sumar valores

`SUM` totaliza los valores de una columna numérica.

```sql
-- ¿Cuánto facturamos en total?
SELECT SUM(monto) FROM orders;
-- Resultado: 1905.00
```

`SUM` ignora los `NULL`. Si todas las filas tienen `NULL` en esa columna, devuelve `NULL`.

### AVG: calcular el promedio

`AVG` calcula la media aritmética de una columna numérica.

```sql
-- ¿Cuál es el monto promedio de los pedidos?
SELECT AVG(monto) FROM orders;
-- Resultado: 272.14
```

Al igual que `SUM`, `AVG` ignora los `NULL`. Internamente, `AVG` es `SUM(columna) / COUNT(columna)`, no `SUM(columna) / COUNT(*)`. La diferencia importa cuando hay `NULL`.

### MIN y MAX: los extremos

`MIN` devuelve el valor más chico; `MAX`, el más grande.

```sql
SELECT MIN(monto) AS monto_minimo, MAX(monto) AS monto_maximo
FROM orders;
-- Resultado: 95.00 | 500.00
```

Funcionan con números, fechas (`MIN(fecha)` = la fecha más antigua) y texto (`MIN(nombre)` = el primer nombre alfabéticamente).

### Combinar varias funciones

Podés usar varias funciones en la misma consulta:

```sql
SELECT
    COUNT(*)   AS total_pedidos,
    SUM(monto) AS facturacion_total,
    AVG(monto) AS ticket_promedio,
    MIN(monto) AS pedido_minimo,
    MAX(monto) AS pedido_maximo
FROM orders;
```

Resultado:

| total_pedidos | facturacion_total | ticket_promedio | pedido_minimo | pedido_maximo |
|---|---|---|---|---|
| 7 | 1905.00 | 272.14 | 95.00 | 500.00 |

> Usá **alias** (`AS nombre`) para darle nombre a las columnas calculadas. Si no lo hacés, el resultado muestra nombres como `SUM(monto)` que son difíciles de leer.

---

## Agrupar con GROUP BY

Las funciones de agregación solas resumen **toda** la tabla. Pero casi siempre queremos el resumen **por categoría**: ventas por sucursal, clientes por ciudad, pedidos por mes.

`GROUP BY` divide la tabla en grupos y aplica las funciones de agregación **a cada grupo por separado**.

```sql
SELECT ciudad, COUNT(*) AS total_clientes
FROM customers
GROUP BY ciudad;
```

Resultado:

| ciudad | total_clientes |
|---|---|
| Asunción | 3 |
| Encarnación | 2 |
| Ciudad del Este | 1 |
| Luque | 1 |

Lo que hace el motor:
1. Agrupa las filas que tienen la misma ciudad.
2. Para cada grupo, cuenta cuántas filas hay (`COUNT(*)`).
3. Devuelve una fila por grupo.

### Agrupar por varias columnas

Podés agrupar por más de una columna. El motor crea un grupo por cada **combinación única** de valores:

```sql
-- Cantidad de pedidos por cliente y por mes
SELECT
    customer_id,
    strftime('%Y-%m', fecha) AS mes,
    COUNT(*) AS pedidos_por_mes
FROM orders
GROUP BY customer_id, strftime('%Y-%m', fecha)
ORDER BY customer_id, mes;
```

Cada combinación de `customer_id` y `mes` forma un grupo. Si un cliente compró en marzo y en abril, genera dos filas en el resultado.

### Regla de oro del GROUP BY

**Toda columna en el `SELECT` que no esté dentro de una función de agregación DEBE aparecer en el `GROUP BY`.**

```sql
-- ❌ ERROR: 'ciudad' no está en GROUP BY ni en función de agregación
SELECT ciudad, COUNT(*) FROM customers;

-- ✅ CORRECTO
SELECT ciudad, COUNT(*) FROM customers GROUP BY ciudad;
```

¿Por qué? Si no agrupás por ciudad, el motor no sabe *cuál* ciudad mostrar al lado del `COUNT(*)`, porque hay varias ciudades distintas. Agrupando por ciudad, cada grupo tiene una sola ciudad y el resultado es inequívoco.

> SQLite es permisivo con esta regla (no da error, pero el resultado puede ser impredecible). PostgreSQL y la mayoría de los motores te dan error. Acostumbrate a cumplir la regla siempre.

---

## Filtrar grupos con HAVING

`WHERE` filtra **filas** antes de agrupar. `HAVING` filtra **grupos** después de agrupar. Son complementarios, no intercambiables.

```sql
-- ¿En qué ciudades tengo más de 1 cliente?
SELECT ciudad, COUNT(*) AS total
FROM customers
GROUP BY ciudad
HAVING COUNT(*) > 1;
```

Resultado:

| ciudad | total |
|---|---|
| Asunción | 3 |
| Encarnación | 2 |

### WHERE vs. HAVING: la diferencia práctica

```sql
-- Caso A: WHERE filtra filas antes de contar
-- "¿Cuántos clientes se registraron desde 2025, por ciudad?"
SELECT ciudad, COUNT(*) AS nuevos
FROM customers
WHERE fecha_registro >= '2025-01-01'
GROUP BY ciudad;

-- Caso B: HAVING filtra grupos después de contar
-- "¿En qué ciudades tengo más de 1 cliente (sin importar la fecha)?"
SELECT ciudad, COUNT(*) AS total
FROM customers
GROUP BY ciudad
HAVING COUNT(*) > 1;
```

Pensalo así:
- `WHERE` = "no me traigas esas filas para nada, no quiero ni verlas".
- `HAVING` = "agrupá todo, contame, y después mostrame solo los grupos que cumplen esta condición".

### WHERE y HAVING juntos

Podés usar ambos en la misma consulta:

```sql
-- "¿En qué ciudades tengo más de 1 cliente NUEVO (registrado en 2025)?"
SELECT ciudad, COUNT(*) AS nuevos
FROM customers
WHERE fecha_registro >= '2025-01-01'  -- Filtra filas: solo clientes 2025
GROUP BY ciudad
HAVING COUNT(*) > 1;                   -- Filtra grupos: solo ciudades con 2+
```

El orden de ejecución es:
1. `FROM` — leer la tabla
2. `WHERE` — descartar filas que no cumplen
3. `GROUP BY` — armar los grupos
4. `HAVING` — descartar grupos que no cumplen
5. `SELECT` — elegir columnas y calcular alias
6. `ORDER BY` — ordenar
7. `LIMIT` — recortar

---

## Ejemplos de negocio

Usemos las tablas de ejemplo de la sección anterior:

### Ejemplo 1: Ticket promedio por ciudad

¿En qué ciudad los clientes gastan más en promedio?

```sql
SELECT c.ciudad, AVG(o.monto) AS ticket_promedio
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.ciudad
ORDER BY ticket_promedio DESC;
```

(No te preocupes por el `JOIN` ahora — lo cubrimos en detalle en la sección 5.3.)

### Ejemplo 2: Clientes frecuentes

¿Qué clientes hicieron más de un pedido?

```sql
SELECT customer_id, COUNT(*) AS total_pedidos
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY total_pedidos DESC;
```

### Ejemplo 3: Meses con facturación arriba de 300

```sql
SELECT strftime('%Y-%m', fecha) AS mes, SUM(monto) AS facturacion
FROM orders
GROUP BY mes
HAVING SUM(monto) > 300
ORDER BY mes;
```

### Ejemplo 4: Participación porcentual

¿Qué porcentaje de los pedidos corresponde a cada ciudad?

```sql
SELECT
    ciudad,
    COUNT(*) AS pedidos,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 1) AS porcentaje
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
GROUP BY ciudad
ORDER BY pedidos DESC;
```

> `* 100.0` en vez de `* 100`: en SQL, si dividís dos enteros (`5 / 2`), algunos motores devuelven un entero (`2`, no `2.5`). Multiplicar por `100.0` (un decimal) fuerza que el cálculo sea decimal y no pierda precisión.

---

## NULL en agregaciones

Todas las funciones de agregación excepto `COUNT(*)` **ignoran los `NULL`**. Esto tiene consecuencias prácticas.

```sql
-- Tabla: scores
-- | student_id | score |
-- | 1          | 85    |
-- | 1          | NULL  |
-- | 1          | 92    |

SELECT AVG(score) FROM scores WHERE student_id = 1;
-- Resultado: 88.5 (promedio de 85 y 92, ignoró el NULL)

SELECT COUNT(*) FROM scores WHERE student_id = 1;
-- Resultado: 3 (cuenta todas las filas, incluso la que tiene NULL)

SELECT COUNT(score) FROM scores WHERE student_id = 1;
-- Resultado: 2 (solo filas donde score NO es NULL)
```

Si querés tratar los `NULL` como cero en una suma, usá `COALESCE`:

```sql
SELECT SUM(COALESCE(score, 0)) FROM scores;
-- Si score es NULL, usa 0 en su lugar
```

`COALESCE` lo veremos en detalle en la sección 5.5.

### El caso especial de COUNT(*)

`COUNT(*)` cuenta **todas** las filas, haya o no `NULL`. Es la única función de agregación que no ignora `NULL`. Internamente, `COUNT(*)` cuenta filas, no valores.

`COUNT(columna)` cuenta valores no nulos en esa columna.

`COUNT(1)` es equivalente a `COUNT(*)`: el `1` es una constante que siempre tiene valor, así que cuenta todas las filas. Por convención usamos `COUNT(*)`: es más claro en su intención.

---

## Agregar sin agrupar: un caso especial

Si usás funciones de agregación **sin** `GROUP BY`, el resultado es una sola fila con el resumen de toda la tabla:

```sql
SELECT COUNT(*), AVG(monto), SUM(monto) FROM orders;
-- Resultado: 7 | 272.14 | 1905.00
```

Pero si mezclás una columna sin agregar con funciones de agregación y no usás `GROUP BY`:

```sql
-- ❌ En la mayoría de motores esto da ERROR
SELECT customer_id, COUNT(*) FROM orders;
```

En SQLite esto **no** da error, pero el resultado es impredecible: SQLite elige un `customer_id` arbitrario de todas las filas y lo muestra al lado del `COUNT(*)`. No hagas esto. Si vas a agregar, agrupá.

---

## Resumen

| Función | Qué hace | Ignora NULL? |
|---|---|---|
| `COUNT(*)` | Cuenta filas | No |
| `COUNT(col)` | Cuenta valores no nulos | Sí |
| `COUNT(DISTINCT col)` | Cuenta valores distintos no nulos | Sí |
| `SUM(col)` | Suma valores numéricos | Sí |
| `AVG(col)` | Promedio de valores numéricos | Sí |
| `MIN(col)` / `MAX(col)` | Valor mínimo / máximo | Sí |

- `GROUP BY` divide la tabla en grupos y aplica las agregaciones a cada grupo.
- `HAVING` filtra grupos después de agrupar; `WHERE` filtra filas antes de agrupar.
- Toda columna en el `SELECT` que no esté agregada debe aparecer en el `GROUP BY`.
- Las agregaciones ignoran `NULL`, excepto `COUNT(*)`.
- Para dividir sin perder decimales, multiplicá por `100.0` en vez de `100`.

---

⬅ [Anterior: 5.1 Fundamentos de SQL](01-fundamentos-de-sql.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.3 Joins — combinar tablas](03-joins-combinar-tablas.md)

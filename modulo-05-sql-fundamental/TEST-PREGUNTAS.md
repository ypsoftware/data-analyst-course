# Test de autoevaluación — Módulo 5: SQL fundamental

> ⬅ [Volver a 5.7: Práctica — ejercicios SQL](07-practica-ejercicios-sql.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

**Instrucciones:** elegí la mejor respuesta para cada pregunta. Hay una sola respuesta correcta. Al finalizar, compará con `TEST-RESPUESTAS.md`. Si fallás una pregunta, volvé a la sección indicada antes de avanzar.

---

**1.** (Sección 5.1) ¿Cuál es la función de una clave foránea (foreign key)?

A) Identificar inequívocamente cada fila de una tabla.
B) Acelerar las consultas sobre la columna indexada.
C) Referenciar la clave primaria de otra tabla para establecer una relación entre ambas.
D) Garantizar que una columna no contenga valores nulos.

---

**2.** (Sección 5.1) Dada la consulta `SELECT nombre, ciudad FROM customers WHERE ciudad = 'Asunción' ORDER BY nombre DESC LIMIT 5`, ¿en qué orden ejecuta el motor estas operaciones?

A) SELECT → FROM → WHERE → ORDER BY → LIMIT
B) WHERE → FROM → SELECT → ORDER BY → LIMIT
C) FROM → WHERE → ORDER BY → SELECT → LIMIT
D) FROM → WHERE → SELECT → ORDER BY → LIMIT

---

**3.** (Sección 5.1) ¿Qué devuelve esta consulta?

```sql
SELECT * FROM orders WHERE monto BETWEEN 100 AND 200;
```

A) Pedidos con monto mayor a 100 y menor a 200 (excluye los extremos).
B) Pedidos con monto mayor o igual a 100 y menor o igual a 200 (incluye los extremos).
C) Pedidos con monto exactamente igual a 100 o 200.
D) Pedidos con monto entre 101 y 199.

---

**4.** (Sección 5.1) ¿Cuál de estas consultas encuentra clientes cuyo nombre empieza con "Mar"?

A) `SELECT * FROM customers WHERE nombre = 'Mar%';`
B) `SELECT * FROM customers WHERE nombre LIKE 'Mar%';`
C) `SELECT * FROM customers WHERE nombre LIKE '%Mar';`
D) `SELECT * FROM customers WHERE nombre HAS 'Mar';`

---

**5.** (Sección 5.2) ¿Cuál es la diferencia entre `WHERE` y `HAVING`?

A) `WHERE` filtra filas antes de agrupar; `HAVING` filtra grupos después de agrupar.
B) `WHERE` filtra grupos; `HAVING` filtra filas.
C) No hay diferencia: son intercambiables.
D) `WHERE` funciona solo con textos; `HAVING` solo con números.

---

**6.** (Sección 5.2) ¿Qué consulta cuenta correctamente cuántos clientes hay por ciudad, mostrando solo ciudades con más de 2 clientes?

A) `SELECT ciudad, COUNT(*) FROM customers WHERE COUNT(*) > 2 GROUP BY ciudad;`
B) `SELECT ciudad, COUNT(*) FROM customers GROUP BY ciudad HAVING COUNT(*) > 2;`
C) `SELECT ciudad, COUNT(*) FROM customers HAVING COUNT(*) > 2 GROUP BY ciudad;`
D) `SELECT ciudad, COUNT(*) FROM customers GROUP BY ciudad WHERE COUNT(*) > 2;`

---

**7.** (Sección 5.2) ¿Por qué `COUNT(*)` y `COUNT(columna)` pueden dar resultados distintos?

A) Porque `COUNT(*)` es más rápido y trunca el resultado.
B) Porque `COUNT(columna)` solo cuenta filas donde la columna no es `NULL`; `COUNT(*)` cuenta todas las filas.
C) Porque `COUNT(*)` solo funciona con claves primarias.
D) Porque `COUNT(*)` redondea hacia arriba y `COUNT(columna)` hacia abajo.

---

**8.** (Sección 5.2) En la consulta `SELECT ciudad, AVG(edad) FROM clientes GROUP BY ciudad`, ¿qué columna(s) deben aparecer en `GROUP BY`?

A) Solo `AVG(edad)`, porque es la función de agregación.
B) Todas las columnas mencionadas en el `SELECT`.
C) Solo las columnas del `SELECT` que no están dentro de una función de agregación — en este caso, `ciudad`.
D) Ninguna; `GROUP BY` es opcional si usás `AVG`.

---

**9.** (Sección 5.3) Un analista quiere obtener **todos** los clientes junto con sus pedidos, incluso aquellos clientes que nunca compraron. ¿Qué JOIN debe usar?

A) `INNER JOIN`
B) `LEFT JOIN` (clientes a la izquierda, pedidos a la derecha)
C) `RIGHT JOIN` (clientes a la izquierda, pedidos a la derecha)
D) `CROSS JOIN`

---

**10.** (Sección 5.3) ¿Qué consulta encuentra los clientes que NUNCA hicieron un pedido?

A) `SELECT * FROM customers WHERE customer_id IN (SELECT customer_id FROM orders);`
B) `SELECT c.* FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;`
C) `SELECT c.* FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id WHERE o.order_id IS NULL;`
D) `SELECT * FROM customers WHERE customer_id NOT EXISTS;`

---

**11.** (Sección 5.3) ¿Qué pasa si hacés un `INNER JOIN` entre `customers` (7 filas) y `orders` (10 filas) sobre `customer_id`, y resulta que 2 clientes no tienen pedidos y 1 pedido pertenece a un cliente que ya no existe en la tabla `customers`?

A) El resultado tiene 17 filas.
B) El resultado tiene exactamente 9 filas (los 10 pedidos menos el que no tiene cliente).
C) El resultado tiene exactamente 7 filas (una por cliente).
D) El resultado tiene 8 filas (las filas de clientes que coinciden con al menos un pedido, contando duplicados si un cliente tiene varios pedidos).

---

**12.** (Sección 5.4) Dadas estas dos consultas, ¿cuál es verdadera?

Consulta A:
```sql
SELECT nombre FROM customers
WHERE customer_id IN (SELECT customer_id FROM orders WHERE monto > 300);
```
Consulta B:
```sql
SELECT c.nombre FROM customers c
WHERE EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.customer_id AND o.monto > 300);
```

A) A y B son equivalentes y devuelven lo mismo.
B) A devuelve más filas que B.
C) B devuelve más filas que A.
D) A es siempre más rápida que B.

---

**13.** (Sección 5.4) Una subconsulta en `SELECT` que devuelve más de una fila...

A) ...funciona correctamente: SQL promedia los valores automáticamente.
B) ...produce un error, porque una subconsulta en `SELECT` debe ser escalar (devolver un solo valor).
C) ...devuelve solo la primera fila y omite las demás.
D) ...concatena todos los valores en un solo texto.

---

**14.** (Sección 5.4) ¿Qué es una subconsulta correlacionada?

A) Una subconsulta que usa `JOIN` en vez de `WHERE`.
B) Una subconsulta que referencia una columna de la consulta externa y se ejecuta una vez por cada fila de esta.
C) Una subconsulta que devuelve el mismo resultado sin importar la consulta externa.
D) Una subconsulta que calcula una correlación estadística.

---

**15.** (Sección 5.5) ¿Qué devuelve esta consulta?

```sql
SELECT COALESCE(email, 'Sin email') FROM clientes WHERE cliente_id = 6;
```

(Asumí que el cliente 6 tiene `email IS NULL`.)

A) `NULL`
B) Un error, porque `COALESCE` no acepta texto como segundo argumento.
C) `'Sin email'`
D) El string vacío `''`.

---

**16.** (Sección 5.5) ¿Qué hace esta consulta?

```sql
SELECT
    COUNT(CASE WHEN monto > 1000 THEN 1 END) AS cantidad_grandes,
    COUNT(CASE WHEN monto <= 1000 THEN 1 END) AS cantidad_chicas
FROM ventas;
```

A) Suma los montos en dos categorías.
B) Cuenta cuántas ventas hay en cada categoría de monto (grandes y chicas).
C) Da error, porque no se puede usar `CASE` dentro de `COUNT`.
D) Filtra las ventas grandes y chicas y las muestra por separado.

---

**17.** (Sección 5.5) En SQLite, ¿qué consulta extrae correctamente el año de una columna `fecha` que contiene valores como `'2025-03-15'`?

A) `SELECT YEAR(fecha) FROM ventas;`
B) `SELECT EXTRACT(YEAR FROM fecha) FROM ventas;`
C) `SELECT strftime('%Y', fecha) FROM ventas;`
D) `SELECT fecha.year FROM ventas;`

---

**18.** (Sección 5.5) ¿Cuál es el error en esta consulta?

```sql
SELECT nombre, monto,
    CASE
        WHEN monto > 500 THEN 'Alto'
        WHEN monto > 200 THEN 'Medio'
        ELSE 'Bajo'
    END AS categoria
FROM ventas;
```

A) `CASE` no puede usarse en un `SELECT` — solo en `WHERE`.
B) No tiene error. Clasifica correctamente en 'Alto', 'Medio' y 'Bajo'.
C) Las condiciones están invertidas: un monto de 600 caería en 'Medio'.
D) Falta un `END CASE` en vez de `END`.

---

**19.** (Sección 5.6) ¿Cuál es la función principal de un índice en una base de datos?

A) Garantizar que los datos no tengan valores duplicados.
B) Reducir el espacio en disco que ocupa una tabla.
C) Acelerar las consultas evitando que el motor recorra toda la tabla.
D) Comprimir los datos para transferencias más rápidas.

---

**20.** (Sección 5.6) ¿Por qué no conviene indexar todas las columnas de una tabla?

A) Porque los índices no funcionan con más de 3 columnas.
B) Porque cada `INSERT`, `UPDATE` o `DELETE` tiene que actualizar también los índices, y eso tiene costo de escritura.
C) Porque SQLite no soporta más de 5 índices por tabla.
D) Porque los índices ocupan más espacio que la tabla misma y generan backups imposibles de manejar.

---

**21.** (Sección 5.6) ¿Qué muestra el comando `EXPLAIN QUERY PLAN` en SQLite?

A) Los datos que va a devolver la consulta, en formato de tabla.
B) La estrategia que el motor usará para ejecutar la consulta (scans, índices, orden de operaciones).
C) Una lista de errores de sintaxis en la consulta.
D) El tiempo exacto que tardó la consulta en ejecutarse.

---

**22.** (Sección 5.3 y 5.4) Un analista quiere el total gastado por cada cliente. La tabla `customers` tiene 100 filas, y la tabla `orders` 5000 filas. ¿Cuál de estas dos estrategias es preferible y por qué?

Estrategia A:
```sql
SELECT c.nombre,
    (SELECT SUM(o.monto) FROM orders o WHERE o.customer_id = c.customer_id) AS total
FROM customers c;
```

Estrategia B:
```sql
SELECT c.nombre, SUM(o.monto) AS total
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.nombre;
```

A) La estrategia A es mejor porque evita el JOIN, que siempre es lento.
B) La estrategia B es mejor porque la subconsulta en A se ejecuta 100 veces (una por cliente), mientras que B agrupa en una sola pasada.
C) Ambas son igualmente eficientes; es solo cuestión de gusto.
D) La estrategia A es mejor porque las subconsultas siempre son más rápidas que los JOINs.

---

**23.** (Sección 5.1, 5.2, 5.3) ¿Qué consulta muestra la facturación total por ciudad, ordenada de mayor a menor, incluyendo ciudades donde no hubo ventas (mostrando $0)?

A) `SELECT c.ciudad, SUM(o.monto) AS total FROM customers c JOIN orders o ON c.customer_id = o.customer_id GROUP BY c.ciudad ORDER BY total DESC;`
B) `SELECT c.ciudad, SUM(o.monto) AS total FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id GROUP BY c.ciudad ORDER BY total DESC;`
C) `SELECT c.ciudad, COALESCE(SUM(o.monto), 0) AS total FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id GROUP BY c.ciudad ORDER BY total DESC;`
D) `SELECT ciudad, SUM(monto) FROM orders GROUP BY ciudad ORDER BY SUM(monto) DESC;`

---

**24.** (Sección 5.5) ¿Qué resultado produce esta consulta si `monto` es `NULL`?

```sql
SELECT NULLIF(monto, 0) FROM ventas WHERE venta_id = 999;
```

A) `0`
B) `NULL`
C) Error de división por cero.
D) El valor original de `monto` (que podría ser `NULL` si no existe `venta_id = 999`).

---

**25.** (Todas las secciones) Un gerente de Librolandia pregunta: "¿cuál es el libro más vendido en la sucursal del Shopping?" ¿Cuál es el flujo correcto para responderle?

A) `SELECT * FROM libros ORDER BY precio DESC LIMIT 1;`
B) Identificar la sucursal Shopping, unir `ventas` con `detalle_ventas` y `libros`, agrupar por libro, sumar cantidades, y ordenar descendente tomando el primero.
C) Contar cuántas ventas hubo en total y dividir por la cantidad de libros.
D) Hacer un `LEFT JOIN` entre `libros` y `detalle_ventas` y filtrar con `WHERE stock > 0`.

---

⬅ [Volver a 5.7: Práctica — ejercicios SQL](07-practica-ejercicios-sql.md) &nbsp; | &nbsp; ▶ [Ver respuestas](TEST-RESPUESTAS.md)

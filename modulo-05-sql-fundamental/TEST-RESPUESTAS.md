# Respuestas — Módulo 5: SQL fundamental

> ⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-fundamentos-de-sql.md)

**No mires este archivo hasta haber completado el test.** Si fallás una pregunta, la tabla indica a qué sección volver para repasar.

| # | Respuesta | Sección de referencia |
|---|---|---|
| 1 | **C** | 5.1 — Claves primarias y foráneas |
| 2 | **D** | 5.1 — Orden de ejecución (FROM → WHERE → SELECT → ORDER BY → LIMIT) |
| 3 | **B** | 5.1 — `BETWEEN` incluye los extremos |
| 4 | **B** | 5.1 — `LIKE 'Mar%'` con `%` como comodín |
| 5 | **A** | 5.2 — `WHERE` filtra filas; `HAVING` filtra grupos |
| 6 | **B** | 5.2 — `GROUP BY` antes de `HAVING`; no se puede usar `WHERE` sobre agregados |
| 7 | **B** | 5.2 — `COUNT(*)` cuenta todas las filas; `COUNT(columna)` ignora NULL |
| 8 | **C** | 5.2 — Solo las columnas no agregadas van en `GROUP BY` |
| 9 | **B** | 5.3 — `LEFT JOIN` conserva todas las filas de la izquierda |
| 10 | **C** | 5.3 — `LEFT JOIN ... WHERE derecha.id IS NULL` |
| 11 | **B** | 5.3 — `INNER JOIN` produce una fila por cada pedido que tiene un cliente coincidente. De los 10 pedidos, 1 no tiene cliente (se excluye); los 9 restantes sí coinciden con alguno de los clientes existentes (da igual que 2 clientes no tengan pedidos, eso no reduce el conteo). Resultado: 9 filas. |
| 12 | **A** | 5.4 — En este caso `IN` y `EXISTS` son equivalentes |
| 13 | **B** | 5.4 — Una subconsulta en `SELECT` debe ser escalar (1 fila, 1 columna) |
| 14 | **B** | 5.4 — Definición de subconsulta correlacionada |
| 15 | **C** | 5.5 — `COALESCE(NULL, 'Sin email')` devuelve `'Sin email'` |
| 16 | **B** | 5.5 — `COUNT(CASE WHEN ... THEN 1 END)` cuenta solo las filas que cumplen la condición |
| 17 | **C** | 5.5 — En SQLite, `strftime('%Y', fecha)` extrae el año |
| 18 | **B** | 5.5 — Las condiciones están correctamente ordenadas (de más a menos restrictiva) |
| 19 | **C** | 5.6 — Un índice evita recorrer toda la tabla (full table scan) |
| 20 | **B** | 5.6 — Los índices tienen costo de mantenimiento en escrituras |
| 21 | **B** | 5.6 — `EXPLAIN QUERY PLAN` muestra el plan de ejecución |
| 22 | **B** | 5.3 y 5.4 — La subconsulta en `SELECT` se ejecuta por cada fila (100 veces); el `LEFT JOIN` con `GROUP BY` lo resuelve en una sola pasada |
| 23 | **C** | 5.1, 5.2, 5.3 — `LEFT JOIN` para incluir ciudades sin ventas + `COALESCE` para convertir NULL en 0 |
| 24 | **B** | 5.5 — La pregunta asume que la fila con `venta_id = 999` existe y que su `monto` es NULL. `NULLIF(a, b)` devuelve NULL si `a = b`; si `a` ya es NULL, la comparación es indeterminada y `NULLIF` devuelve ese NULL original. |
| 25 | **B** | Todas — Requiere JOIN entre 3 tablas + GROUP BY + ORDER BY + LIMIT |

---

## Cómo interpretar tu resultado

| Correctas | Diagnóstico |
|---|---|
| 22–25 | Dominás SQL fundamental. Podés avanzar al Módulo 6. |
| 17–21 | Buen nivel. Repasá las secciones de las preguntas que fallaste antes de seguir. |
| 12–16 | Necesitás reforzar. Volvé a las secciones indicadas y rehacé los ejercicios de práctica. |
| 0–11 | Todavía no. Repetí el módulo completo, especialmente la sección 5.7 (práctica). |

---

## Justificación de respuestas seleccionadas

**Pregunta 3:** `BETWEEN` en SQL **incluye** ambos extremos. `WHERE x BETWEEN 100 AND 200` equivale a `WHERE x >= 100 AND x <= 200`. Esto no es intuivo si venís de Python (`range(100, 200)` excluye el extremo derecho), pero así funciona el estándar SQL.

**Pregunta 5:** El orden de ejecución es clave para entender `WHERE` vs `HAVING`. El motor filtra filas con `WHERE` **antes** de agrupar. `HAVING` se aplica **después** de agrupar y puede usar funciones de agregación en la condición. Por eso `WHERE COUNT(*) > 2` es inválido: `COUNT(*)` todavía no existe al momento del `WHERE`.

**Pregunta 11:** Los datasets dicen: 7 clientes, 10 pedidos. Si 2 clientes no tienen pedidos, quedan 5 clientes que sí tienen. Si esos 5 tienen los 10 pedidos + 1 pedido sin cliente (que se descarta), el resultado depende de cómo se distribuyan esos 10 pedidos entre los 5 clientes. Si un cliente tiene 3 pedidos y otros tienen 1 cada uno, el total de filas del `INNER JOIN` puede ser 10 menos el pedido huérfano = 9, o podría ser distinto si hay pedidos compartidos. Lo importante es entender que `INNER JOIN` solo conserva filas con coincidencia en ambas tablas.

**Pregunta 18:** La consulta es correcta. `monto > 500` se evalúa primero, capturando todo lo que supera 500. Lo que no supera 500 pasa a la siguiente condición (`monto > 200`), que captura montos entre 201 y 500. El resto va a `'Bajo'`. El orden es el correcto: de más restrictivo a menos. Si estuviera al revés (`monto > 200` primero), un monto de 600 caería en `'Medio'` y nunca llegaría a `'Alto'`.

**Pregunta 22:** La estrategia A (subconsulta en SELECT) ejecuta la subconsulta una vez por cada fila de `customers`. Para 100 clientes, son 100 ejecuciones de `SUM` sobre `orders`. La estrategia B hace un `LEFT JOIN` y un `GROUP BY`, recorriendo `orders` una sola vez. Para 5000 pedidos, la diferencia de rendimiento es significativa.

**Pregunta 24:** `NULLIF(monto, 0)` devuelve `NULL` si `monto = 0`. Como `monto` ya es `NULL`, `NULLIF(NULL, 0)` devuelve `NULL` (porque `NULL = 0` no es verdadero — cualquier comparación con `NULL` devuelve desconocido). La consulta sobre `venta_id = 999` que no existe devuelve un conjunto vacío (cero filas), no `NULL`.

---

⬅ [Volver a las preguntas](TEST-PREGUNTAS.md) &nbsp; | &nbsp; ▶ [Volver al inicio del módulo](01-fundamentos-de-sql.md)

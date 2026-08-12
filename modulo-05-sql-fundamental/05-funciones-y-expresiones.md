# 5.5: Funciones y expresiones

**Concepto:** transformar, limpiar y clasificar datos directamente en la consulta SQL usando funciones de texto, fecha y lógica condicional — sin necesidad de post-procesar en Python o Excel.

> ⬅ [Anterior: 5.4 Subconsultas](04-subconsultas.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.6 Optimización y buenas prácticas](06-optimizacion-y-buenas-practicas.md)

---

## ¿Por qué transformar datos en SQL?

Hasta ahora nuestras consultas devolvían los datos tal cual estaban guardados. Pero los datos reales rara vez vienen listos para el análisis. Algunas situaciones típicas:

- Una tabla de clientes con el nombre en mayúsculas desprolijas: `'MARÍA GÓMEZ'`.
- Fechas en formato texto que necesitás convertir: `'15/03/2025'`.
- Una columna de precios con `NULL` que deberían ser `0` para no romper el promedio.
- Una columna de montos que querés clasificar en categorías: "bajo", "medio", "alto".

Podrías procesar todo esto en Python o Excel, y a veces es lo correcto. Pero transformar en SQL tiene ventajas:
- **Velocidad:** el motor de base de datos está optimizado para procesar millones de filas en milisegundos.
- **Reproducibilidad:** la consulta siempre produce el mismo resultado, sin depender de un script externo.
- **Eficiencia:** solo transferís los datos transformados, no la tabla entera para limpiarla después.

---

## Funciones de texto

Los datos de texto son los más sucios en el mundo real. Nombres con espacios de más, mayúsculas inconsistentes, apellidos pegados, formatos variables. Las funciones de texto te permiten normalizarlos.

### CONCAT (o ||): concatenar texto

Une dos o más cadenas de texto en una sola.

```sql
-- SQLite y PostgreSQL: operador ||
SELECT nombre || ' ' || apellido AS nombre_completo
FROM customers;

-- MySQL: función CONCAT()
SELECT CONCAT(nombre, ' ', apellido) AS nombre_completo
FROM customers;
```

Resultado: `'María Gómez'`, `'Juan Pérez'`, etc.

> La diferencia de sintaxis entre motores es importante. `||` funciona en SQLite, PostgreSQL y Oracle. `CONCAT()` funciona en MySQL y SQL Server. Cuando escribas SQL para un proyecto real, verificá la sintaxis de tu motor.

### SUBSTRING (o SUBSTR): extraer parte del texto

Extrae un fragmento del texto desde una posición dada.

```sql
-- SQLite: SUBSTR(texto, inicio, largo)
SELECT SUBSTR('2025-03-15', 1, 4) AS anio;   -- '2025'
SELECT SUBSTR('2025-03-15', 6, 2) AS mes;    -- '03'
SELECT SUBSTR('2025-03-15', 9, 2) AS dia;    -- '15'

-- PostgreSQL: SUBSTRING(texto FROM inicio FOR largo)
SELECT SUBSTRING('2025-03-15' FROM 1 FOR 4) AS anio;
```

Las posiciones empiezan en **1**, no en 0 (a diferencia de Python).

### UPPER y LOWER: cambiar mayúsculas/minúsculas

```sql
SELECT UPPER(nombre) FROM customers;  -- 'MARÍA GÓMEZ'
SELECT LOWER(ciudad) FROM customers;  -- 'asunción'
```

Muy útil para normalizar antes de comparar:

```sql
-- Encontrar un cliente sin importar cómo escribieron su nombre
SELECT * FROM customers
WHERE UPPER(nombre) = UPPER('maría gómez');
```

### TRIM: eliminar espacios sobrantes

`TRIM` elimina espacios (u otros caracteres) del inicio y final de un texto.

```sql
SELECT TRIM('   María Gómez   ') AS limpio;  -- 'María Gómez'
```

Variantes:
- `LTRIM(texto)`: elimina espacios a la izquierda.
- `RTRIM(texto)`: elimina espacios a la derecha.
- `TRIM(texto, 'caracter')`: elimina caracteres específicos, no solo espacios.

```sql
SELECT TRIM('***importante***', '*') AS resultado;  -- 'importante'
```

### LENGTH (o LEN): longitud del texto

```sql
SELECT LENGTH('María') AS caracteres;  -- 5
```

Útil para validar datos: "¿hay algún código de producto que no tenga exactamente 8 caracteres?"

### REPLACE: reemplazar fragmentos de texto

```sql
SELECT REPLACE('Av. Mcal. López', 'Mcal.', 'Mariscal') AS corregido;
-- 'Av. Mariscal López'
```

### INSTR (o POSITION): encontrar posición de texto

Devuelve la posición donde aparece un texto dentro de otro. Devuelve 0 si no lo encuentra.

```sql
-- SQLite
SELECT INSTR('María Gómez', 'Gómez') AS posicion;  -- 7

-- PostgreSQL: POSITION('Gómez' IN 'María Gómez')
```

### Comodín: funciones de texto juntas

```sql
-- Normalizar nombres: primera letra mayúscula, resto minúsculas, sin espacios extra
SELECT
    TRIM(
        UPPER(SUBSTR(nombre, 1, 1)) ||      -- Primera letra mayúscula
        LOWER(SUBSTR(nombre, 2))             -- Resto minúsculas
    ) AS nombre_normalizado
FROM customers;
```

Para `'  MARÍA   '` devuelve `'María'`.

---

## Funciones de fecha y hora

Trabajar con fechas en SQL es inevitable para cualquier análisis de negocio serio. Cada motor tiene sus propias funciones — acá nos enfocamos en SQLite y PostgreSQL, que son los más relevantes para este curso.

### DATE, TIME, DATETIME: tipos de datos temporales

En SQLite no existe un tipo `DATE` real (las fechas se guardan como texto en formato ISO). Pero las funciones de fecha funcionan siempre que uses el formato correcto: `'YYYY-MM-DD'`.

```sql
SELECT DATE('2025-03-15');          -- '2025-03-15'
SELECT TIME('14:30:00');            -- '14:30:00'
SELECT DATETIME('2025-03-15 14:30:00'); -- '2025-03-15 14:30:00'
```

### CURRENT_DATE, CURRENT_TIME, NOW()

Devuelven la fecha y hora actual:

```sql
SELECT CURRENT_DATE;    -- '2025-08-11'
SELECT CURRENT_TIME;    -- '16:45:00'
SELECT DATETIME('now'); -- '2025-08-11 16:45:00' (SQLite)
-- PostgreSQL: SELECT NOW();
```

### strftime: extraer partes de una fecha (SQLite)

`strftime` es la navaja suiza de fechas en SQLite. Formatea fechas usando códigos:

| Código | Significado | Ejemplo |
|---|---|---|
| `%Y` | Año (4 dígitos) | `2025` |
| `%m` | Mes (2 dígitos) | `08` |
| `%d` | Día (2 dígitos) | `11` |
| `%H` | Hora (24h) | `16` |
| `%M` | Minutos | `45` |
| `%S` | Segundos | `00` |
| `%w` | Día de la semana (0=domingo) | `1` |
| `%W` | Número de semana del año | `32` |

```sql
SELECT strftime('%Y', fecha) AS anio FROM orders;
SELECT strftime('%Y-%m', fecha) AS mes FROM orders;  -- '2025-03'

-- Ventas por mes
SELECT strftime('%Y-%m', fecha) AS mes, SUM(monto) AS total
FROM orders
GROUP BY mes
ORDER BY mes;
```

### EXTRACT: extraer partes de una fecha (PostgreSQL)

En PostgreSQL el equivalente es `EXTRACT`:

```sql
SELECT EXTRACT(YEAR FROM fecha) AS anio FROM orders;
SELECT EXTRACT(MONTH FROM fecha) AS mes FROM orders;
```

### DATEDIFF (o JULIANDAY): diferencia entre fechas

```sql
-- SQLite: JULIANDAY calcula la diferencia en días
SELECT JULIANDAY('2025-03-15') - JULIANDAY('2025-01-01') AS dias;
-- Resultado: 73.0

-- PostgreSQL: resta directa de fechas
SELECT '2025-03-15'::DATE - '2025-01-01'::DATE AS dias;
-- Resultado: 73

-- MySQL / SQL Server: función DATEDIFF
SELECT DATEDIFF('2025-03-15', '2025-01-01') AS dias;
```

### DATE_ADD y DATE_SUB: sumar/restar intervalos

```sql
-- SQLite: modificadores
SELECT DATE('2025-03-15', '+7 days') AS en_una_semana;    -- '2025-03-22'
SELECT DATE('2025-03-15', '-1 month') AS mes_anterior;     -- '2025-02-15'
SELECT DATE('2025-03-15', '+1 year', '-1 day') AS ajustado; -- '2026-03-14'

-- PostgreSQL: INTERVAL
SELECT '2025-03-15'::DATE + INTERVAL '7 days';
```

---

## Expresiones condicionales: CASE WHEN

`CASE WHEN` es el equivalente SQL del `if/elif/else` de Python. Te permite crear clasificaciones y transformaciones condicionales directamente en la consulta.

### Sintaxis básica

```sql
SELECT
    nombre,
    monto,
    CASE
        WHEN monto >= 300 THEN 'Alto'
        WHEN monto >= 150 THEN 'Medio'
        ELSE 'Bajo'
    END AS categoria
FROM orders;
```

El motor evalúa las condiciones **en orden**. En cuanto encuentra una que se cumple, devuelve el resultado correspondiente y **no evalúa las siguientes**. Por eso el orden importa:

```sql
-- ❌ Lógica incorrecta: 'Alto' nunca se asigna porque >= 150 captura todo >= 300
CASE
    WHEN monto >= 150 THEN 'Medio'
    WHEN monto >= 300 THEN 'Alto'  -- Nunca se alcanza
    ELSE 'Bajo'
END

-- ✅ Lógica correcta: evaluar de más restrictivo a menos
CASE
    WHEN monto >= 300 THEN 'Alto'
    WHEN monto >= 150 THEN 'Medio'
    ELSE 'Bajo'
END
```

### CASE simple vs. CASE buscado

Existen dos formas sintácticas:

```sql
-- Forma buscada (la que más vas a usar): cada WHEN es una condición independiente
SELECT
    CASE
        WHEN ciudad = 'Asunción' THEN 'Central'
        WHEN ciudad = 'Encarnación' THEN 'Sur'
        WHEN ciudad = 'Ciudad del Este' THEN 'Este'
        ELSE 'Otra'
    END AS region
FROM customers;

-- Forma simple: compara una expresión contra valores fijos
SELECT
    CASE departamento
        WHEN 'Ventas' THEN 'Comercial'
        WHEN 'Finanzas' THEN 'Administrativo'
        WHEN 'IT' THEN 'Tecnología'
        ELSE 'Otro'
    END AS area
FROM empleados;
```

La forma buscada es más flexible (podés usar `>`, `<`, `LIKE`, combinar condiciones con `AND`/`OR`). La forma simple es más concisa cuando solo necesitás comparar igualdades.

### CASE en WHERE

Podés usar `CASE` dentro de `WHERE`, aunque es poco común:

```sql
SELECT *
FROM orders
WHERE
    CASE
        WHEN strftime('%w', fecha) IN ('0', '6') THEN monto > 100   -- Fin de semana
        ELSE monto > 50                                              -- Entre semana
    END;
```

### CASE en ORDER BY

Ordenar con lógica condicional:

```sql
-- Productos: primero los activos, después los agotados; dentro de cada grupo, por precio descendente
SELECT nombre, stock, precio
FROM products
ORDER BY
    CASE WHEN stock > 0 THEN 0 ELSE 1 END,   -- Activos primero
    precio DESC;
```

### CASE en agregaciones: agregaciones condicionales

Este es uno de los usos más poderosos de `CASE`. Te permite calcular métricas segmentadas en una sola consulta:

```sql
-- Ventas totales y ventas por categoría de producto, todo en una consulta
SELECT
    strftime('%Y-%m', fecha) AS mes,
    SUM(monto) AS ventas_totales,
    SUM(CASE WHEN categoria = 'A' THEN monto ELSE 0 END) AS ventas_cat_A,
    SUM(CASE WHEN categoria = 'B' THEN monto ELSE 0 END) AS ventas_cat_B,
    COUNT(CASE WHEN monto > 300 THEN 1 END) AS pedidos_grandes
FROM orders
JOIN products ON orders.product_id = products.product_id
GROUP BY mes
ORDER BY mes;
```

`COUNT(CASE WHEN ... THEN 1 END)`: si la condición se cumple, cuenta 1. Si no, devuelve `NULL` y `COUNT` ignora los `NULL`. Esto cuenta solo las filas que cumplen la condición.

---

## Manejar NULL: COALESCE

En el mundo real los `NULL` son inevitables. Un cliente no dejó su teléfono, un pedido no tiene fecha de entrega todavía, un producto fue discontinuado y no tiene precio de reposición. `COALESCE` te permite reemplazarlos con un valor por defecto.

```sql
COALESCE(valor1, valor2, valor3, ...)
```

Devuelve el **primer** valor que no sea `NULL`:

```sql
-- Si teléfono es NULL, muestra 'Sin teléfono'
SELECT nombre, COALESCE(telefono, 'Sin teléfono') AS contacto
FROM customers;

-- Si no hay precio de oferta, usar precio normal. Si no hay precio normal, 0.
SELECT nombre, COALESCE(precio_oferta, precio_normal, 0) AS precio_final
FROM products;
```

### NULLIF: convertir valores específicos en NULL

```sql
NULLIF(valor1, valor2)
```

Devuelve `NULL` si `valor1 = valor2`. Devuelve `valor1` si son distintos. Útil para evitar divisiones por cero:

```sql
-- Tasa de conversión: ventas / visitas, pero evitando división por cero
SELECT
    campania,
    SUM(ventas) * 100.0 / NULLIF(SUM(visitas), 0) AS tasa_conversion
FROM resultados
GROUP BY campania;
```

Si `visitas = 0`, `NULLIF` devuelve `NULL`, la división da `NULL`, y la fila muestra `NULL` en vez de un error de división por cero.

---

## Funciones matemáticas adicionales

### ROUND: redondear a N decimales

```sql
SELECT ROUND(123.4567, 2) AS redondeado;  -- 123.46
SELECT ROUND(123.4567, 0) AS entero;      -- 123
```

### ABS: valor absoluto

```sql
SELECT ABS(-42) AS positivo;  -- 42
```

### RANDOM(): número aleatorio

```sql
-- SQLite
SELECT RANDOM();         -- número entero aleatorio grande
SELECT ABS(RANDOM()) % 100;  -- número aleatorio entre 0 y 99

-- PostgreSQL
SELECT RANDOM();         -- decimal entre 0 y 1
```

---

## Funciones de conversión de tipos

### CAST: convertir un tipo de dato en otro

```sql
SELECT CAST('123' AS INT) + 10;            -- 133
SELECT CAST(3.14159 AS INT);               -- 3 (trunca, no redondea)
SELECT CAST('2025-03-15' AS DATE);         -- convierte texto a fecha
SELECT CAST(monto AS TEXT);                -- número a texto
```

En PostgreSQL también podés usar `::`:

```sql
SELECT '123'::INT + 10;  -- equivalente a CAST('123' AS INT)
```

---

## Resumen

| Categoría | Funciones clave | Ejemplo |
|---|---|---|
| **Texto** | `\|\|`, `SUBSTR`, `UPPER`/`LOWER`, `TRIM`, `REPLACE`, `LENGTH` | `TRIM(UPPER(nombre))` |
| **Fecha** | `strftime`, `JULIANDAY`, `DATE()` con modificadores | `strftime('%Y-%m', fecha)` |
| **Condicional** | `CASE WHEN ... ELSE ... END` | `CASE WHEN monto > 300 THEN 'Alto' ELSE 'Bajo' END` |
| **NULL** | `COALESCE`, `NULLIF` | `COALESCE(telefono, 'Sin dato')` |
| **Matemática** | `ROUND`, `ABS` | `ROUND(precio * 1.1, 2)` |
| **Conversión** | `CAST` | `CAST('2025-03-15' AS DATE)` |

- `CASE WHEN` evalúa condiciones en orden. Poné las más restrictivas primero.
- `COALESCE` toma el primer valor no nulo de una lista.
- Las funciones de fecha varían mucho entre motores. Verificá la documentación del tuyo.
- Normalizar texto (`TRIM`, `UPPER`, `REPLACE`) en SQL evita errores sutiles de comparación.
- Las agregaciones condicionales con `CASE` dentro de `SUM` o `COUNT` te permiten pivotear datos sin necesidad de una tabla dinámica.

---

⬅ [Anterior: 5.4 Subconsultas](04-subconsultas.md) &nbsp; | &nbsp; ▶ [Siguiente: 5.6 Optimización y buenas prácticas](06-optimizacion-y-buenas-practicas.md)

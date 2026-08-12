# 10.1: Window Functions

**Concepto:** usar funciones de ventana para hacer cálculos entre filas relacionadas sin colapsar el resultado con un `GROUP BY`. Las window functions son una de las herramientas más poderosas de SQL avanzado: te permiten calcular rankings, acumulados, diferencias entre periodos y mucho más, todo en una sola consulta.

> ▶ [Siguiente: 10.2 Tipos de datos complejos](02-tipos-de-datos-complejos.md)

---

## El problema que resuelven las window functions

Imaginá que tenés esta tabla de ventas mensuales:

```sql
CREATE TABLE ventas (
    vendedor VARCHAR(50),
    mes       DATE,
    monto     DECIMAL(10, 2)
);

INSERT INTO ventas VALUES
('Ana',   '2025-01-01', 1000),
('Ana',   '2025-02-01', 1200),
('Ana',   '2025-03-01', 900),
('Luis',  '2025-01-01', 800),
('Luis',  '2025-02-01', 1500),
('Luis',  '2025-03-01', 1100),
('Carla', '2025-01-01', 2000),
('Carla', '2025-02-01', 1800),
('Carla', '2025-03-01', 2200);
```

Ahora querés responder tres preguntas:

1. ¿Cuál es el **ranking** de cada vendedor por mes?
2. ¿Cuánto vendió cada vendedor **el mes anterior**?
3. ¿Cuál es la venta **acumulada** de cada vendedor a lo largo del año?

Con SQL básico (`GROUP BY + JOIN + subconsultas`) estas preguntas son un dolor de cabeza. Con **window functions** se resuelven con una sola consulta elegante.

---

## La anatomía de una window function

Una window function tiene tres partes:

```sql
FUNCION_VENTANA(...) OVER (
    PARTITION BY columna_opcional
    ORDER BY columna_opcional
)
```

| Parte | Qué hace | ¿Obligatorio? |
|---|---|---|
| `FUNCION_VENTANA(...)` | El cálculo que querés hacer: `ROW_NUMBER`, `RANK`, `SUM`, `LAG`, etc. | Sí |
| `PARTITION BY` | Divide los datos en grupos (ventanas). La función se reinicia en cada grupo. Es como un `GROUP BY` que no colapsa filas. | No — si lo omitís, toda la tabla es una sola ventana |
| `ORDER BY` | Define el orden de las filas dentro de cada ventana. Esencial para rankings, acumulados y `LAG`/`LEAD`. | Depende de la función |

**Diferencia clave con `GROUP BY`:** `GROUP BY` colapsa todas las filas de un grupo en una sola fila de resultado. Las window functions **mantienen cada fila individual** y agregan columnas calculadas al lado. Podés ver el detalle y el resumen en la misma consulta.

---

## ROW_NUMBER, RANK y DENSE_RANK: numerar y ordenar dentro de grupos

Estas tres funciones asignan un número a cada fila dentro de su ventana. La diferencia está en cómo manejan los empates.

### ROW_NUMBER(): numeración única sin empates

```sql
SELECT 
    vendedor,
    mes,
    monto,
    ROW_NUMBER() OVER (PARTITION BY vendedor ORDER BY mes) AS num_fila
FROM ventas
ORDER BY vendedor, mes;
```

Resultado:

| vendedor | mes | monto | num_fila |
|---|---|---|---|
| Ana | 2025-01-01 | 1000 | 1 |
| Ana | 2025-02-01 | 1200 | 2 |
| Ana | 2025-03-01 | 900 | 3 |
| Carla | 2025-01-01 | 2000 | 1 |
| Carla | 2025-02-01 | 1800 | 2 |
| Carla | 2025-03-01 | 2200 | 3 |
| Luis | 2025-01-01 | 800 | 1 |
| Luis | 2025-02-01 | 1500 | 2 |
| Luis | 2025-03-01 | 1100 | 3 |

`ROW_NUMBER` asigna 1, 2, 3... sin importar si hay empates. Si dos filas tienen el mismo valor en `ORDER BY`, el orden entre ellas es arbitrario (depende del motor de base de datos).

**Caso de uso:** "dame la primera compra de cada cliente" — filtrás donde `ROW_NUMBER() = 1`.

```sql
SELECT vendedor, mes, monto
FROM (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY vendedor ORDER BY mes) AS rn
    FROM ventas
) sub
WHERE rn = 1;
```

Resultado: la venta de enero de cada vendedor.

---

### RANK(): numeración con saltos en empates

RANK asigna el mismo número a filas empatadas y **salta** números después del empate. Es como una competencia olímpica: si dos personas empatan en primer lugar, la siguiente es tercera, no segunda.

Agreguemos un empate a nuestros datos:

```sql
INSERT INTO ventas VALUES ('Ana', '2025-04-01', 1200);  -- mismo monto que febrero

SELECT 
    vendedor,
    mes,
    monto,
    RANK() OVER (PARTITION BY vendedor ORDER BY monto DESC) AS ranking
FROM ventas
WHERE vendedor = 'Ana';
```

Resultado:

| vendedor | mes | monto | ranking |
|---|---|---|---|
| Ana | 2025-02-01 | 1200 | 1 |
| Ana | 2025-04-01 | 1200 | 1 |
| Ana | 2025-01-01 | 1000 | 3 |
| Ana | 2025-03-01 | 900 | 4 |

Febrero y abril tienen el mismo monto (1200), así que ambas ocupan el ranking 1. La siguiente (1000) recibe ranking **3** — se salteó el 2.

---

### DENSE_RANK(): numeración sin saltos en empates

`DENSE_RANK` es como `RANK` pero **sin saltos**. Dos empates en primer lugar → el siguiente es segundo.

```sql
SELECT 
    vendedor,
    mes,
    monto,
    DENSE_RANK() OVER (PARTITION BY vendedor ORDER BY monto DESC) AS ranking_denso
FROM ventas
WHERE vendedor = 'Ana';
```

| vendedor | mes | monto | ranking_denso |
|---|---|---|---|
| Ana | 2025-02-01 | 1200 | 1 |
| Ana | 2025-04-01 | 1200 | 1 |
| Ana | 2025-01-01 | 1000 | 2 |
| Ana | 2025-03-01 | 900 | 3 |

---

### Comparación visual de las tres funciones

| Situación | ROW_NUMBER | RANK | DENSE_RANK |
|---|---|---|---|
| Valores: 100, 90, 90, 80 | 1, 2, 3, 4 | 1, 2, 2, 4 | 1, 2, 2, 3 |
| ¿Empates? | Ignora | Mismo número, salta | Mismo número, no salta |
| Usar cuando... | Necesitás una fila única por grupo | Posiciones tipo competencia | Querés saber cuántos valores distintos hay arriba |

---

## LAG y LEAD: mirar hacia atrás y hacia adelante

`LAG()` accede al valor de una fila **anterior** dentro de la misma ventana. `LEAD()` accede al valor de la fila **siguiente**. Son fundamentales para calcular diferencias entre periodos consecutivos.

### LAG(): ¿qué pasó el periodo anterior?

```sql
SELECT 
    vendedor,
    mes,
    monto,
    LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS mes_anterior,
    monto - LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS diferencia
FROM ventas
ORDER BY vendedor, mes;
```

Resultado para Ana:

| vendedor | mes | monto | mes_anterior | diferencia |
|---|---|---|---|---|
| Ana | 2025-01-01 | 1000 | NULL | NULL |
| Ana | 2025-02-01 | 1200 | 1000 | +200 |
| Ana | 2025-03-01 | 900 | 1200 | −300 |
| Ana | 2025-04-01 | 1200 | 900 | +300 |

**Observaciones importantes:**

- La primera fila de cada grupo tiene `LAG = NULL` porque no hay fila anterior.
- La diferencia se calcula como `actual − anterior`. Un valor positivo significa que la métrica subió; negativo, que bajó.

---

### Parámetros de LAG y LEAD

Tanto `LAG` como `LEAD` aceptan dos parámetros opcionales:

```sql
LAG(columna, desplazamiento, valor_por_defecto)
LEAD(columna, desplazamiento, valor_por_defecto)
```

- **desplazamiento:** cuántas filas hacia atrás o adelante querés mirar. Por defecto es 1.
- **valor_por_defecto:** qué mostrar cuando no hay fila (en vez de NULL).

**Ejemplo:** comparar con dos meses atrás y mostrar 0 en vez de NULL:

```sql
SELECT 
    vendedor,
    mes,
    monto,
    LAG(monto, 2, 0) OVER (PARTITION BY vendedor ORDER BY mes) AS hace_dos_meses
FROM ventas
ORDER BY vendedor, mes;
```

Para Ana:

| vendedor | mes | monto | hace_dos_meses |
|---|---|---|---|
| Ana | 2025-01-01 | 1000 | 0 |
| Ana | 2025-02-01 | 1200 | 0 |
| Ana | 2025-03-01 | 900 | 1000 |
| Ana | 2025-04-01 | 1200 | 1200 |

En marzo, `hace_dos_meses` muestra el valor de enero (1000). En enero y febrero, como no hay "dos meses atrás", muestra 0.

---

### Caso de negocio real: crecimiento mes a mes (MoM)

Una de las métricas más comunes en análisis de negocio es el crecimiento mensual:

```
Crecimiento MoM (%) = ((mes_actual − mes_anterior) / mes_anterior) × 100
```

```sql
SELECT 
    vendedor,
    mes,
    monto,
    ROUND(
        (monto - LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes)) 
        * 100.0 
        / NULLIF(LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes), 0),
        1
    ) AS crecimiento_pct
FROM ventas
ORDER BY vendedor, mes;
```

`NULLIF(x, 0)` evita la división por cero devolviendo `NULL` en ese caso.

---

### LEAD(): anticipar el futuro

`LEAD` funciona igual que `LAG` pero mira hacia adelante:

```sql
SELECT 
    vendedor,
    mes,
    monto,
    LEAD(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS mes_siguiente
FROM ventas
ORDER BY vendedor, mes;
```

**Caso de uso:** "¿cuántos días pasaron entre la primera y la segunda compra de cada cliente?"

```sql
WITH compras AS (
    SELECT 
        cliente_id,
        fecha_compra,
        LEAD(fecha_compra) OVER (PARTITION BY cliente_id ORDER BY fecha_compra) AS siguiente_compra
    FROM ordenes
)
SELECT 
    cliente_id,
    fecha_compra,
    siguiente_compra,
    siguiente_compra - fecha_compra AS dias_entre_compras
FROM compras
WHERE siguiente_compra IS NOT NULL;
```

---

## Agregaciones acumuladas: SUM, AVG, COUNT con ventanas

Cuando usás una función de agregación (`SUM`, `AVG`, `COUNT`, `MAX`, `MIN`) con `OVER`, obtenés el resultado **acumulado** o **por grupo** sin colapsar filas.

### Acumulado simple con ORDER BY

```sql
SELECT 
    vendedor,
    mes,
    monto,
    SUM(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS venta_acumulada
FROM ventas
ORDER BY vendedor, mes;
```

| vendedor | mes | monto | venta_acumulada |
|---|---|---|---|
| Ana | 2025-01-01 | 1000 | 1000 |
| Ana | 2025-02-01 | 1200 | 2200 |
| Ana | 2025-03-01 | 900 | 3100 |
| Ana | 2025-04-01 | 1200 | 4300 |

Cada fila muestra la suma de **todas las filas anteriores más la actual** dentro de la misma partición. Esto se llama *running total* o *running sum*.

**¿Qué pasa si no ponés `ORDER BY`?** La suma se calcula sobre **toda la partición** y el mismo valor se repite en cada fila:

```sql
SUM(monto) OVER (PARTITION BY vendedor) AS total_vendedor
```

| vendedor | monto | total_vendedor |
|---|---|---|
| Ana | 1000 | 4300 |
| Ana | 1200 | 4300 |
| Ana | 900 | 4300 |
| Ana | 1200 | 4300 |

---

### Promedio móvil (rolling average)

Un promedio móvil suaviza las fluctuaciones. Por ejemplo, promedio de los últimos 3 meses:

```sql
SELECT 
    vendedor,
    mes,
    monto,
    ROUND(
        AVG(monto) OVER (
            PARTITION BY vendedor 
            ORDER BY mes 
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ),
        2
    ) AS promedio_movil_3m
FROM ventas
ORDER BY vendedor, mes;
```

Para Ana:

| vendedor | mes | monto | promedio_movil_3m |
|---|---|---|---|
| Ana | 2025-01-01 | 1000 | 1000.00 |
| Ana | 2025-02-01 | 1200 | 1100.00 |
| Ana | 2025-03-01 | 900 | 1033.33 |
| Ana | 2025-04-01 | 1200 | 1100.00 |

La clave está en el *frame* de la ventana: `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` significa "tomá esta fila y las dos anteriores".

---

## Frames de ventana: control fino sobre qué filas se incluyen

Hasta ahora usamos el frame por defecto. Pero podés definir exactamente qué filas entran en cada cálculo con la cláusula *frame*:

```sql
ROWS BETWEEN <inicio> AND <fin>
-- o
RANGE BETWEEN <inicio> AND <fin>
```

| Frame | Significado |
|---|---|
| `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` | Desde el inicio de la partición hasta la fila actual (acumulado estándar) |
| `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` | Esta fila y las 2 anteriores |
| `ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING` | La fila anterior, la actual y la siguiente |
| `ROWS BETWEEN CURRENT ROW AND UNBOUNDED FOLLOWING` | Desde la fila actual hasta el final de la partición |
| `RANGE BETWEEN INTERVAL '7' DAY PRECEDING AND CURRENT ROW` | Ventana móvil de 7 días (con fechas) |

**Diferencia entre ROWS y RANGE:**

- `ROWS` cuenta filas físicas. "Dame 3 filas atrás" literalmente.
- `RANGE` cuenta por valor lógico. Si hay empates en `ORDER BY`, incluye todas las filas con el mismo valor. Más útil con fechas: `RANGE BETWEEN INTERVAL '7' DAY PRECEDING AND CURRENT ROW`.

---

## Ejemplo integrador: reporte completo de ventas

Juntemos todo lo aprendido en una sola consulta:

```sql
SELECT 
    vendedor,
    mes,
    monto,
    RANK() OVER (PARTITION BY vendedor ORDER BY monto DESC) AS mejor_mes,
    LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS mes_anterior,
    ROUND(
        (monto - LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes)) 
        * 100.0 
        / NULLIF(LAG(monto) OVER (PARTITION BY vendedor ORDER BY mes), 0),
        1
    ) AS var_pct,
    SUM(monto) OVER (PARTITION BY vendedor ORDER BY mes) AS acumulado,
    ROUND(
        AVG(monto) OVER (
            PARTITION BY vendedor 
            ORDER BY mes 
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 2
    ) AS prom_movil_3m,
    ROUND(
        monto * 100.0 / SUM(monto) OVER (PARTITION BY vendedor), 1
    ) AS pct_del_total
FROM ventas
ORDER BY vendedor, mes;
```

Esta consulta te devuelve, para cada fila:
- El ranking del mes por monto (¿cuál fue el mejor mes?)
- El monto del mes anterior y la variación porcentual
- La venta acumulada hasta ese mes
- El promedio móvil de los últimos 3 meses
- Qué porcentaje del total del vendedor representa ese mes

---

## Cómo se ejecuta una window function (orden lógico)

El motor de base de datos procesa las window functions en este orden:

1. `FROM` + `JOIN` — obtiene las tablas fuente
2. `WHERE` — filtra filas
3. `GROUP BY` + `HAVING` — agrupa y filtra grupos
4. **Window functions** — calcula sobre el resultado de los pasos anteriores
5. `ORDER BY` — ordena el resultado final
6. `LIMIT` / `OFFSET` — limita filas

```mermaid
flowchart TD
    FJ["1. FROM + JOIN<br/>obtener filas de las tablas"] --> WH["2. WHERE<br/>filtrar filas"]
    WH --> GB["3. GROUP BY + HAVING<br/>agrupar y filtrar grupos"]
    GB --> WF["4. WINDOW FUNCTIONS<br/>calcular rankings,<br/>acumulados, lag/lead"]
    WF --> OB["5. ORDER BY<br/>ordenar resultado final"]
    OB --> LO["6. LIMIT / OFFSET<br/>recortar filas"]
    WF -.->|"⚠️ no disponible antes"| WH
```

Esto significa que **no podés usar una window function en `WHERE`**. Si necesitás filtrar por el resultado de una window function, envolvela en una subconsulta o un CTE:

```sql
-- ❌ Esto NO funciona:
SELECT * FROM ventas
WHERE ROW_NUMBER() OVER (PARTITION BY vendedor ORDER BY mes) = 1;

-- ✅ Esto SÍ funciona:
SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY vendedor ORDER BY mes) AS rn
    FROM ventas
) sub
WHERE rn = 1;
```

---

## NTILE: dividir en cuartiles, quintiles y más

`NTILE(n)` divide las filas de cada partición en `n` grupos de tamaño aproximado. Ideal para segmentar clientes, productos o vendedores por percentiles.

```sql
SELECT 
    vendedor,
    mes,
    monto,
    NTILE(4) OVER (PARTITION BY vendedor ORDER BY monto) AS cuartil
FROM ventas
ORDER BY vendedor, monto;
```

Para Carla (3 meses de datos con 4 cuartiles, no es ideal pero ilustra):

| vendedor | monto | cuartil |
|---|---|---|
| Carla | 1800 | 1 |
| Carla | 2000 | 2 |
| Carla | 2200 | 3 |

**Nota:** `NTILE` funciona mejor con muchas filas. Con pocas filas, los grupos son desiguales.

**Ejemplo de negocio:** "clasificá a los clientes en 5 grupos por gasto total, del 1 (menor gasto) al 5 (mayor gasto)":

```sql
SELECT 
    cliente_id,
    gasto_total,
    NTILE(5) OVER (ORDER BY gasto_total DESC) AS segmento
FROM (
    SELECT cliente_id, SUM(monto) AS gasto_total
    FROM ordenes
    GROUP BY cliente_id
) sub;
```

---

## Window functions en distintos motores de bases de datos

| Motor | Soporte | Notas |
|---|---|---|
| PostgreSQL | Completo | Todas las funciones, frames con `RANGE` sobre fechas |
| MySQL 8.0+ | Completo | Desde la versión 8.0, antes no tenía |
| SQLite 3.25+ | Completo | Soporta window functions desde 2018 |
| SQL Server | Completo | Incluye funciones extra como `FIRST_VALUE`, `LAST_VALUE` |
| Oracle | Completo | El motor que popularizó las window functions |
| BigQuery | Completo | Soporte nativo con sintaxis estándar |

---

## Resumen: cuándo usar cada window function

| ¿Qué querés hacer? | Window function |
|---|---|
| Numerar filas secuencialmente (sin empates) | `ROW_NUMBER()` |
| Ranking con empates y saltos | `RANK()` |
| Ranking con empates sin saltos | `DENSE_RANK()` |
| Acceder a la fila anterior | `LAG(columna)` |
| Acceder a la fila siguiente | `LEAD(columna)` |
| Suma/acumulado hasta esta fila | `SUM(col) OVER (ORDER BY ...)` |
| Promedio móvil de N periodos | `AVG(col) OVER (ORDER BY ... ROWS N-1 PRECEDING)` |
| Dividir en N grupos iguales | `NTILE(N)` |
| Primer valor de la partición | `FIRST_VALUE(col)` |
| Último valor de la partición | `LAST_VALUE(col)` |

---

## Cuándo sí y cuándo no usar window functions

**Usalas cuando** necesitás:
- Rankings y top N por grupo
- Comparaciones con el periodo anterior (`LAG`)
- Acumulados y promedios móviles
- Segmentación por percentiles (`NTILE`)
- Ver el detalle y el agregado en la misma fila

**No las uses cuando**:
- Un simple `GROUP BY` alcanza (es más eficiente)
- La tabla es enorme y el `ORDER BY` de la ventana no tiene índice (va a ser lento)
- Estás en una base de datos antigua que no las soporta

---

En la próxima sección veremos cómo manejar JSON, arrays y datos geoespaciales en SQL.

> ▶ [Siguiente: 10.2 Tipos de datos complejos](02-tipos-de-datos-complejos.md)

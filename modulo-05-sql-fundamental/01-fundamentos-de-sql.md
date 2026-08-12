# 5.1: Fundamentos de SQL

**Concepto:** entender qué es una base de datos relacional, cómo se organizan los datos en tablas y escribir las primeras consultas para extraer, filtrar y ordenar información.

> ▶ [Siguiente: 5.2 Agregaciones y agrupamientos](02-agregaciones-y-agrupamientos.md)

---

## ¿Qué es una base de datos relacional?

Imaginate una carpeta con cien hojas de cálculo. Cada hoja tiene información distinta pero relacionada: una tiene los clientes, otra los pedidos, otra los productos. Ahora imaginate que podés hacerle preguntas a toda esa carpeta y obtener respuestas instantáneas sin tener que abrir hoja por hoja. Eso es una base de datos relacional.

Una base de datos relacional organiza la información en **tablas**. Cada tabla representa una entidad del mundo real: clientes, productos, ventas, empleados. Las tablas se conectan entre sí mediante **claves** (keys), igual que cuando en un Excel usás un código de cliente para vincular una tabla de pedidos con una tabla de clientes.

### Tablas, columnas y filas

Una tabla es una estructura rectangular, como una hoja de cálculo:

| customer_id | nombre | ciudad | fecha_registro |
|-------------|--------|--------|----------------|
| 1 | María Gómez | Asunción | 2024-01-15 |
| 2 | Juan Pérez | Encarnación | 2024-02-20 |
| 3 | Ana López | Ciudad del Este | 2024-03-10 |

- **Columna (column):** cada atributo de la entidad. En el ejemplo: `customer_id`, `nombre`, `ciudad`, `fecha_registro`. Cada columna tiene un **tipo de dato** definido: `INT` para números enteros, `VARCHAR` para texto, `DATE` para fechas, etc.
- **Fila (row):** cada registro individual. La fila con `customer_id = 1` representa a María Gómez.
- **Celda:** la intersección de una fila y una columna. Contiene un valor atómico: no puede haber una lista dentro de una celda en una tabla bien diseñada.

### Clave primaria (Primary Key)

Es la columna (o combinación de columnas) que identifica **inequívocamente** cada fila. En la tabla de clientes, `customer_id` es la clave primaria. Dos clientes nunca pueden compartir el mismo `customer_id`.

Características de una buena clave primaria:
- **Única:** no puede repetirse.
- **No nula:** toda fila debe tener un valor.
- **Inmutable:** no debería cambiar con el tiempo (por eso evitamos usar emails o nombres como PK; una persona puede cambiar de email).
- **Concreta:** idealmente un número entero o un identificador corto.

### Clave foránea (Foreign Key)

Es una columna en una tabla que referencia la clave primaria de **otra** tabla. Es el mecanismo que conecta las tablas entre sí.

```
Tabla customers           Tabla orders
┌──────────────┐          ┌──────────────────────────┐
│ customer_id  │◄─────────│ customer_id (FK)          │
│ nombre       │          │ order_id                  │
│ ciudad       │          │ fecha                     │
└──────────────┘          │ monto                     │
                          └──────────────────────────┘
```

La columna `customer_id` en la tabla `orders` es una clave foránea: referencia al `customer_id` de la tabla `customers`. Gracias a esta relación, si tomamos el pedido #500 sabemos exactamente qué cliente lo hizo.

> **¿Por qué separar los datos en varias tablas?** Esta práctica se llama **normalización** y tiene tres ventajas enormes: (1) evita duplicar información — el nombre del cliente se guarda una sola vez, no en cada pedido, (2) si un cliente cambia de nombre, lo actualizás en un solo lugar, y (3) reduce errores — si el nombre estuviera repetido en 100 pedidos, alcanza con un typo en una inserción para tener datos inconsistentes.

### DBMS: el motor que maneja la base

El **DBMS** (Database Management System) es el software que gestiona la base de datos. Recibe tus consultas SQL, las ejecuta, y te devuelve resultados. Algunos DBMS populares:

| DBMS | Características | ¿Para quién? |
|---|---|---|
| **SQLite** | Livianísimo, no necesita servidor, guarda todo en un archivo | Aprendizaje, apps móviles, prototipos |
| **PostgreSQL** | Código abierto, súper potente, cumple estándares SQL | Startups, empresas que necesitan consultas complejas |
| **MySQL** | Código abierto, el rey del stack LAMP | Aplicaciones web, WordPress, e-commerce |
| **Microsoft SQL Server** | Integración total con Windows y Excel | Empresas con ecosistema Microsoft |
| **Oracle Database** | Robustez extrema para grandes corporaciones | Bancos, telcos, gobierno |

En este módulo usaremos **SQLite** porque es inmediato: no necesitás instalar un servidor ni configurar credenciales. Se instala con Python (`import sqlite3`) y la base de datos es un simple archivo `.db` en tu disco. Todo lo que aprendas con SQLite aplica directamente a PostgreSQL, MySQL o cualquier otro motor relacional — SQL es un estándar, y las diferencias entre motores son mínimas en lo fundamental.

---

## Tu primera consulta: SELECT y FROM

SQL significa *Structured Query Language* (Lenguaje Estructurado de Consulta). Nació en los años 70 en IBM y desde entonces es el idioma universal para hablar con bases de datos relacionales.

La consulta más simple que existe:

```sql
SELECT * FROM customers;
```

Traducción: "seleccioname (**SELECT**) todas las columnas (`*`) de (**FROM**) la tabla `customers`". El punto y coma (`;`) marca el final de la consulta.

### Seleccionar columnas específicas

El asterisco (`*`) está bien para explorar, pero en código real casi siempre especificás las columnas que necesitás:

```sql
SELECT nombre, ciudad FROM customers;
```

Esto devuelve solo dos columnas en vez de todas. ¿Por qué es mejor? Tres razones:
1. **Rendimiento:** menos datos viajan del motor a tu pantalla.
2. **Claridad:** quien lee tu consulta sabe exactamente qué estás pidiendo.
3. **Estabilidad:** si mañana alguien agrega 15 columnas a la tabla, tu consulta sigue devolviendo lo mismo.

### El punto y coma y las mayúsculas

```sql
SELECT nombre FROM customers;
select nombre from customers;
```

Las dos consultas son equivalentes. SQL no distingue mayúsculas de minúsculas en las palabras clave. Pero por **convención universal** escribimos las palabras clave en **MAYÚSCULAS** (`SELECT`, `FROM`, `WHERE`) y los nombres de tablas y columnas en minúsculas. Esto hace que la consulta sea mucho más legible cuando tiene varias líneas.

El punto y coma es obligatorio en algunos motores y opcional en otros. Adoptá la costumbre de usarlo siempre: evita errores cuando ejecutás múltiples consultas en lote.

---

## Filtrar con WHERE

Hasta ahora trajimos *todas* las filas. En el mundo real, casi siempre queremos un subconjunto. Para eso existe `WHERE`.

```sql
SELECT nombre, ciudad
FROM customers
WHERE ciudad = 'Asunción';
```

Traducción: "dame nombre y ciudad de los clientes cuya ciudad sea exactamente Asunción".

### Operadores de comparación

| Operador | Significado | Ejemplo |
|---|---|---|
| `=` | Igual a | `WHERE ciudad = 'Asunción'` |
| `<>` o `!=` | Distinto de | `WHERE ciudad <> 'Asunción'` |
| `>` | Mayor que | `WHERE monto > 100` |
| `<` | Menor que | `WHERE monto < 50` |
| `>=` | Mayor o igual | `WHERE fecha >= '2025-01-01'` |
| `<=` | Menor o igual | `WHERE stock <= 10` |

Los textos van entre **comillas simples** (`'Asunción'`). Los números van sin comillas (`100`). Las fechas también van entre comillas simples, en formato `'YYYY-MM-DD'`.

### Combinar condiciones con AND, OR y NOT

```sql
-- Clientes de Asunción que se registraron en 2024
SELECT nombre, fecha_registro
FROM customers
WHERE ciudad = 'Asunción'
  AND fecha_registro >= '2024-01-01'
  AND fecha_registro < '2025-01-01';
```

`AND` exige que **todas** las condiciones se cumplan. `OR` exige que **al menos una** se cumpla:

```sql
-- Clientes de Asunción O Encarnación
SELECT nombre, ciudad
FROM customers
WHERE ciudad = 'Asunción'
   OR ciudad = 'Encarnación';
```

`NOT` niega una condición:

```sql
-- Clientes que NO son de Asunción
SELECT nombre, ciudad
FROM customers
WHERE NOT (ciudad = 'Asunción');
```

> Los paréntesis son importantes. `WHERE (cond1 OR cond2) AND cond3` no es lo mismo que `WHERE cond1 OR (cond2 AND cond3)`. Si tenés dudas, usá paréntesis para dejar explícito el orden de evaluación.

### IN: una lista de valores

Cuando querés comparar contra varios valores, `IN` es más limpio que encadenar `OR`:

```sql
-- Con OR (funciona pero es verboso)
WHERE ciudad = 'Asunción'
   OR ciudad = 'Encarnación'
   OR ciudad = 'Ciudad del Este';

-- Con IN (más limpio)
WHERE ciudad IN ('Asunción', 'Encarnación', 'Ciudad del Este');
```

### BETWEEN: rangos

Para rangos de valores, `BETWEEN` es más legible que dos comparaciones con `>=` y `<=`:

```sql
-- Montos entre 100 y 500
SELECT order_id, monto
FROM orders
WHERE monto BETWEEN 100 AND 500;
```

`BETWEEN` incluye los extremos. `BETWEEN 100 AND 500` es equivalente a `>= 100 AND <= 500`.

### LIKE: búsqueda de patrones

`LIKE` permite buscar texto que coincida con un **patrón**. Usa dos comodines:

- `%` : cero, uno o muchos caracteres cualesquiera.
- `_` : exactamente un carácter cualquiera.

```sql
-- Clientes cuyo nombre EMPIEZA con 'Mar'
SELECT nombre FROM customers WHERE nombre LIKE 'Mar%';
-- Resultados posibles: 'María', 'Marcos', 'Marta' (no, empieza con 'Mart')

-- Clientes cuyo nombre TERMINA con 'ez'
SELECT nombre FROM customers WHERE nombre LIKE '%ez';
-- Resultados posibles: 'Pérez', 'González', 'López'

-- Clientes cuyo nombre CONTIENE 'an'
SELECT nombre FROM customers WHERE nombre LIKE '%an%';
-- Resultados posibles: 'Juan', 'Ana', 'Mariano'

-- Nombres de exactamente 4 letras que empiezan con 'J'
SELECT nombre FROM customers WHERE nombre LIKE 'J___';
-- Resultados posibles: 'Juan', 'José', 'Juli'
```

> **Cuidado con la mayúscula/minúscula:** en SQLite `LIKE` es *case-insensitive* para caracteres ASCII (no distingue `'a'` de `'A'`), pero en PostgreSQL sí distingue. Para búsquedas sin distinción en PostgreSQL usá `ILIKE` en vez de `LIKE`.

---

## Ordenar con ORDER BY

Los resultados de una consulta no tienen un orden garantizado a menos que lo pidas explícitamente.

```sql
SELECT nombre, fecha_registro
FROM customers
ORDER BY fecha_registro DESC;
```

- `ASC` (ascendente): del más chico al más grande. Es el valor **por defecto** — si no especificás nada, ordena ascendente.
- `DESC` (descendente): del más grande al más chico.

Podés ordenar por varias columnas. La primera es la prioridad principal; si hay empate, se desempata con la segunda:

```sql
-- Primero por ciudad (alfabético), y dentro de cada ciudad, por fecha de registro (más reciente primero)
SELECT nombre, ciudad, fecha_registro
FROM customers
ORDER BY ciudad ASC, fecha_registro DESC;
```

En este ejemplo todos los clientes de Asunción aparecen juntos, ordenados del más reciente al más antiguo. Luego los de Ciudad del Este, y así.

También podés ordenar por el número de columna (aunque es menos legible):

```sql
SELECT nombre, ciudad FROM customers ORDER BY 2, 1;
-- Ordena por la 2da columna (ciudad), luego por la 1ra (nombre)
```

> Mejor usar el nombre de la columna. Si alguien cambia el orden de las columnas en el `SELECT`, tu `ORDER BY 2` puede romperse silenciosamente sin dar error.

---

## Limitar resultados con LIMIT

Cuando explorás datos, rara vez querés las 500.000 filas de una tabla. `LIMIT` restringe la cantidad de filas devueltas:

```sql
SELECT * FROM orders LIMIT 10;
```

Esto devuelve solo las primeras 10 filas.

En SQLite y PostgreSQL, `LIMIT` te da las primeras N filas (en el orden definido por `ORDER BY`, o en orden arbitrario si no especificaste). En SQL Server y Oracle la sintaxis es distinta (`TOP` y `ROWNUM` respectivamente), pero el concepto es idéntico.

`LIMIT` con `OFFSET` sirve para paginar:

```sql
-- Filas 11 a 20
SELECT * FROM orders ORDER BY order_id LIMIT 10 OFFSET 10;

-- Filas 21 a 30
SELECT * FROM orders ORDER BY order_id LIMIT 10 OFFSET 20;
```

---

## DDL, DML y DCL: los tres dialectos de SQL

No todo en SQL es consultar datos. Los comandos SQL se agrupan en tres categorías:

### DDL (Data Definition Language) — Definir estructuras

Crean, modifican o eliminan la estructura de la base de datos (tablas, índices, vistas).

```sql
CREATE TABLE productos (
    id INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2),
    categoria VARCHAR(50)
);

ALTER TABLE productos ADD COLUMN stock INT DEFAULT 0;

DROP TABLE productos;
```

No te asustes con esta sintaxis ahora. La veremos en detalle en la práctica de la sección 5.7.

### DML (Data Manipulation Language) — Manipular datos

Insertan, modifican, eliminan y consultan los datos dentro de las tablas. Es lo que más vas a usar como analista.

```sql
-- Insertar
INSERT INTO customers (nombre, ciudad) VALUES ('Carlos Ruiz', 'Asunción');

-- Modificar
UPDATE customers SET ciudad = 'Luque' WHERE customer_id = 4;

-- Eliminar
DELETE FROM customers WHERE customer_id = 4;

-- Consultar (el 90% de tu trabajo)
SELECT nombre, ciudad FROM customers WHERE fecha_registro >= '2025-01-01';
```

### DCL (Data Control Language) — Controlar acceso

Manejan permisos y seguridad. `GRANT` da permisos; `REVOKE` los quita.

Como analista rara vez escribirás DCL; eso es tarea del administrador de base de datos (DBA). Pero conviene saber que existe.

---

## Poniendo todo junto: una consulta completa

Vamos a armar una consulta que combine todo lo que vimos. Imaginemos esta base de datos:

**Tabla `customers`:**

| customer_id | nombre | ciudad | fecha_registro |
|---|---|---|---|
| 1 | María Gómez | Asunción | 2024-01-15 |
| 2 | Juan Pérez | Encarnación | 2024-02-20 |
| 3 | Ana López | Ciudad del Este | 2024-03-10 |
| 4 | Pedro Martínez | Asunción | 2025-01-05 |
| 5 | Laura Benítez | Luque | 2024-06-18 |
| 6 | Diego Rojas | Asunción | 2025-02-14 |
| 7 | Carmen Ortiz | Encarnación | 2024-11-30 |

**Tabla `orders`:**

| order_id | customer_id | fecha | monto |
|---|---|---|---|
| 101 | 1 | 2025-03-01 | 250.00 |
| 102 | 1 | 2025-03-15 | 180.00 |
| 103 | 3 | 2025-03-10 | 420.00 |
| 104 | 4 | 2025-04-05 | 95.00 |
| 105 | 6 | 2025-04-12 | 310.00 |
| 106 | 7 | 2025-03-22 | 150.00 |
| 107 | 2 | 2025-04-01 | 500.00 |

Ahora, una consulta que pida: "clientes de Asunción que se registraron en 2025, ordenados alfabéticamente":

```sql
SELECT nombre, fecha_registro
FROM customers
WHERE ciudad = 'Asunción'
  AND fecha_registro >= '2025-01-01'
ORDER BY nombre ASC;
```

Resultado:

| nombre | fecha_registro |
|---|---|
| Diego Rojas | 2025-02-14 |
| Pedro Martínez | 2025-01-05 |

Otra consulta: "montos de pedidos entre 100 y 400, ordenados del más caro al más barato, solo los primeros 3":

```sql
SELECT order_id, monto
FROM orders
WHERE monto BETWEEN 100 AND 400
ORDER BY monto DESC
LIMIT 3;
```

Resultado:

| order_id | monto |
|---|---|
| 103 | 420.00 |  *(No, 420 > 400. Lo excluye.)*

Corrección: `BETWEEN 100 AND 400` incluye 100 y 400. 420 queda fuera.

| order_id | monto |
|---|---|
| 105 | 310.00 |
| 101 | 250.00 |
| 102 | 180.00 |

---

## Orden de ejecución de una consulta

Leemos SQL así:

```sql
SELECT nombre           -- 4. Proyectar (quedarse con estas columnas)
FROM customers          -- 1. Leer de esta tabla
WHERE ciudad = 'Asunción' -- 2. Filtrar filas
ORDER BY nombre;        -- 3. Ordenar
```

Pero la base de datos **ejecuta** en un orden distinto al que leemos:

```mermaid
flowchart LR
    subgraph ESCRITURA["✍️ Vos escribís"]
        direction LR
        S1["SELECT"] --> S2["FROM"] --> S3["WHERE"] --> S4["ORDER BY"] --> S5["LIMIT"]
    end
    subgraph EJECUCION["⚙️ El motor ejecuta"]
        direction LR
        E1["FROM"] --> E2["WHERE"] --> E3["SELECT"] --> E4["ORDER BY"] --> E5["LIMIT"]
    end
    ESCRITURA -.->|"no coincide"| EJECUCION
```

1. **FROM** — identifica la tabla de origen.
2. **WHERE** — filtra las filas que no cumplen la condición.
3. **ORDER BY** — ordena las filas que sobrevivieron al filtro.
4. **SELECT** — elige las columnas a mostrar (y calcula expresiones si las hay).
5. **LIMIT** — recorta el resultado a N filas.

Esto explica por qué no podés usar alias de columna en el `WHERE` (todavía no se calcularon), pero sí en el `ORDER BY`:

```sql
-- ❌ NO funciona: el alias 'precio_final' se define en SELECT, pero WHERE se ejecuta antes
SELECT monto * 1.1 AS precio_final
FROM orders
WHERE precio_final > 100;

-- ✅ Funciona: ORDER BY se ejecuta después de SELECT
SELECT monto * 1.1 AS precio_final
FROM orders
ORDER BY precio_final DESC;
```

---

## Resumen

- Una base de datos relacional organiza los datos en **tablas** conectadas por **claves primarias** y **foráneas**.
- `SELECT` elige columnas, `FROM` declara la tabla de origen.
- `WHERE` filtra filas con operadores de comparación (`=`, `>`, `<`), lógicos (`AND`, `OR`, `NOT`), listas (`IN`), rangos (`BETWEEN`) y patrones (`LIKE`).
- `ORDER BY` ordena los resultados. `LIMIT` los restringe a N filas.
- El orden de ejecución real es: FROM → WHERE → ORDER BY → SELECT → LIMIT.
- SQL no distingue mayúsculas/minúsculas, pero por convención escribimos palabras clave en MAYÚSCULAS.
- Las fechas van entre comillas simples en formato `'YYYY-MM-DD'`. Los textos también con comillas simples.

---

▶ [Siguiente: 5.2 Agregaciones y agrupamientos](02-agregaciones-y-agrupamientos.md)

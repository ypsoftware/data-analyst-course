# 10.6: 🔧 Práctica — consultas avanzadas

**Concepto:** aplicar window functions, tipos complejos y modelado dimensional en ejercicios progresivos, usando datos realistas de un negocio de retail.

> ⬅ [Anterior: 10.5 Ética de datos en SQL](05-etica-de-datos-en-sql.md)

---

## Preparación del entorno

### Requisitos previos

Completaste el Módulo 5 (SQL fundamental) y tenés:
- SQLite (viene con Python) o PostgreSQL instalado
- Un editor SQL (TablePlus, DBeaver, DataGrip o la extensión SQLite de VS Code)
- Python 3 con pandas y matplotlib (opcional para la parte de integración)

---

## Conjunto de datos: SuperStore Retail

Creá una base de datos nueva y ejecutá el siguiente script para generar las tablas de ejemplo:

```sql
-- ============================================
-- ESQUEMA TRANSACCIONAL (OLTP)
-- ============================================

-- Tabla de clientes
CREATE TABLE clientes (
    cliente_id  INTEGER PRIMARY KEY,
    nombre      VARCHAR(100),
    ciudad      VARCHAR(50),
    region      VARCHAR(20),
    segmento    VARCHAR(20),
    fecha_reg   DATE
);

-- Tabla de productos
CREATE TABLE productos (
    producto_id INTEGER PRIMARY KEY,
    nombre      VARCHAR(100),
    categoria   VARCHAR(30),
    subcategoria VARCHAR(30),
    marca       VARCHAR(30),
    precio_base DECIMAL(10,2)
);

-- Tabla de vendedores
CREATE TABLE vendedores (
    vendedor_id INTEGER PRIMARY KEY,
    nombre      VARCHAR(100),
    tienda      VARCHAR(50),
    fecha_ingreso DATE
);

-- Tabla de órdenes (tabla de hechos del sistema transaccional)
CREATE TABLE ordenes (
    orden_id    INTEGER PRIMARY KEY,
    cliente_id  INTEGER REFERENCES clientes(cliente_id),
    producto_id INTEGER REFERENCES productos(producto_id),
    vendedor_id INTEGER REFERENCES vendedores(vendedor_id),
    fecha       DATE NOT NULL,
    cantidad    INTEGER NOT NULL,
    monto       DECIMAL(10,2) NOT NULL,
    descuento   DECIMAL(10,2) DEFAULT 0,
    estado      VARCHAR(20) DEFAULT 'completada'
);

-- ============================================
-- DATOS DE EJEMPLO
-- ============================================

-- Clientes
INSERT INTO clientes VALUES
(1,  'María González', 'Asunción',   'Central',   'Premium',  '2023-05-12'),
(2,  'Carlos Benítez', 'Encarnación','Sur',       'Regular',  '2024-01-20'),
(3,  'Laura Martínez', 'Asunción',   'Central',   'Regular',  '2023-08-03'),
(4,  'Pedro Ramírez',  'CDE',        'Este',      'Premium',  '2024-06-15'),
(5,  'Ana Villalba',   'Encarnación','Sur',       'Nuevo',    '2025-01-10'),
(6,  'Diego López',    'Asunción',   'Central',   'Regular',  '2024-03-22'),
(7,  'Carmen Rivas',   'CDE',        'Este',      'Premium',  '2024-07-30'),
(8,  'Jorge Acosta',   'Asunción',   'Central',   'Nuevo',    '2025-02-05'),
(9,  'Sofía Ortega',   'Encarnación','Sur',       'Regular',  '2023-11-18'),
(10, 'Roberto Núñez',  'CDE',        'Este',      'Regular',  '2024-09-01');

-- Productos
INSERT INTO productos VALUES
(100, 'Laptop Pro 15"',    'Tecnología', 'Computación', 'MegaTech', 1200.00),
(101, 'Monitor 27" 4K',    'Tecnología', 'Monitores',   'MegaTech', 450.00),
(102, 'Teclado Mecánico',  'Tecnología', 'Accesorios',  'KeySoft',  89.99),
(103, 'Silla Ergonómica',  'Muebles',    'Oficina',     'ComfortCo',350.00),
(104, 'Escritorio',        'Muebles',    'Oficina',     'ComfortCo',280.00),
(105, 'Mouse Inalámbrico', 'Tecnología', 'Accesorios',  'KeySoft',  45.00),
(106, 'Webcam HD',         'Tecnología', 'Accesorios',  'VisionPro',65.00),
(107, 'Impresora Láser',   'Tecnología', 'Impresión',   'PrintMax', 320.00),
(108, 'Papel A4 (resma)',  'Insumos',    'Papelería',   'PaperCo',  12.50),
(109, 'Tóner Negro',       'Insumos',    'Impresión',   'PrintMax', 85.00);

-- Vendedores
INSERT INTO vendedores VALUES
(1, 'Andrés Silva',   'Tienda Centro', '2022-03-01'),
(2, 'Beatriz Rojas',  'Tienda Centro', '2023-06-15'),
(3, 'César Mendoza',  'Tienda Norte',  '2022-09-01'),
(4, 'Diana Paredes',  'Tienda Norte',  '2024-01-10'),
(5, 'Esteban Gómez',  'Tienda Online', '2021-06-01');

-- Órdenes (24 meses de datos simulados)
INSERT INTO ordenes (orden_id, cliente_id, producto_id, vendedor_id, fecha, cantidad, monto, descuento, estado) VALUES
-- 2024 Q1
(1,  1, 100, 1, '2024-01-05', 1, 1200.00, 0,    'completada'),
(2,  3, 105, 1, '2024-01-06', 2, 90.00,   0,    'completada'),
(3,  4, 100, 3, '2024-01-12', 1, 1200.00, 100,  'completada'),
(4,  2, 103, 4, '2024-01-18', 1, 350.00,  0,    'completada'),
(5,  6, 102, 1, '2024-02-03', 1, 89.99,   0,    'completada'),
(6,  7, 101, 3, '2024-02-09', 2, 900.00,  50,   'completada'),
(7,  1, 106, 1, '2024-02-14', 1, 65.00,   0,    'completada'),
(8,  9, 100, 4, '2024-02-20', 1, 1200.00, 200,  'cancelada'),
(9,  3, 104, 2, '2024-02-25', 1, 280.00,  0,    'completada'),
(10, 10,107, 3, '2024-03-01', 1, 320.00,  0,    'completada'),
(11, 6, 100, 2, '2024-03-07', 1, 1200.00, 0,    'completada'),
(12, 4, 103, 3, '2024-03-15', 2, 700.00,  0,    'completada'),
-- 2024 Q2
(13, 1, 108, 1, '2024-04-03', 5, 62.50,   0,    'completada'),
(14, 2, 101, 4, '2024-04-10', 1, 450.00,  0,    'completada'),
(15, 7, 109, 3, '2024-04-18', 3, 255.00,  10,   'completada'),
(16, 3, 100, 1, '2024-05-02', 1, 1200.00, 0,    'completada'),
(17, 9, 105, 4, '2024-05-09', 1, 45.00,   0,    'completada'),
(18, 10,102, 3, '2024-05-15', 1, 89.99,   0,    'completada'),
(19, 6, 103, 2, '2024-05-22', 1, 350.00,  0,    'cancelada'),
(20, 8, 100, 5, '2024-06-01', 1, 1200.00, 50,   'completada'),
(21, 4, 107, 3, '2024-06-08', 1, 320.00,  0,    'completada'),
(22, 1, 104, 1, '2024-06-15', 1, 280.00,  0,    'completada'),
-- 2024 Q3
(23, 3, 101, 1, '2024-07-02', 1, 450.00,  0,    'completada'),
(24, 10,100, 3, '2024-07-10', 1, 1200.00, 150,  'completada'),
(25, 5, 103, 4, '2024-07-18', 1, 350.00,  0,    'completada'),
(26, 7, 106, 3, '2024-08-05', 2, 130.00,  0,    'completada'),
(27, 2, 100, 4, '2024-08-12', 1, 1200.00, 0,    'completada'),
(28, 6, 109, 2, '2024-08-20', 2, 170.00,  0,    'completada'),
(29, 9, 104, 4, '2024-09-03', 1, 280.00,  0,    'completada'),
(30, 1, 102, 1, '2024-09-10', 2, 179.98,  0,    'completada'),
(31, 4, 105, 3, '2024-09-18', 3, 135.00,  0,    'completada'),
(32, 8, 100, 5, '2024-09-25', 1, 1200.00, 200,  'completada'),
-- 2024 Q4
(33, 3, 108, 1, '2024-10-03', 10, 125.00,  0,   'completada'),
(34, 10,103, 3, '2024-10-10', 1, 350.00,   0,   'completada'),
(35, 5, 106, 4, '2024-10-17', 1, 65.00,    0,   'completada'),
(36, 7, 100, 3, '2024-11-01', 1, 1200.00,  100, 'completada'),
(37, 2, 107, 4, '2024-11-08', 1, 320.00,   0,   'completada'),
(38, 6, 101, 2, '2024-11-15', 1, 450.00,   0,   'completada'),
(39, 1, 109, 1, '2024-11-22', 4, 340.00,   20,  'completada'),
(40, 9, 100, 4, '2024-12-03', 1, 1200.00,  0,   'completada'),
(41, 4, 104, 3, '2024-12-10', 1, 280.00,   0,   'completada'),
(42, 8, 105, 5, '2024-12-17', 1, 45.00,    0,   'completada'),
(43, 3, 100, 1, '2024-12-22', 1, 1200.00,  0,   'completada'),
-- 2025 Q1
(44, 1, 101, 1, '2025-01-05', 1, 450.00,   0,   'completada'),
(45, 5, 100, 4, '2025-01-08', 1, 1200.00,  0,   'completada'),
(46, 2, 108, 4, '2025-01-12', 8, 100.00,   0,   'completada'),
(47, 10,102, 3, '2025-01-15', 1, 89.99,    0,   'completada'),
(48, 7, 106, 3, '2025-01-20', 3, 195.00,   0,   'completada'),
(49, 3, 103, 1, '2025-02-03', 1, 350.00,   0,   'completada'),
(50, 6, 100, 2, '2025-02-08', 1, 1200.00,  0,   'completada'),
(51, 9, 109, 4, '2025-02-12', 5, 425.00,   25,  'completada'),
(52, 4, 104, 3, '2025-02-15', 2, 560.00,   0,   'completada'),
(53, 1, 107, 1, '2025-02-20', 1, 320.00,   0,   'completada'),
(54, 8, 101, 5, '2025-03-01', 1, 450.00,   0,   'completada'),
(55, 2, 100, 4, '2025-03-05', 1, 1200.00,  0,   'completada'),
(56, 5, 105, 4, '2025-03-10', 1, 45.00,    0,   'completada'),
(57, 7, 103, 3, '2025-03-14', 1, 350.00,   0,   'completada'),
(58, 10,100, 3, '2025-03-18', 1, 1200.00,  100, 'completada'),
(59, 3, 106, 1, '2025-03-22', 2, 130.00,   0,   'completada'),
(60, 6, 109, 2, '2025-03-28', 3, 255.00,   0,   'completada'),
-- 2025 Q2
(61, 4, 100, 3, '2025-04-02', 1, 1200.00,  0,   'completada'),
(62, 1, 103, 1, '2025-04-08', 1, 350.00,   0,   'completada'),
(63, 9, 107, 4, '2025-04-12', 1, 320.00,   0,   'completada'),
(64, 2, 106, 4, '2025-04-15', 1, 65.00,    0,   'completada'),
(65, 8, 100, 5, '2025-05-01', 1, 1200.00,  0,   'completada'),
(66, 5, 103, 4, '2025-05-05', 1, 350.00,   0,   'completada'),
(67, 10,101, 3, '2025-05-10', 2, 900.00,   50,  'completada'),
(68, 3, 104, 1, '2025-05-12', 1, 280.00,   0,   'completada'),
(69, 7, 109, 3, '2025-05-15', 2, 170.00,   0,   'completada'),
(70, 6, 107, 2, '2025-06-02', 1, 320.00,   0,   'completada'),
(71, 1, 100, 1, '2025-06-05', 1, 1200.00,  0,   'completada'),
(72, 4, 101, 3, '2025-06-10', 1, 450.00,   0,   'completada'),
(73, 9, 100, 4, '2025-06-12', 1, 1200.00,  0,   'completada'),
(74, 2, 108, 4, '2025-06-15', 12, 150.00,  0,   'completada'),
(75, 8, 105, 5, '2025-06-20', 2, 90.00,    0,   'completada');

-- ============================================
-- ÍNDICES
-- ============================================
CREATE INDEX idx_ordenes_fecha ON ordenes(fecha);
CREATE INDEX idx_ordenes_cliente ON ordenes(cliente_id);
CREATE INDEX idx_ordenes_producto ON ordenes(producto_id);
CREATE INDEX idx_ordenes_vendedor ON ordenes(vendedor_id);
```

---

## Ejercicio 1 — Ranking y numeración de filas

**Objetivo:** dominar `ROW_NUMBER()`, `RANK()` y `DENSE_RANK()`.

### 1.1 Primer orden de cada cliente

Encontrá la primera orden de cada cliente (por fecha):

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT cliente_id, fecha, monto, producto_id
FROM (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY cliente_id ORDER BY fecha) AS rn
    FROM ordenes
    WHERE estado = 'completada'
) sub
WHERE rn = 1
ORDER BY cliente_id;
```
</details>

### 1.2 Ranking de vendedores por mes

Asigná un ranking a cada vendedor según su venta total mensual. Si dos vendedores empatan, deben compartir el mismo ranking:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
WITH ventas_mensuales AS (
    SELECT 
        v.nombre AS vendedor,
        STRFTIME('%Y-%m', o.fecha) AS mes,
        SUM(o.monto) AS total_ventas
    FROM ordenes o
    JOIN vendedores v ON o.vendedor_id = v.vendedor_id
    WHERE o.estado = 'completada'
    GROUP BY v.nombre, STRFTIME('%Y-%m', o.fecha)
)
SELECT 
    vendedor,
    mes,
    total_ventas,
    RANK() OVER (PARTITION BY mes ORDER BY total_ventas DESC) AS ranking
FROM ventas_mensuales
ORDER BY mes, ranking;
```
</details>

### 1.3 Top 3 productos por categoría

Mostrá los 3 productos más vendidos de cada categoría (por cantidad de unidades):

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
WITH ventas_producto AS (
    SELECT 
        p.categoria,
        p.nombre AS producto,
        SUM(o.cantidad) AS unidades_vendidas
    FROM ordenes o
    JOIN productos p ON o.producto_id = p.producto_id
    WHERE o.estado = 'completada'
    GROUP BY p.categoria, p.nombre
)
SELECT categoria, producto, unidades_vendidas, ranking
FROM (
    SELECT *,
           DENSE_RANK() OVER (PARTITION BY categoria ORDER BY unidades_vendidas DESC) AS ranking
    FROM ventas_producto
) sub
WHERE ranking <= 3
ORDER BY categoria, ranking;
```
</details>

---

## Ejercicio 2 — LAG, LEAD y comparaciones temporales

**Objetivo:** calcular variaciones mes a mes y diferencias entre periodos.

### 2.1 Crecimiento mensual de ventas

Calculá la variación porcentual de ventas mes a mes para toda la empresa:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
WITH ventas_por_mes AS (
    SELECT 
        STRFTIME('%Y-%m', fecha) AS mes,
        SUM(monto) AS total
    FROM ordenes
    WHERE estado = 'completada'
    GROUP BY STRFTIME('%Y-%m', fecha)
)
SELECT 
    mes,
    total,
    LAG(total) OVER (ORDER BY mes) AS mes_anterior,
    ROUND(
        (total - LAG(total) OVER (ORDER BY mes)) * 100.0 
        / NULLIF(LAG(total) OVER (ORDER BY mes), 0),
        1
    ) AS crecimiento_pct
FROM ventas_por_mes
ORDER BY mes;
```
</details>

### 2.2 Días entre órdenes por cliente

Para cada cliente, calculá cuántos días pasaron entre una orden y la siguiente:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    c.nombre,
    o.orden_id,
    o.fecha,
    LEAD(o.fecha) OVER (PARTITION BY o.cliente_id ORDER BY o.fecha) AS siguiente_fecha,
    JULIANDAY(LEAD(o.fecha) OVER (PARTITION BY o.cliente_id ORDER BY o.fecha)) 
    - JULIANDAY(o.fecha) AS dias_hasta_siguiente
FROM ordenes o
JOIN clientes c ON o.cliente_id = c.cliente_id
WHERE o.estado = 'completada'
ORDER BY c.nombre, o.fecha;
```

**Nota:** `JULIANDAY()` es de SQLite. En PostgreSQL usarías `siguiente_fecha - fecha` directamente. En MySQL: `DATEDIFF(siguiente_fecha, fecha)`.
</details>

---

## Ejercicio 3 — Agregaciones acumuladas y móviles

**Objetivo:** aplicar sumas acumuladas y promedios móviles.

### 3.1 Venta acumulada por vendedor

Mostrá la venta acumulada de cada vendedor a lo largo del tiempo:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    v.nombre AS vendedor,
    o.fecha,
    o.monto,
    SUM(o.monto) OVER (
        PARTITION BY v.nombre 
        ORDER BY o.fecha
    ) AS venta_acumulada
FROM ordenes o
JOIN vendedores v ON o.vendedor_id = v.vendedor_id
WHERE o.estado = 'completada'
ORDER BY v.nombre, o.fecha;
```
</details>

### 3.2 Promedio móvil de ventas de 3 meses

Calculá el promedio móvil de ventas de los últimos 3 meses para la empresa completa:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
WITH ventas_mensuales AS (
    SELECT 
        STRFTIME('%Y-%m', fecha) AS mes,
        SUM(monto) AS total
    FROM ordenes
    WHERE estado = 'completada'
    GROUP BY STRFTIME('%Y-%m', fecha)
)
SELECT 
    mes,
    total,
    ROUND(
        AVG(total) OVER (
            ORDER BY mes 
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ), 2
    ) AS prom_movil_3m
FROM ventas_mensuales
ORDER BY mes;
```
</details>

### 3.3 Porcentaje del total que representa cada venta

Para cada orden, mostrá qué porcentaje representa del total de ventas de su vendedor:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    v.nombre,
    o.orden_id,
    o.monto,
    ROUND(
        o.monto * 100.0 / SUM(o.monto) OVER (PARTITION BY v.nombre),
        1
    ) AS pct_del_total_vendedor
FROM ordenes o
JOIN vendedores v ON o.vendedor_id = v.vendedor_id
WHERE o.estado = 'completada'
ORDER BY v.nombre, o.fecha;
```
</details>

---

## Ejercicio 4 — JSON y arrays

**Objetivo:** consultar y manipular datos semiestructurados.

### 4.1 Tabla de eventos en JSON

Vas a trabajar con una tabla que almacena logs de navegación en una columna JSON. Ejecutá este script para crearla (requiere PostgreSQL):

```sql
-- ⚠️ Este ejercicio requiere PostgreSQL (no SQLite)
CREATE TABLE eventos_app (
    id         SERIAL PRIMARY KEY,
    usuario_id INTEGER,
    sesion_id  VARCHAR(50),
    payload    JSONB,
    ocurrido   TIMESTAMP DEFAULT NOW()
);

INSERT INTO eventos_app (usuario_id, sesion_id, payload) VALUES
(1,  's1', '{"pagina": "/home", "duracion_seg": 45, "clicks": 3, "origen": "google"}'),
(1,  's1', '{"pagina": "/productos", "duracion_seg": 120, "clicks": 8, "scroll": 0.75, "productos_vistos": [101, 102, 105]}'),
(1,  's1', '{"pagina": "/carrito", "clicks": 2, "items": [{"id": 101, "cant": 1}]}'),
(2,  's2', '{"pagina": "/home", "duracion_seg": 20, "clicks": 1, "origen": "directo"}'),
(2,  's2', '{"pagina": "/productos", "duracion_seg": 300, "clicks": 15, "scroll": 0.9, "productos_vistos": [103, 104]}'),
(3,  's3', '{"pagina": "/home", "duracion_seg": 10, "clicks": 0, "origen": "instagram"}'),
(3,  's3', '{"pagina": "/contacto", "duracion_seg": 60, "clicks": 2}');
```

### 4.2 Consultas sobre JSON

Respondé las siguientes preguntas con consultas SQL:

**a) Sesiones que incluyeron la página `/productos` y duraron más de 100 segundos:**

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT DISTINCT sesion_id
FROM eventos_app
WHERE payload->>'pagina' = '/productos'
  AND (payload->>'duracion_seg')::INT > 100;
```
</details>

**b) Para cada sesión, mostrar el origen de tráfico (campo `origen`):**

El campo `origen` solo existe en la página `/home`. La consulta debe mostrar el origen para todas las filas de la sesión:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    e.sesion_id,
    e.id AS evento_id,
    e.payload->>'pagina' AS pagina,
    (SELECT e2.payload->>'origen' 
     FROM eventos_app e2 
     WHERE e2.sesion_id = e.sesion_id 
       AND e2.payload->>'origen' IS NOT NULL 
     LIMIT 1) AS origen_trafico
FROM eventos_app e
ORDER BY e.sesion_id, e.id;
```
</details>

**c) Aplanar los productos vistos por cada usuario:**

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    e.usuario_id,
    e.sesion_id,
    producto_id::INT
FROM eventos_app e,
     LATERAL jsonb_array_elements(e.payload->'productos_vistos') AS producto_id
WHERE e.payload ? 'productos_vistos'
ORDER BY e.usuario_id, e.sesion_id;
```
</details>

---

## Ejercicio 5 — Modelado dimensional

**Objetivo:** diseñar un esquema estrella a partir de la base transaccional.

### 5.1 Crear tabla de dimensión de fechas

Creá una `dim_fecha` con una fila por día, incluyendo columnas precalculadas:

```sql
-- Escribí tu consulta aquí (sintaxis PostgreSQL)
```

<details>
<summary>✅ Ver solución</summary>

```sql
-- PostgreSQL
CREATE TABLE dim_fecha AS
SELECT 
    TO_CHAR(d, 'YYYYMMDD')::INT AS fecha_id,
    d::DATE AS fecha,
    EXTRACT(YEAR FROM d)::INT AS anio,
    EXTRACT(MONTH FROM d)::INT AS mes,
    TO_CHAR(d, 'Month') AS nombre_mes,
    EXTRACT(QUARTER FROM d)::INT AS trimestre,
    EXTRACT(DOW FROM d)::INT AS dia_semana,
    TO_CHAR(d, 'Day') AS nombre_dia,
    EXTRACT(DOW FROM d) IN (0, 6) AS es_fin_de_semana
FROM generate_series('2024-01-01'::DATE, '2025-12-31'::DATE, '1 day') AS d;

-- Versión SQLite (más limitada)
CREATE TABLE dim_fecha AS
WITH RECURSIVE fechas(fecha) AS (
    SELECT DATE('2024-01-01')
    UNION ALL
    SELECT DATE(fecha, '+1 day') FROM fechas WHERE fecha < DATE('2025-12-31')
)
SELECT 
    CAST(STRFTIME('%Y%m%d', fecha) AS INTEGER) AS fecha_id,
    fecha,
    CAST(STRFTIME('%Y', fecha) AS INTEGER) AS anio,
    CAST(STRFTIME('%m', fecha) AS INTEGER) AS mes,
    CASE STRFTIME('%m', fecha)
        WHEN '01' THEN 'Enero' WHEN '02' THEN 'Febrero' WHEN '03' THEN 'Marzo'
        WHEN '04' THEN 'Abril' WHEN '05' THEN 'Mayo' WHEN '06' THEN 'Junio'
        WHEN '07' THEN 'Julio' WHEN '08' THEN 'Agosto' WHEN '09' THEN 'Septiembre'
        WHEN '10' THEN 'Octubre' WHEN '11' THEN 'Noviembre' WHEN '12' THEN 'Diciembre'
    END AS nombre_mes,
    CAST(STRFTIME('%m', fecha) AS INTEGER) AS trimestre,
    STRFTIME('%w', fecha) AS dia_semana
FROM fechas;
```
</details>

### 5.2 Crear tabla de hechos `fact_ventas`

Creá la tabla de hechos reemplazando `fecha` por `fecha_id` y agregando una columna calculada de `margen` (asumí un costo del 60% del monto):

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
CREATE TABLE fact_ventas AS
SELECT 
    o.orden_id,
    CAST(STRFTIME('%Y%m%d', o.fecha) AS INTEGER) AS fecha_id,
    o.cliente_id,
    o.producto_id,
    o.vendedor_id,
    o.cantidad,
    o.monto,
    o.descuento,
    o.monto - o.descuento AS monto_neto,
    ROUND(o.monto * 0.6, 2) AS costo,
    ROUND((o.monto - o.descuento) - (o.monto * 0.6), 2) AS margen,
    CASE WHEN o.estado = 'completada' THEN 1 ELSE 0 END AS es_venta_valida
FROM ordenes o;
```
</details>

### 5.3 Consulta analítica sobre el esquema estrella

Usando `fact_ventas` y `dim_fecha`, calculá las ventas netas mensuales por región en 2025:

```sql
-- Escribí tu consulta aquí
```

<details>
<summary>✅ Ver solución</summary>

```sql
SELECT 
    df.anio,
    df.nombre_mes,
    df.mes,
    c.region,
    SUM(fv.monto_neto) AS venta_neta,
    COUNT(DISTINCT fv.cliente_id) AS clientes_activos,
    ROUND(AVG(fv.monto_neto), 2) AS ticket_promedio
FROM fact_ventas fv
JOIN dim_fecha df ON fv.fecha_id = df.fecha_id
JOIN clientes c ON fv.cliente_id = c.cliente_id
WHERE fv.es_venta_valida = 1
  AND df.anio = 2025
GROUP BY df.anio, df.nombre_mes, df.mes, c.region
ORDER BY df.mes, c.region;
```
</details>

---

## Ejercicio 6 — Integración SQL + Python

**Objetivo:** consultar la base desde Python, transformar datos y visualizar.

```python
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Conectar a la base
conn = sqlite3.connect('superstore.db')

# 6.1 Ventas mensuales de todo el período
df_mensual = pd.read_sql("""
    SELECT 
        STRFTIME('%Y-%m', fecha) AS mes,
        SUM(CASE WHEN estado = 'completada' THEN monto ELSE 0 END) AS ventas,
        SUM(CASE WHEN estado = 'cancelada' THEN monto ELSE 0 END) AS cancelaciones,
        COUNT(CASE WHEN estado = 'completada' THEN 1 END) AS ordenes
    FROM ordenes
    GROUP BY 1
    ORDER BY 1
""", conn)

print(df_mensual.head(10))

# 6.2 Gráfico de ventas mensuales
df_mensual['mes_dt'] = pd.to_datetime(df_mensual['mes'])
plt.figure(figsize=(12, 5))
plt.plot(df_mensual['mes_dt'], df_mensual['ventas'], marker='o', linewidth=2)
plt.title('Ventas mensuales — SuperStore Retail (2024–2025)')
plt.xlabel('Mes')
plt.ylabel('Ventas (USD)')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('ventas_mensuales.png')
plt.show()

# 6.3 Top 5 clientes con su gasto acumulado usando window function desde Python
df_clientes = pd.read_sql("""
    SELECT nombre, total_gastado, ranking
    FROM (
        SELECT 
            c.nombre,
            SUM(o.monto) AS total_gastado,
            RANK() OVER (ORDER BY SUM(o.monto) DESC) AS ranking
        FROM ordenes o
        JOIN clientes c ON o.cliente_id = c.cliente_id
        WHERE o.estado = 'completada'
        GROUP BY c.nombre
    ) sub
    WHERE ranking <= 5
    ORDER BY ranking
""", conn)

print("\nTop 5 clientes por gasto:")
print(df_clientes.to_string(index=False))

# 6.4 Exportar resultados
df_mensual.to_csv('ventas_mensuales.csv', index=False)
df_clientes.to_csv('top_clientes.csv', index=False)
print("\nArchivos exportados: ventas_mensuales.csv, top_clientes.csv")

conn.close()
```

---

## Verificación: ¿completaste correctamente?

Al terminar los ejercicios, deberías poder responder **sí** a cada una de estas preguntas:

- [ ] ¿Puedo obtener el top N de cualquier grupo usando `ROW_NUMBER()` o `RANK()`?
- [ ] ¿Puedo calcular la variación mes a mes con `LAG()`?
- [ ] ¿Entiendo cuándo usar `ROWS` vs `RANGE` en frames de ventana?
- [ ] ¿Puedo extraer campos de un JSON y desanidar arrays con `jsonb_array_elements()`?
- [ ] ¿Sé diseñar un esquema estrella con tabla de hechos y dimensiones?
- [ ] ¿Entiendo la diferencia entre OLTP y OLAP y cuándo usar cada uno?
- [ ] ¿Puedo conectar Python a una base SQL y procesar resultados con pandas?
- [ ] ¿Sé qué significa el principio de mínimo privilegio y cómo aplicarlo con `GRANT` y vistas?

Si alguna respuesta es **no**, volvé a la sección correspondiente y repetí los ejercicios relacionados.

---

> ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

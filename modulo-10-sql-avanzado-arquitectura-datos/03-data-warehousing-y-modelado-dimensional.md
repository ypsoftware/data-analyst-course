# 10.3: Data warehousing y modelado dimensional

**Concepto:** entender cómo se organizan los datos a escala empresarial para análisis. La misma base de datos que registra una venta no debería ser la que responde "¿cuál fue el producto más vendido el último trimestre?". Para eso existen los data warehouses, con esquemas diseñados específicamente para consultas analíticas, no transaccionales.

> ⬅ [Anterior: 10.2 Tipos de datos complejos](02-tipos-de-datos-complejos.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.4 SQL en la nube y big data](04-sql-en-la-nube-y-big-data.md)

---

## OLTP vs. OLAP: dos mundos, dos bases de datos

Imaginá que tenés un supermercado. Durante el día, las cajas registradoras escanean productos, aplican descuentos, reciben pagos y actualizan el inventario en tiempo real. Cada operación toca una o pocas filas y debe completarse en milisegundos. Eso es **OLTP**.

Al final del mes, el gerente quiere saber: ¿qué productos se vendieron más los fines de semana en el último trimestre? ¿Hay correlación entre el clima y la venta de helados? Esas preguntas requieren barrer millones de filas de ventas, cruzar con datos de clima, agrupar por producto, fecha y sucursal. Eso es **OLAP**.

| Característica | OLTP (transaccional) | OLAP (analítico) |
|---|---|---|
| **Propósito** | Operar el negocio día a día | Analizar el negocio para decidir |
| **Operaciones** | Muchas lecturas/escrituras de pocas filas | Pocas lecturas de millones de filas |
| **Usuarios** | Miles (cajeros, app, sistema) | Decenas (analistas, gerentes) |
| **Diseño** | Normalizado, sin redundancia | Desnormalizado, optimizado para consultas |
| **Tamaño típico** | Gigabytes (datos recientes) | Terabytes (años de historia) |
| **Ejemplo** | "Registrar venta del cliente 42" | "Ventas mensuales por categoría, últimos 3 años" |
| **Tiempo de respuesta** | Milisegundos | Segundos o minutos |
| **Actualización** | Continua, en tiempo real | Periódica (diaria, horaria) por lotes |
| **Tecnologías típicas** | PostgreSQL, MySQL, SQL Server | Redshift, BigQuery, Snowflake |

**Regla de oro:** nunca hagas análisis pesados sobre la base transaccional. Vas a degradar el rendimiento del sistema que mantiene vivo el negocio. Los datos transaccionales se copian al data warehouse mediante un proceso de **ETL**, y el análisis se hace ahí.

---

## ETL: extraer, transformar y cargar

ETL significa *Extract, Transform, Load* y es el puente entre el mundo transaccional y el analítico.

### Las tres etapas

```
 ┌─────────────┐      ┌──────────────┐      ┌────────────────┐
 │  Bases       │      │              │      │                │
 │  transacc.   │─────▶│  Transformar  │─────▶│  Data Warehouse │
 │  APIs, CSVs  │      │  (limpiar,    │      │  (Redshift,     │
 │  Logs...     │      │   unificar,   │      │   BigQuery...)  │
 │              │      │   enriquecer) │      │                │
 └─────────────┘      └──────────────┘      └────────────────┘
       Extraer                                   Cargar
```

1. **Extraer:** obtener datos de las fuentes — base de datos transaccional, archivos CSV, APIs externas, logs de servidor, planillas de Excel que manda el gerente de sucursal...

2. **Transformar:** la etapa más crítica. Acá sucede:
   - Limpiar: quitar duplicados, corregir tipos de dato, manejar nulos.
   - Unificar: si una sucursal usa "Asunción" y otra "ASU" para la misma ciudad, unificás a un solo valor.
   - Enriquecer: calcular campos derivados. Por ejemplo, a partir de la fecha de venta, agregar columnas de mes, trimestre, día de la semana, si fue feriado.
   - Aplicar reglas de negocio: "las ventas canceladas no se cargan al warehouse", "los montos en guaraníes se convierten a dólares al tipo de cambio del día".

3. **Cargar:** insertar los datos ya transformados en el data warehouse. Generalmente se hace en lotes (cada hora, cada noche).

### ETL moderno: ELT

Muchas plataformas cloud modernas invierten el orden: primero cargan los datos crudos al warehouse y después transforman adentro con SQL. Esto es **ELT** (*Extract, Load, Transform*). La ventaja es que aprovechan la potencia de cálculo masiva del warehouse para hacer las transformaciones.

```
Fuentes → Extraer → Cargar (bruto al warehouse) → Transformar (con SQL en el warehouse)
```

---

## Modelado dimensional: el esquema estrella

El modelado dimensional es la forma estándar de organizar datos para análisis. Fue popularizado por Ralph Kimball en los años 90 y sigue siendo la base de casi todo data warehouse moderno.

### La idea central: hechos y dimensiones

Un data warehouse tiene dos tipos de tablas:

- **Tabla de hechos (fact table):** contiene mediciones numéricas de eventos de negocio. Cada fila es "algo que pasó": una venta, un envío, un click, una devolución. Tiene columnas con valores cuantitativos (monto, cantidad, costo) y claves foráneas hacia las dimensiones.

- **Tablas de dimensión (dimension tables):** contienen atributos descriptivos que le dan contexto a los hechos. Describen el quién, qué, cuándo, dónde y cómo. Son más chicas que la tabla de hechos y cambian lentamente.

### Esquema estrella (star schema)

Se llama así porque al dibujarlo, la tabla de hechos queda en el centro y las dimensiones alrededor, como una estrella:

```
                    ┌──────────────┐
                    │ dim_producto │
                    │──────────────│
                    │ producto_id  │◄──────┐
                    │ nombre       │       │
                    │ categoria    │       │
                    │ marca        │       │
                    │ precio_lista │       │
                    └──────────────┘       │
                                           │
       ┌──────────────┐                   │
       │  dim_tienda   │                   │
       │──────────────│                   │
       │ tienda_id    │◄──────┐           │
       │ nombre       │       │           │
       │ ciudad       │       │           │
       │ region       │       │           │
       │ tamaño_m2    │       │           │
       └──────────────┘       │           │
                              ▼           │
                    ┌─────────────────────┐
                    │    fact_ventas      │
                    │─────────────────────│
                    │ fecha_id       ─────┼───► dim_fecha
                    │ producto_id    ─────┘
                    │ tienda_id      ─────┘
                    │ cliente_id     ─────┼───► dim_cliente
                    │ vendedor_id    ─────┼───► dim_vendedor
                    │                           │
                    │ unidades       (medida)   │
                    │ monto_bruto    (medida)   │
                    │ descuento      (medida)   │
                    │ monto_neto     (medida)   │
                    │ costo          (medida)   │
                    └───────────────────────────┘
```

**Características del esquema estrella:**

- La tabla de hechos es angosta y larga: muchas columnas de claves foráneas (todas `INT`) y varias columnas de medidas (`DECIMAL`).
- Las dimensiones son anchas y cortas: muchas columnas descriptivas, pocas filas.
- Una consulta típica une la tabla de hechos con 2 o 3 dimensiones.
- Los JOINs son rápidos porque se hacen sobre claves foráneas indexadas (`INT`).

### Ejemplo en SQL: crear un esquema estrella

```sql
-- Dimensiones
CREATE TABLE dim_fecha (
    fecha_id     INT PRIMARY KEY,
    fecha        DATE NOT NULL,
    anio         INT NOT NULL,
    mes          INT NOT NULL,
    nombre_mes   VARCHAR(20),
    trimestre    INT,
    dia_semana   VARCHAR(15),
    es_fin_de_semana BOOLEAN,
    es_feriado   BOOLEAN
);

CREATE TABLE dim_producto (
    producto_id  INT PRIMARY KEY,
    nombre       VARCHAR(100),
    categoria    VARCHAR(50),
    subcategoria VARCHAR(50),
    marca        VARCHAR(50),
    precio_lista DECIMAL(10,2)
);

CREATE TABLE dim_tienda (
    tienda_id    INT PRIMARY KEY,
    nombre       VARCHAR(100),
    ciudad       VARCHAR(50),
    region       VARCHAR(50),
    tipo         VARCHAR(30),   -- 'mall', 'standalone', 'express'
    apertura     DATE
);

CREATE TABLE dim_cliente (
    cliente_id   INT PRIMARY KEY,
    nombre       VARCHAR(100),
    segmento     VARCHAR(30),   -- 'premium', 'regular', 'nuevo'
    ciudad       VARCHAR(50),
    fecha_registro DATE
);

-- Tabla de hechos
CREATE TABLE fact_ventas (
    fecha_id     INT REFERENCES dim_fecha(fecha_id),
    producto_id  INT REFERENCES dim_producto(producto_id),
    tienda_id    INT REFERENCES dim_tienda(tienda_id),
    cliente_id   INT REFERENCES dim_cliente(cliente_id),
    unidades     INT NOT NULL,
    monto_bruto  DECIMAL(12,2) NOT NULL,
    descuento    DECIMAL(12,2) DEFAULT 0,
    monto_neto   DECIMAL(12,2) NOT NULL,
    costo        DECIMAL(12,2) NOT NULL
);

-- Índices sobre las FK para acelerar JOINs
CREATE INDEX idx_fv_fecha    ON fact_ventas(fecha_id);
CREATE INDEX idx_fv_producto ON fact_ventas(producto_id);
CREATE INDEX idx_fv_tienda   ON fact_ventas(tienda_id);
CREATE INDEX idx_fv_cliente  ON fact_ventas(cliente_id);
```

### Consulta típica en esquema estrella

"Ventas netas mensuales de la categoría 'Electrónicos' en 2025, por región":

```sql
SELECT 
    df.anio,
    df.nombre_mes,
    dt.region,
    SUM(fv.monto_neto) AS venta_total,
    COUNT(DISTINCT fv.cliente_id) AS clientes_unicos,
    SUM(fv.unidades) AS unidades_vendidas
FROM fact_ventas fv
JOIN dim_fecha df    ON fv.fecha_id = df.fecha_id
JOIN dim_producto dp ON fv.producto_id = dp.producto_id
JOIN dim_tienda dt   ON fv.tienda_id = dt.tienda_id
WHERE df.anio = 2025
  AND dp.categoria = 'Electrónicos'
GROUP BY df.anio, df.nombre_mes, df.mes, dt.region
ORDER BY df.mes, dt.region;
```

**Por qué esto es rápido:**

- Los JOINs son sobre `INT` (4 bytes) indexados.
- La tabla `fact_ventas` puede tener billones de filas, pero solo tocás las columnas que necesitás.
- El `WHERE` filtra por dimensión antes de agregar.
- Cada dimensión agrega columnas descriptivas sin costo de JOIN pesado.

---

## Esquema copo de nieve (snowflake schema)

Es una variante del esquema estrella donde las dimensiones están **normalizadas** en múltiples tablas jerárquicas. Por ejemplo, en vez de una sola `dim_producto`, tenés:

```
dim_producto ──► dim_subcategoria ──► dim_categoria ──► dim_departamento
```

**Ventaja:** menos redundancia, más fácil de mantener si las jerarquías cambian.

**Desventaja:** más JOINs en cada consulta, peor rendimiento, más difícil de entender para el usuario de negocio.

En la práctica, casi todos los data warehouses usan **esquema estrella**. El copo de nieve se reserva para casos donde la jerarquía es muy profunda y cambia frecuentemente.

---

## Tipos de tablas de hechos

No todas las tablas de hechos registran transacciones individuales:

| Tipo | Qué contiene | Ejemplo |
|---|---|---|
| **Transaccional** | Cada evento individual | Cada venta, cada click |
| **Snapshot periódico** | Estado acumulado a intervalos regulares | Inventario al cierre de cada día |
| **Snapshot acumulativo** | Estado actualizado de un proceso completo | Ciclo de vida de un pedido (desde orden hasta entrega) |
| **Sin hechos (factless fact)** | Solo claves foráneas, sin medidas | Registro de asistencia de alumnos a clase |

---

## Dimensiones que cambian lentamente (SCD)

Las dimensiones no son estáticas. Un cliente se muda de ciudad, un producto cambia de categoría. Hay varias estrategias para manejar estos cambios:

| Tipo | Estrategia | Ejemplo |
|---|---|---|
| **Tipo 0** | No cambiar nunca | Fecha de nacimiento, DNI |
| **Tipo 1** | Sobrescribir (pierde historia) | Corrección de un error tipográfico |
| **Tipo 2** | Agregar nueva fila con fecha de vigencia | Cliente cambia de ciudad → nueva fila con `fecha_inicio` |
| **Tipo 3** | Agregar columna con valor anterior | Producto cambia de categoría → `categoria_actual` + `categoria_anterior` |

El Tipo 2 es el más común en data warehouses analíticos porque **preserva la historia**: podés responder "¿cuánto vendimos en Asunción en 2024?" incluso si el cliente se mudó a Encarnación en 2025.

### Ejemplo de SCD Tipo 2

```sql
CREATE TABLE dim_cliente_scd2 (
    cliente_key  SERIAL PRIMARY KEY,    -- clave subrogada (surrogate key)
    cliente_id   INT NOT NULL,          -- clave de negocio (viene de OLTP)
    nombre       VARCHAR(100),
    ciudad       VARCHAR(50),
    fecha_inicio DATE NOT NULL,         -- desde cuándo aplica esta fila
    fecha_fin    DATE,                  -- hasta cuándo aplica (NULL = vigente)
    es_actual    BOOLEAN DEFAULT TRUE
);

-- Consultar la ciudad vigente en un momento dado:
SELECT * FROM dim_cliente_scd2
WHERE cliente_id = 42
  AND fecha_inicio <= '2024-06-15'
  AND (fecha_fin IS NULL OR fecha_fin > '2024-06-15');
```

---

## La tabla de fechas: la dimensión más importante

Prácticamente todo data warehouse tiene una `dim_fecha`. Parece trivial pero es la dimensión que habilita la mayoría de los análisis temporales sin tener que calcular día de la semana, trimestre o feriados en cada consulta.

Una `dim_fecha` típica tiene una fila por día y columnas precalculadas:

```sql
-- Generar dim_fecha para 10 años (3650 filas, instantáneo)
INSERT INTO dim_fecha (fecha_id, fecha, anio, mes, nombre_mes, trimestre, 
                       dia_semana, es_fin_de_semana, es_feriado)
SELECT 
    TO_CHAR(d, 'YYYYMMDD')::INT,
    d::DATE,
    EXTRACT(YEAR FROM d),
    EXTRACT(MONTH FROM d),
    TO_CHAR(d, 'Month'),
    EXTRACT(QUARTER FROM d),
    TO_CHAR(d, 'Day'),
    EXTRACT(DOW FROM d) IN (0, 6),   -- domingo=0, sábado=6
    FALSE  -- se actualiza manualmente o vía tabla de feriados
FROM generate_series('2020-01-01'::DATE, '2029-12-31'::DATE, '1 day') AS d;
```

---

## ETL en la práctica con Python y SQL

Un pipeline ETL simple combina Python para la extracción y transformación con SQL para la carga:

```python
import pandas as pd
from sqlalchemy import create_engine

# Conexiones
oltp_engine = create_engine('postgresql://user:pass@host/oltp_db')
dw_engine = create_engine('postgresql://user:pass@host/data_warehouse')

# 1. Extraer
df_ventas = pd.read_sql("""
    SELECT v.fecha, v.producto_id, v.tienda_id, v.cliente_id,
           v.unidades, v.monto_bruto, v.descuento, v.monto_neto, v.costo
    FROM ventas v
    WHERE v.fecha >= CURRENT_DATE - INTERVAL '1 day'
""", oltp_engine)

# 2. Transformar
df_ventas['fecha_id'] = df_ventas['fecha'].dt.strftime('%Y%m%d').astype(int)
df_ventas['margen'] = df_ventas['monto_neto'] - df_ventas['costo']

# 3. Cargar
df_ventas[['fecha_id', 'producto_id', 'tienda_id', 'cliente_id',
           'unidades', 'monto_bruto', 'descuento', 'monto_neto', 'costo',
           'margen']].to_sql('fact_ventas', dw_engine, if_exists='append', index=False)

print(f"Cargadas {len(df_ventas)} filas en fact_ventas")
```

---

## Errores comunes en data warehousing

1. **"El JOIN con la tabla de origen es más fácil."** Caer en la tentación de consultar la base transaccional directamente en vez de mantener el warehouse actualizado. El ETL existe por algo.

2. **Dimensiones demasiado chicas.** Si `dim_cliente` tiene solo `cliente_id` y `nombre`, no estás modelando. Agregá segmentos, ciudad, fecha de registro — todo lo que pueda servir para segmentar un reporte.

3. **Métricas preagregadas en la tabla de hechos.** `fact_ventas` no debería tener `venta_mensual_acumulada`. Eso se calcula con SQL al consultar. Guardar preagregados solo tiene sentido en entornos de muy alta concurrencia.

4. **Mezclar granularidades.** Cada fila de `fact_ventas` debe representar un único evento (una venta). Si mezclás ventas diarias con ventas individuales en la misma tabla, las consultas de agregación dan resultados incorrectos.

5. **Ignorar la tabla de fechas.** Hacer `EXTRACT(MONTH FROM fecha)` en cada consulta sobre millones de filas es más lento que un JOIN con `dim_fecha` donde el mes ya está precalculado e indexado.

---

En la próxima sección veremos cómo el SQL trasciende la base de datos local y se ejecuta sobre infraestructura cloud y petabyte-scale.

> ⬅ [Anterior: 10.2 Tipos de datos complejos](02-tipos-de-datos-complejos.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.4 SQL en la nube y big data](04-sql-en-la-nube-y-big-data.md)

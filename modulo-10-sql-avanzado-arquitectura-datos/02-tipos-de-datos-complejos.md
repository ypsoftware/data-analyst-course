# 10.2: Tipos de datos complejos

**Concepto:** manejar datos que no caben en el molde de filas y columnas tradicionales: documentos JSON semiestructurados, arrays, datos geoespaciales y XML. Los sistemas modernos mezclan lo estructurado con lo flexible, y SQL evolucionó para trabajar con ambos mundos sin renunciar a la potencia del lenguaje.

> ⬅ [Anterior: 10.1 Window Functions](01-window-functions.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.3 Data warehousing y modelado dimensional](03-data-warehousing-y-modelado-dimensional.md)

---

## ¿Por qué necesitamos tipos complejos?

Una tabla tradicional de SQL tiene columnas con tipos simples: números, texto, fechas. Cada celda contiene **un solo valor atómico**. Esto funciona para datos estructurados — una factura, un catálogo de productos — pero el mundo está lleno de datos que no vienen en ese formato prolijo:

- **Logs de aplicación** en formato JSON, donde cada línea puede tener campos distintos.
- **Respuestas de APIs** que devuelven objetos anidados con listas adentro.
- **Datos de sensores IoT** que incluyen coordenadas GPS, listas de mediciones y metadatos variables.
- **Perfiles de usuario** con preferencias que cambian según la plataforma.

Guardar todo esto en tablas relacionales tradicionales requeriría decenas de columnas con `NULL` o un esquema excesivamente complejo. Los tipos de datos complejos permiten **almacenar estructuras flexibles dentro de una misma columna** y consultarlas con SQL.

---

## JSON en SQL

JSON (JavaScript Object Notation) se convirtió en el formato universal para datos semiestructurados. Hoy, los principales motores de bases de datos soportan JSON de forma nativa.

### Guardar JSON en una tabla

```sql
-- PostgreSQL
CREATE TABLE eventos_app (
    id         SERIAL PRIMARY KEY,
    usuario_id INTEGER,
    tipo       VARCHAR(50),
    payload    JSONB,          -- JSONB es la versión binaria, más rápida para consultar
    fecha      TIMESTAMP DEFAULT NOW()
);

INSERT INTO eventos_app (usuario_id, tipo, payload) VALUES
(42, 'compra', '{"productos": [{"id": 101, "nombre": "Laptop", "precio": 1200}, {"id": 55, "nombre": "Mouse", "precio": 30}], "cupon": "VERANO25", "total": 1230}'),
(42, 'login',  '{"navegador": "Chrome", "sistema": "macOS", "ip": "192.168.1.1"}'),
(18, 'compra', '{"productos": [{"id": 200, "nombre": "Monitor", "precio": 350}], "cupon": null, "total": 350}');
```

**JSON vs JSONB en PostgreSQL:**

| Característica | JSON | JSONB |
|---|---|---|
| Formato | Texto plano | Binario comprimido |
| Velocidad de inserción | Más rápida (sin procesar) | Más lenta (parsea y comprime) |
| Velocidad de consulta | Más lenta (parsea cada vez) | Más rápida (ya está parseado) |
| Índices | No soporta GIN directo | Soporta índices GIN |
| Conserva espacios y orden de claves | Sí | No |
| **Recomendación** | Solo para logs que nunca consultás | **Usá siempre JSONB** |

**Equivalencias en otros motores:**

| Motor | Tipo JSON nativo |
|---|---|
| MySQL | `JSON` (similar a JSONB de PostgreSQL) |
| SQL Server | `NVARCHAR(MAX)` con funciones `JSON_VALUE`, `JSON_QUERY`, `OPENJSON` |
| Oracle | `VARCHAR2`/`CLOB` con restricción `IS JSON` |
| SQLite | `TEXT` con funciones `json_extract()`, `json_each()` |

---

### Extraer valores de un JSON

El operador `->` devuelve un objeto JSON. El operador `->>` devuelve texto.

```sql
-- Extraer el cupón usado en cada compra
SELECT 
    id,
    usuario_id,
    payload->>'cupon' AS cupon,          -- texto, ej: "VERANO25"
    payload->'productos' AS productos     -- sigue siendo JSON: [{"id": 101, ...}]
FROM eventos_app
WHERE tipo = 'compra';
```

Resultado:

| id | usuario_id | cupon | productos |
|---|---|---|---|
| 1 | 42 | VERANO25 | `[{"id": 101, "nombre": "Laptop", "precio": 1200}, ...]` |
| 3 | 18 | NULL | `[{"id": 200, "nombre": "Monitor", "precio": 350}]` |

---

### Acceder a datos anidados y arrays dentro de JSON

El verdadero poder aparece cuando el JSON tiene **estructura anidada y arrays**. Para recorrer arrays se usa `jsonb_array_elements()` en PostgreSQL o `JSON_TABLE()` en MySQL.

```sql
-- Aplanar los productos de cada compra: una fila por producto
SELECT 
    e.id AS evento_id,
    e.usuario_id,
    p->>'id' AS producto_id,
    p->>'nombre' AS producto_nombre,
    (p->>'precio')::DECIMAL AS precio
FROM eventos_app e,
     LATERAL jsonb_array_elements(e.payload->'productos') AS p
WHERE e.tipo = 'compra';
```

Resultado:

| evento_id | usuario_id | producto_id | producto_nombre | precio |
|---|---|---|---|---|
| 1 | 42 | 101 | Laptop | 1200 |
| 1 | 42 | 55 | Mouse | 30 |
| 3 | 18 | 200 | Monitor | 350 |

**Explicación:** `jsonb_array_elements()` "desenvuelve" el array JSON y lo convierte en un conjunto de filas. `LATERAL` permite que cada fila de `eventos_app` se multiplique por los elementos de su array. El resultado es una tabla plana que podés usar con `GROUP BY`, `WHERE`, `JOIN`, etc.

---

### Filtrar por campos dentro del JSON

```sql
-- Compras que usaron cupón
SELECT * FROM eventos_app
WHERE tipo = 'compra' 
  AND payload->>'cupon' IS NOT NULL;

-- Compras con total mayor a 500
SELECT * FROM eventos_app
WHERE tipo = 'compra'
  AND (payload->>'total')::DECIMAL > 500;

-- Compras que incluyen el producto 101
SELECT * FROM eventos_app
WHERE tipo = 'compra'
  AND payload @> '{"productos": [{"id": 101}]}';
```

El operador `@>` (contiene) de PostgreSQL verifica si el JSON de la izquierda contiene al de la derecha. Es como preguntar "¿este documento incluye esta estructura?".

---

### Indexar columnas JSON para que las consultas sean rápidas

```sql
-- Índice GIN para búsquedas genéricas en todo el JSON
CREATE INDEX idx_eventos_payload ON eventos_app USING GIN (payload);

-- Índice sobre un campo específico (más pequeño y rápido)
CREATE INDEX idx_eventos_total ON eventos_app ((payload->>'total'));
```

Sin índices, cada consulta con filtro por JSON hace un *scan* completo de la tabla. Con un índice GIN, PostgreSQL puede encontrar filas por contenido del JSON tan rápido como con cualquier columna tradicional.

---

### Modificar campos dentro de un JSON (sin reemplazar todo)

```sql
-- Agregar un campo "descuento_aplicado"
UPDATE eventos_app
SET payload = payload || '{"descuento_aplicado": true}'::jsonb
WHERE tipo = 'compra' AND payload->>'cupon' IS NOT NULL;

-- Cambiar el valor de un campo existente
UPDATE eventos_app
SET payload = jsonb_set(payload, '{cupon}', '"INVIERNO30"')
WHERE id = 1;
```

---

### Caso práctico: log de errores con estructura variable

Imaginá que registrás errores de distintas partes de tu aplicación. Cada módulo manda campos distintos en el error:

```sql
CREATE TABLE error_log (
    id          SERIAL PRIMARY KEY,
    servicio    VARCHAR(50),
    severidad   VARCHAR(20),
    detalle     JSONB,
    ocurrido_en TIMESTAMP DEFAULT NOW()
);

INSERT INTO error_log (servicio, severidad, detalle) VALUES
('pagos',   'CRITICO', '{"codigo": "TIMEOUT", "gateway": "Stripe", "intento": 3, "monto": 450}'),
('auth',    'WARN',    '{"codigo": "BRUTE_FORCE", "ip": "10.0.0.55", "intentos": 25}'),
('pagos',   'INFO',    '{"codigo": "RETRY_OK", "gateway": "Stripe", "intento": 2}'),
('inventario', 'ERROR', '{"codigo": "STOCK_NEGATIVO", "producto_id": 890, "cantidad": -3, "almacen": "A3"}');
```

Consultar errores por un campo que no todas las filas tienen:

```sql
-- Todos los errores del gateway Stripe (campo que solo existe en 'pagos')
SELECT * FROM error_log
WHERE detalle->>'gateway' = 'Stripe';

-- Errores donde el campo 'intentos' supera cierto umbral (existe en pagos y auth)
SELECT * FROM error_log
WHERE (detalle->>'intentos')::INT > 2;
```

---

## Arrays en SQL

Los arrays permiten almacenar múltiples valores del mismo tipo en una sola celda. PostgreSQL y BigQuery los soportan nativamente.

### Crear y poblar una tabla con arrays

```sql
-- PostgreSQL
CREATE TABLE producto (
    id       SERIAL PRIMARY KEY,
    nombre   VARCHAR(100),
    etiquetas TEXT[],        -- array de texto
    precios_historicos NUMERIC[],  -- array de números
    fotos    TEXT[]          -- array de URLs
);

INSERT INTO producto (nombre, etiquetas, precios_historicos, fotos) VALUES
('Laptop Pro', 
 ARRAY['tecnologia', 'laptop', 'premium', '2025'],
 ARRAY[1299.99, 1199.99, 1099.99, 999.99],
 ARRAY['/img/laptop-1.jpg', '/img/laptop-2.jpg']),
('Mouse Inalámbrico',
 ARRAY['tecnologia', 'accesorios', 'ergonomico'],
 ARRAY[49.99, 39.99],
 ARRAY['/img/mouse-1.jpg']);
```

### Operaciones con arrays

```sql
-- Acceder a un elemento por índice (base 1 en PostgreSQL, NO base 0)
SELECT nombre, etiquetas[1] AS etiqueta_principal
FROM producto;

-- Verificar si un array contiene un valor
SELECT nombre FROM producto
WHERE 'premium' = ANY(etiquetas);

-- Largo del array
SELECT nombre, array_length(etiquetas, 1) AS cant_etiquetas
FROM producto;

-- Desanidar (unnest): convertir cada elemento en una fila
SELECT p.nombre, etiqueta
FROM producto p, LATERAL unnest(p.etiquetas) AS etiqueta;
```

Resultado de `unnest`:

| nombre | etiqueta |
|---|---|
| Laptop Pro | tecnologia |
| Laptop Pro | laptop |
| Laptop Pro | premium |
| Laptop Pro | 2025 |
| Mouse Inalámbrico | tecnologia |
| Mouse Inalámbrico | accesorios |
| Mouse Inalámbrico | ergonomico |

---

### Caso práctico: desanidar para hacer agregaciones

"¿Cuáles son las 3 etiquetas más usadas en el catálogo?"

```sql
SELECT etiqueta, COUNT(*) AS frecuencia
FROM producto, LATERAL unnest(etiquetas) AS etiqueta
GROUP BY etiqueta
ORDER BY frecuencia DESC
LIMIT 3;
```

---

## Datos geoespaciales

Los datos geoespaciales representan ubicaciones, regiones y relaciones espaciales en el mundo real. PostgreSQL con la extensión **PostGIS** es el estándar para datos geoespaciales en SQL. BigQuery también tiene funciones `ST_*` nativas.

### Instalar PostGIS (PostgreSQL)

```sql
CREATE EXTENSION postgis;
```

### Tipos de datos espaciales principales

| Tipo | Qué almacena | Ejemplo |
|---|---|---|
| `POINT` | Una coordenada (lat, lon) | Ubicación de una tienda |
| `LINESTRING` | Una línea (secuencia de puntos) | Una ruta de delivery |
| `POLYGON` | Un área cerrada | Una zona de cobertura, un país |
| `MULTIPOLYGON` | Múltiples polígonos | Archipiélago, país con islas |
| `GEOMETRY` | Cualquier tipo espacial | Comodín genérico |
| `GEOGRAPHY` | Geometría sobre esfera terrestre | Para cálculos que cubren distancias grandes |

**Diferencia clave:** `GEOMETRY` trabaja en un plano cartesiano (útil para distancias cortas). `GEOGRAPHY` trabaja sobre la esfera terrestre (necesario para distancias entre ciudades o países). Si tu consulta cruza más de 100 km, usá `GEOGRAPHY`.

---

### Crear y poblar una tabla espacial

```sql
CREATE TABLE tiendas (
    id       SERIAL PRIMARY KEY,
    nombre   VARCHAR(100),
    ubicacion GEOGRAPHY(POINT, 4326),  -- SRID 4326 = WGS 84 (GPS estándar)
    zona_cobertura GEOGRAPHY(POLYGON, 4326)
);

INSERT INTO tiendas (nombre, ubicacion, zona_cobertura) VALUES
('Tienda Centro', 
 ST_GeogFromText('POINT(-57.63 -25.28)'),
 ST_GeogFromText('POLYGON((-57.65 -25.27, -57.60 -25.27, -57.60 -25.30, -57.65 -25.30, -57.65 -25.27))')),
('Tienda Norte',
 ST_GeogFromText('POINT(-57.58 -25.25)'),
 NULL);
```

**Sobre el SRID 4326:** es el código estándar del sistema de coordenadas GPS (WGS 84). Casi todo dato geoespacial moderno usa este SRID. Las coordenadas se escriben como `(longitud, latitud)` — **primero la longitud, después la latitud**, al revés de lo intuitivo.

---

### Consultas espaciales

```sql
-- ¿A qué distancia está la tienda del punto (-57.62, -25.29)?
SELECT 
    nombre,
    ROUND(ST_Distance(
        ubicacion,
        ST_GeogFromText('POINT(-57.62 -25.29)')
    )::NUMERIC, 0) AS distancia_metros
FROM tiendas;

-- ¿El punto (-57.62, -25.29) está dentro de la zona de cobertura de alguna tienda?
SELECT nombre
FROM tiendas
WHERE ST_Intersects(
    zona_cobertura,
    ST_GeogFromText('POINT(-57.62 -25.29)')
);

-- Todas las tiendas en un radio de 5 km desde (-57.63, -25.28)
SELECT nombre
FROM tiendas
WHERE ST_DWithin(
    ubicacion,
    ST_GeogFromText('POINT(-57.63 -25.28)'),
    5000  -- metros
);
```

---

### Caso de negocio: clientes cerca de cada tienda

```sql
CREATE TABLE clientes (
    id       SERIAL PRIMARY KEY,
    nombre   VARCHAR(100),
    posicion GEOGRAPHY(POINT, 4326)
);

INSERT INTO clientes (nombre, posicion) VALUES
('María',  ST_GeogFromText('POINT(-57.62 -25.285)')),
('Carlos', ST_GeogFromText('POINT(-57.59 -25.27)')),
('Lucía',  ST_GeogFromText('POINT(-57.64 -25.29)'));

-- Asignar cada cliente a la tienda más cercana
SELECT 
    c.nombre AS cliente,
    t.nombre AS tienda_mas_cercana,
    ROUND(ST_Distance(c.posicion, t.ubicacion)::NUMERIC, 0) AS distancia_m
FROM clientes c
CROSS JOIN tiendas t
WHERE t.ubicacion IS NOT NULL
ORDER BY c.nombre, distancia_m;
```

Para obtener la más cercana exacta necesitás una window function:

```sql
SELECT cliente, tienda_mas_cercana, distancia_m
FROM (
    SELECT 
        c.nombre AS cliente,
        t.nombre AS tienda_mas_cercana,
        ROUND(ST_Distance(c.posicion, t.ubicacion)::NUMERIC, 0) AS distancia_m,
        ROW_NUMBER() OVER (PARTITION BY c.id ORDER BY ST_Distance(c.posicion, t.ubicacion)) AS rn
    FROM clientes c
    CROSS JOIN tiendas t
    WHERE t.ubicacion IS NOT NULL
) sub
WHERE rn = 1;
```

---

## XML en SQL

Aunque JSON es hoy el formato dominante, muchos sistemas heredados y APIs gubernamentales siguen usando XML. SQL Server y Oracle tienen soporte nativo potente. PostgreSQL también lo soporta con el tipo `XML`.

```sql
-- PostgreSQL
CREATE TABLE facturas_xml (
    id   SERIAL PRIMARY KEY,
    xml  XML
);

INSERT INTO facturas_xml (xml) VALUES
('<factura>
   <numero>FAC-001</numero>
   <cliente>Maria Gomez</cliente>
   <items>
     <item><producto>Laptop</producto><precio>1200</precio></item>
     <item><producto>Mouse</producto><precio>30</precio></item>
   </items>
 </factura>');

-- Extraer datos con XPath
SELECT 
    (xpath('//numero/text()', xml))[1]::TEXT AS numero_factura,
    (xpath('//cliente/text()', xml))[1]::TEXT AS cliente
FROM facturas_xml;
```

---

## Comparación: cuándo usar cada tipo de dato complejo

| Situación | Usá |
|---|---|
| Datos de una API REST moderna | `JSONB` |
| Logs con estructura flexible | `JSONB` |
| Configuraciones que cambian por cliente | `JSONB` |
| Catálogo de etiquetas o categorías múltiples | `ARRAY` |
| Historial de valores (ej: precios) | `ARRAY` |
| Ubicaciones, rutas, zonas de cobertura | `GEOGRAPHY` + PostGIS |
| Datos de sistemas heredados o gubernamentales | `XML` |
| Datos estrictamente relacionales (transacciones, inventario) | Tipos tradicionales (`INT`, `VARCHAR`, `DATE`) |

---

## Advertencias y buenas prácticas

1. **No abuses del JSON.** Si los datos tienen una estructura estable y conocida, modelalos como columnas relacionales. JSON es para lo flexible, no para lo perezoso.

2. **Indexá lo que consultás.** Un `WHERE payload->>'codigo' = 'TIMEOUT'` sin índice sobre ese campo hace un scan completo de la tabla. Creá índices sobre los campos que filtrás con frecuencia.

3. **Validá la estructura del JSON.** Si tu aplicación espera ciertos campos, asegurate de que existan. PostgreSQL permite agregar restricciones `CHECK` sobre campos JSON.

4. **Cuidado con el tamaño de los arrays.** Un array con 10.000 elementos en una celda vuelve lentas las consultas y las transferencias de datos. Considerá si realmente necesitás arrays o si una tabla relacionada es mejor diseño.

5. **PostGIS no es liviano.** La extensión PostGIS agrega cientos de funciones. Instalala solo si realmente trabajás con datos geoespaciales.

---

En la próxima sección veremos cómo se organizan los datos a nivel empresarial con data warehousing y modelado dimensional.

> ⬅ [Anterior: 10.1 Window Functions](01-window-functions.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.3 Data warehousing y modelado dimensional](03-data-warehousing-y-modelado-dimensional.md)

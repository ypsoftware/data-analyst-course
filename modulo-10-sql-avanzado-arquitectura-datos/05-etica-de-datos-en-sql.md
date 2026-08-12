# 10.5: Ética de datos en SQL

**Concepto:** el analista de datos tiene acceso a información que puede identificar, perjudicar o exponer a personas reales. Conocer las técnicas para proteger datos sensibles no es opcional — es parte del estándar profesional mínimo. Esta sección cubre anonimización, control de acceso, prevención de fugas y responsabilidad en el uso de SQL.

> ⬅ [Anterior: 10.4 SQL en la nube y big data](04-sql-en-la-nube-y-big-data.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.6 Práctica — consultas avanzadas](06-practica-consultas-avanzadas.md)

---

## Por qué esto importa

Como analista, vas a escribir consultas sobre datos de personas reales:

```sql
SELECT nombre, email, salario, diagnostico, direccion
FROM empleados
WHERE departamento = 'Ventas';
```

Esa consulta devuelve nombres, correos, salarios y diagnósticos médicos. Si ese resultado termina en un Excel que enviás por error a toda la empresa, las consecuencias pueden ser:

- **Legales:** violación de leyes de protección de datos (GDPR en Europa, LGPD en Brasil, leyes locales de habeas data).
- **Reputacionales:** pérdida de confianza de clientes y empleados.
- **Financieras:** multas que en Europa alcanzan el 4% de la facturación anual global.
- **Personales:** la persona cuyos datos se filtraron sufre consecuencias reales — discriminación, robo de identidad, acoso.

La ética de datos no es un módulo teórico para cumplir. Es una habilidad práctica diaria.

---

## Principio de mínimo privilegio

El principio de **mínimo privilegio** establece que cada usuario del sistema debe tener acceso **exclusivamente** a los datos que necesita para hacer su trabajo. Ni uno más.

### En la práctica con SQL

```sql
-- ❌ MAL: el pasante de marketing tiene acceso a toda la tabla de clientes
GRANT SELECT ON clientes TO pasante_marketing;

-- ✅ BIEN: creamos una vista que solo expone lo necesario
CREATE VIEW vista_marketing_clientes AS
SELECT 
    cliente_id,
    ciudad,
    segmento,
    fecha_registro
    -- no incluimos: nombre, email, telefono, dni, direccion
FROM clientes;

GRANT SELECT ON vista_marketing_clientes TO pasante_marketing;
```

El pasante puede hacer su trabajo (segmentar clientes por ciudad para una campaña) sin acceder a datos identificatorios.

### Roles y permisos granulares

```sql
-- Crear roles específicos
CREATE ROLE analista_junior;
CREATE ROLE analista_senior;
CREATE ROLE gerente;

-- Analista junior: solo lectura sobre datos anonimizados
GRANT SELECT ON vista_ventas_anonimizadas TO analista_junior;

-- Analista senior: lectura sobre datos reales pero no puede modificar
GRANT SELECT ON clientes, ventas TO analista_senior;

-- Gerente: puede ver datos agregados pero no filas individuales
GRANT SELECT ON vista_resumen_departamental TO gerente;

-- Nadie excepto el DBA debería tener permisos de DROP TABLE o TRUNCATE
REVOKE ALL ON ALL TABLES IN SCHEMA public FROM public;
```

---

## Anonimización de datos

Anonimizar significa transformar los datos para que **no se pueda identificar a la persona** que está detrás de cada registro. Existen distintos niveles:

### Enmascaramiento parcial (obfuscation)

Ocultar parte del dato conservando parte de su utilidad:

```sql
-- Email: mostrar solo el dominio (para análisis por proveedor)
SELECT 
    CONCAT('***@', SPLIT_PART(email, '@', 2)) AS email_enmascarado
FROM clientes;
-- Resultado: ***@gmail.com, ***@empresa.com.py

-- Teléfono: mostrar solo últimos 3 dígitos
SELECT 
    CONCAT('*****', RIGHT(telefono, 3)) AS telefono_enmascarado
FROM clientes;

-- Nombre: solo iniciales
SELECT 
    CONCAT(LEFT(nombre, 1), '.', LEFT(apellido, 1), '.') AS iniciales
FROM empleados;
```

Esto es útil cuando necesitás compartir datos con terceros (consultores, agencias) que necesitan cierta granularidad pero no la identidad completa.

### Hashing (pseudoanonimización)

Convertir un valor en un hash irreversible. Mismo valor de entrada → mismo hash, pero del hash no podés recuperar el valor original:

```sql
-- PostgreSQL: hashing SHA-256 de un identificador
SELECT 
    ENCODE(DIGEST(email, 'sha256'), 'hex') AS email_hash
FROM clientes;
```

**Caso de uso:** necesitás contar cuántas compras hizo cada cliente sin saber quién es cada uno. Hasheás el `cliente_id` o el `email` y la consulta `COUNT(*) GROUP BY email_hash` sigue funcionando sin exponer identidades.

**Advertencia:** el hashing simple es vulnerable a ataques de diccionario. Si los valores posibles son pocos (ej: ciudades de Paraguay), un atacante puede hashear las ~20 ciudades posibles y cruzar resultados. Para datos con bajo número de valores posibles, usá técnicas más fuertes como hash con salt o directamente agregación sin identificador.

### Agregación

Cuando no necesitás datos individuales, agregá:

```sql
-- ❌ MAL: exponer salarios individuales
SELECT nombre, salario FROM empleados WHERE departamento = 'IT';

-- ✅ BIEN: exponer estadísticas agregadas
SELECT 
    COUNT(*) AS cantidad_empleados,
    ROUND(AVG(salario), 0) AS salario_promedio,
    MIN(salario) AS salario_minimo,
    MAX(salario) AS salario_maximo,
    ROUND(STDDEV(salario), 0) AS salario_desviacion
FROM empleados
WHERE departamento = 'IT';
```

**Cuidado con la agregación demasiado fina.** Si agrupás por `departamento`, `cargo` y `ciudad`, y en una celda queda una sola persona, el "promedio" ES el salario de esa persona. Regla práctica: **ninguna celda de un resultado agregado debería representar a menos de 5 personas.**

### K-anonimato

El concepto de k-anonimato establece que para cualquier combinación de atributos en un dataset publicado, debe haber al menos **k** individuos que comparten esos mismos atributos. Si k=5, ninguna consulta debería identificar a un grupo de menos de 5 personas.

En SQL, podés aplicar esto manualmente:

```sql
-- En vez de:
SELECT departamento, cargo, salario FROM empleados;

-- Suprimir celdas con menos de 5 personas:
SELECT 
    departamento,
    cargo,
    CASE WHEN COUNT(*) >= 5 THEN ROUND(AVG(salario), 0) ELSE NULL END AS salario_promedio,
    CASE WHEN COUNT(*) >= 5 THEN COUNT(*) ELSE NULL END AS cantidad
FROM empleados
GROUP BY departamento, cargo;
```

---

## Enmascaramiento a nivel de base de datos

Algunos motores ofrecen enmascaramiento automático directamente en la definición de la tabla:

### PostgreSQL: Column-Level Security con políticas

```sql
-- Crear política: los analistas junior ven email enmascarado automáticamente
CREATE POLICY enmascarar_email ON clientes
    FOR SELECT TO analista_junior
    USING (TRUE);

-- Pero necesitás una vista o función para aplicar el enmascaramiento real.
-- Enfoque práctico: crear una vista segura por rol.
CREATE VIEW clientes_seguros AS
SELECT 
    cliente_id,
    CASE 
        WHEN current_user = 'analista_senior' THEN email
        ELSE CONCAT('***@', SPLIT_PART(email, '@', 2))
    END AS email,
    ciudad,
    segmento
FROM clientes;
```

### SQL Server: Dynamic Data Masking

```sql
CREATE TABLE clientes (
    id       INT PRIMARY KEY,
    nombre   NVARCHAR(100) MASKED WITH (FUNCTION = 'partial(1, "****", 0)'),
    email    NVARCHAR(200) MASKED WITH (FUNCTION = 'email()'),
    telefono NVARCHAR(20)  MASKED WITH (FUNCTION = 'default()')
);

-- Los usuarios sin permiso UNMASK ven:
-- nombre:    M****
-- email:     m****@gmail.com
-- telefono:  xxxx
```

---

## Prevención de fugas accidentales

El 90% de las fugas de datos no vienen de hackers: vienen de analistas que exportaron una consulta y la compartieron mal.

### Buenas prácticas diarias

1. **Limitá las filas durante el desarrollo:**

```sql
-- Cuando estás explorando, siempre con LIMIT
SELECT * FROM clientes LIMIT 100;

-- Si necesitás ver la estructura sin datos:
SELECT * FROM clientes WHERE FALSE;

-- O mejor, usá información de esquema:
SELECT column_name, data_type 
FROM information_schema.columns 
WHERE table_name = 'clientes';
```

2. **Revisá el resultado antes de exportar:**

```sql
-- ¿Estoy incluyendo columnas sensibles sin querer?
-- Hacé un SELECT de las columnas que realmente necesitás, no SELECT *
SELECT fecha, categoria, SUM(monto) AS total  -- bien
-- en vez de:
SELECT *  -- mal, trae todo incluyendo datos personales
```

3. **Nunca compartas dumps completos de base de datos.** Si alguien te pide "la base de clientes", preguntá para qué la necesita y ofrecé un extracto filtrado y anonimizado.

4. **Separar ambientes.** Los datos de producción (con información real) nunca deberían estar en entornos de desarrollo o testing. Usá datasets sintéticos o anonimizados.

---

## Registro y auditoría de consultas

Saber quién consultó qué y cuándo es fundamental para:
- Detectar accesos no autorizados
- Investigar incidentes de datos
- Cumplir con regulaciones

### Auditoría en PostgreSQL

```sql
-- Activar logging de consultas (en postgresql.conf):
-- log_statement = 'mod'  -- registra INSERT, UPDATE, DELETE, TRUNCATE
-- log_statement = 'all'  -- registra todo (puede ser excesivo)

-- O crear una tabla de auditoría manual con triggers:
CREATE TABLE auditoria_consultas (
    id          SERIAL PRIMARY KEY,
    usuario     VARCHAR(100) NOT NULL DEFAULT current_user,
    consulta    TEXT NOT NULL,
    tabla       VARCHAR(100),
    operacion   VARCHAR(20),  -- 'SELECT', 'INSERT', 'UPDATE', 'DELETE'
    filas_afectadas INT,
    ejecutada_en TIMESTAMP DEFAULT NOW()
);

CREATE OR REPLACE FUNCTION auditar_consulta()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO auditoria_consultas (consulta, tabla, operacion)
    VALUES (current_query(), TG_TABLE_NAME, TG_OP);
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER auditar_clientes
AFTER INSERT OR UPDATE OR DELETE ON clientes
FOR EACH STATEMENT EXECUTE FUNCTION auditar_consulta();
```

### Auditoría en otros motores

| Motor | Herramienta de auditoría |
|---|---|
| SQL Server | SQL Server Audit |
| MySQL | Enterprise Audit Plugin |
| Oracle | Oracle Audit Vault |
| BigQuery | Cloud Audit Logs (automático) |
| Redshift | Redshift Spectrum + CloudTrail |

---

## SQL Injection: la amenaza más antigua y vigente

SQL Injection es un ataque donde alguien inyecta código SQL malicioso a través de campos de entrada (formularios, URLs, APIs). Si tu aplicación concatena strings para armar consultas, es vulnerable.

```python
# ❌ VULNERABLE: concatenación directa
cliente_id = request.GET.get('id')  # usuario manda: "1; DROP TABLE clientes;"

query = f"SELECT * FROM clientes WHERE id = {cliente_id}"
cursor.execute(query)
# Ejecuta: SELECT * FROM clientes WHERE id = 1; DROP TABLE clientes;
```

```python
# ✅ SEGURO: consultas parametrizadas
cliente_id = request.GET.get('id')
cursor.execute("SELECT * FROM clientes WHERE id = %s", (cliente_id,))
# El motor trata cliente_id como un valor literal, nunca como código SQL
```

**En todas las bases de datos, siempre usá consultas parametrizadas:**

| Motor | Sintaxis parametrizada |
|---|---|
| PostgreSQL | `%s` o `$1`, `$2` |
| MySQL | `%s` |
| SQLite | `?` |
| SQL Server | `@param1`, `@param2` |
| Oracle | `:param1`, `:param2` |

---

## Responsabilidad del analista: más allá de la técnica

La técnica sola no alcanza. La ética de datos también implica:

1. **Transparencia en la metodología.** Si tu análisis muestra que las ventas cayeron, pero no mencionás que excluiste una sucursal entera por un error de ETL, estás mintiendo por omisión. Documentá tus decisiones, filtros y exclusiones.

2. **Conciencia del sesgo.** Si tu consulta agrupa clientes por segmento y el segmento "premium" tiene 95% hombres, ¿la segmentación es justa o está reflejando un sesgo en cómo se asignó el segmento? El analista tiene la responsabilidad de señalar estos patrones, no solo de reportarlos.

3. **Consentimiento informado.** Si vas a usar datos de clientes para un análisis que no estaba previsto cuando se recolectaron (por ejemplo, datos de compras para analizar patrones de movilidad), evaluá si se necesita un consentimiento adicional.

4. **El derecho a no ser analizado.** No todo lo que se puede medir se debe medir. ¿Es ético analizar los patrones de sueño de los empleados a partir de sus horarios de login? ¿Es ético predecir qué empleados van a renunciar y tratarlos diferente? Que algo sea técnicamente posible no lo hace éticamente aceptable.

5. **Guardar solo lo necesario.** Cada dato que almacenás es un pasivo: puede filtrarse, puede ser robado, puede ser mal usado. La política de datos debería ser: "guardamos lo mínimo necesario para operar y analizar, y lo eliminamos cuando deja de ser necesario".

---

## Marco legal mínimo que todo analista debería conocer

| Regulación | Región | Puntos clave para el analista |
|---|---|---|
| **GDPR** | Unión Europea | Consentimiento explícito, derecho al olvido, notificar fugas en 72 horas |
| **LGPD** | Brasil | Similar al GDPR. Base legal para cada uso de datos personales. |
| **HIPAA** | EE.UU. (salud) | Datos médicos requieren protección extrema. No compartir sin autorización. |
| **PCI-DSS** | Global (pagos) | Datos de tarjetas de crédito nunca se almacenan en texto plano. |
| **Leyes locales** | Cada país | Paraguay, Argentina, Chile, etc. tienen sus propias leyes de protección de datos y habeas data. |

---

## Checklist ético antes de ejecutar una consulta

Antes de correr una consulta que involucra datos de personas, preguntate:

- [ ] ¿Realmente necesito todas estas columnas? ¿Puedo excluir las que identifican personas?
- [ ] ¿A quién le voy a mostrar este resultado? ¿Esa persona tiene autorización para ver este nivel de detalle?
- [ ] ¿Voy a exportar este resultado a Excel/CSV/PDF? ¿Dónde va a quedar ese archivo?
- [ ] Si esta consulta y su resultado se filtraran a toda la empresa mañana, ¿me sentiría tranquilo?
- [ ] ¿Los datos que estoy usando fueron recolectados con consentimiento para este propósito?
- [ ] ¿Mi consulta trata a todos los grupos de forma justa o está reproduciendo un sesgo?

Si alguna respuesta te hace ruido, ajustá la consulta antes de ejecutarla.

---

En la próxima sección ponemos todo esto en práctica con ejercicios de window functions, JSON y diseño de esquemas estrella.

> ⬅ [Anterior: 10.4 SQL en la nube y big data](04-sql-en-la-nube-y-big-data.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.6 Práctica — consultas avanzadas](06-practica-consultas-avanzadas.md)

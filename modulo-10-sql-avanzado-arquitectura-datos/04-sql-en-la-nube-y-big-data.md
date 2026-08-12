# 10.4: SQL en la nube y big data

**Concepto:** cuando los datos superan la capacidad de un solo servidor, entran en juego arquitecturas distribuidas y servicios cloud que permiten consultar terabytes —o petabytes— con el mismo SQL que ya conocés. Esta sección explica el panorama de tecnologías, no la implementación detallada de cada una.

> ⬅ [Anterior: 10.3 Data warehousing y modelado dimensional](03-data-warehousing-y-modelado-dimensional.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.5 Ética de datos en SQL](05-etica-de-datos-en-sql.md)

---

## De una base de datos a un ecosistema de datos

En el Módulo 5 trabajaste con **una** base de datos SQLite o PostgreSQL. Una sola máquina, unos cientos de megas, consultas que responden en milisegundos. Eso escala bien hasta cierto punto.

Pero en una empresa real, los datos vienen de muchos lados y en volúmenes que no caben en una laptop:

```
┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐
│ App web  │  │  App      │  │  Sensores │  │  Redes   │
│ (clientes│  │  móvil   │  │  IoT      │  │  sociales│
│ pedidos) │  │ (sesiones│  │ (GPS,     │  │ (menciones│
│          │  │  clicks) │  │  temp)    │  │ , likes)  │
└────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘
     │             │             │             │
     └─────────────┴──────┬──────┴─────────────┘
                          │
                   ┌──────▼──────┐
                   │  ¿Dónde      │
                   │  guardamos   │
                   │  todo esto?  │
                   └──────┬──────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
  ┌─────▼──────┐   ┌──────▼──────┐   ┌─────▼──────┐
  │ Data Lake   │   │  Streaming  │   │    Data    │
  │ (S3, HDFS)  │   │  (Kafka)    │   │  Warehouse │
  └─────────────┘   └─────────────┘   └────────────┘
```

No existe **una** tecnología que resuelva todo. Cada tipo de dato y cada pregunta de negocio tienen su lugar ideal. Entender el ecosistema es parte del trabajo del analista avanzado.

---

## Data Lake vs. Data Warehouse

No son competidores: son complementarios. La confusión viene de que ambos almacenan datos, pero con propósitos muy distintos.

| Característica | Data Lake | Data Warehouse |
|---|---|---|
| **Datos que guarda** | Todo, en formato crudo | Datos procesados, limpios y modelados |
| **Estructura** | Schema-on-read (la estructura se define al consultar) | Schema-on-write (la estructura se define al cargar) |
| **Usuarios típicos** | Científicos de datos, ingenieros | Analistas de negocio, gerentes |
| **Propósito** | Exploración, ML, almacenamiento barato | Reportes, dashboards, consultas de negocio |
| **Tecnologías** | Amazon S3 + Athena/Presto, Azure Data Lake, HDFS | Redshift, BigQuery, Snowflake |
| **Costo por TB** | Muy bajo (almacenamiento objeto) | Más alto (computación + almacenamiento optimizado) |
| **Ejemplo de consulta** | "Leé estos 5 TB de logs y buscá patrones de fraude con PySpark" | "¿Cuál fue el margen por región en Q3?" |

**Analogía práctica:** el data lake es el depósito donde tirás todas las cajas sin abrir. El data warehouse es la biblioteca donde cada libro está catalogado, indexado y listo para consultar. El data lake es barato y flexible; el data warehouse es rápido y estructurado.

### La arquitectura moderna: el "medallón" (bronze, silver, gold)

Muchas organizaciones organizan su data lake en capas progresivas de calidad:

| Capa | Contenido | Ejemplo |
|---|---|---|
| **Bronze (crudo)** | Datos tal cual llegaron, sin tocar | CSV de ventas con errores de encoding, JSON de logs |
| **Silver (limpio)** | Datos validados, tipados, unificados | Ventas con tipos correctos, IDs normalizados |
| **Gold (negocio)** | Datos agregados, listos para reportes | Tabla `ventas_por_mes_region` para el dashboard |

Los analistas trabajan casi siempre en la capa Gold. Las capas Bronze y Silver son terreno de ingenieros de datos.

```mermaid
flowchart LR
    BR["🟤 BRONZE<br/>datos crudos<br/>CSV, JSON, logs<br/>sin validar"] -->|"limpiar, tipar,<br/>deduplicar"| SIL["⚪ SILVER<br/>datos validados<br/>tipos correctos<br/>sin duplicados"]
    SIL -->|"agregar, unir,<br/>crear métricas"| GOLD["🟡 GOLD<br/>datos listos<br/>para reportes<br/>y dashboards"]
    GOLD -.->|"el analista<br/>trabaja acá"| USER["👩‍💻 Consultas SQL<br/>Tableau, Power BI"]
```

---

## SQL sobre datos masivos: motores de consulta distribuida

Cuando tu tabla tiene 500 mil millones de filas, un `SELECT COUNT(*)` en PostgreSQL puede tardar horas. Los motores de consulta distribuida dividen el trabajo entre decenas o cientos de máquinas en paralelo.

### Presto / Trino

Presto (hoy llamado Trino) es un motor SQL distribuido de código abierto creado por Facebook. **No almacena datos:** consulta datos donde están — S3, HDFS, PostgreSQL, MySQL, Kafka, MongoDB — y los une en una sola consulta.

```
                    ┌──────────────┐
                    │   Presto     │
                    │  (motor SQL  │
                    │   federado)  │
                    └───┬────┬─────┘
            ┌───────────┘    └──────────┐
            ▼                            ▼
   ┌────────────────┐          ┌────────────────┐
   │ Conector MySQL  │          │ Conector S3    │
   │ (clientes en    │          │ (ventas en     │
   │  base operativa)│          │  archivos CSV) │
   └────────────────┘          └────────────────┘
```

Con Presto podés escribir:

```sql
-- Unir clientes de MySQL con ventas guardadas en S3
SELECT c.nombre, SUM(v.monto) AS total_gastado
FROM mysql.operaciones.clientes c
JOIN hive.ventas.ventas v ON c.id = v.cliente_id
WHERE v.fecha >= DATE '2025-01-01'
GROUP BY c.nombre
ORDER BY total_gastado DESC;
```

**Cuándo usarlo:** cuando tus datos están en múltiples sistemas y necesitás consultarlos unificados sin moverlos.

---

### Apache Hive

Hive fue el primer motor SQL sobre Hadoop. Traduce SQL a jobs MapReduce (o Tez, Spark). Es más lento que Presto para consultas interactivas, pero muy robusto para procesos batch masivos.

```sql
-- HiveQL (dialecto SQL de Hive)
SELECT categoria, COUNT(*) AS ventas, SUM(monto) AS total
FROM ventas
WHERE anio = 2025
GROUP BY categoria
ORDER BY total DESC;
```

---

### Google BigQuery

BigQuery es el data warehouse serverless de Google. Su arquitectura es radicalmente distinta: separa **almacenamiento** (datos en Google Cloud Storage) de **computación** (máquinas que se levantan solo para ejecutar tu consulta).

**Características clave:**

- **Serverless:** no administrás servidores. Ejecutás una consulta y Google asigna automáticamente los recursos necesarios.
- **Pago por consulta:** se cobra por la cantidad de datos leídos (aproximadamente US$ 5 por TB escaneado).
- **SQL estándar:** compatible con SQL:2011. Soporta window functions, arrays, JSON, geoespacial.
- **Escala masiva:** consultas sobre petabytes en segundos gracias a su arquitectura de columnas y ejecución en árbol (Dremel).

**Ejemplo en BigQuery:**

```sql
-- BigQuery SQL estándar (prácticamente idéntico a PostgreSQL)
SELECT 
    categoria,
    SUM(monto) AS ventas,
    RANK() OVER (ORDER BY SUM(monto) DESC) AS ranking
FROM `proyecto.dataset.ventas`
WHERE fecha BETWEEN '2025-01-01' AND '2025-12-31'
GROUP BY categoria
ORDER BY ventas DESC;
```

### Amazon Redshift

Redshift es el data warehouse de AWS. A diferencia de BigQuery (serverless), Redshift usa un **cluster** de nodos que vos configurás y pagás por hora. Cada nodo almacena una porción de los datos y procesa consultas en paralelo.

| Característica | BigQuery | Redshift | Snowflake |
|---|---|---|---|
| **Arquitectura** | Serverless | Cluster de nodos | Cómputo y almacenaje separados |
| **Precio** | Por TB leído | Por hora de nodo | Por segundo de cómputo + TB almacenado |
| **SQL** | Estándar + extensiones | PostgreSQL extendido | SQL estándar |
| **Escalado** | Automático | Manual (agregar/quitar nodos) | Automático o manual |
| **Ventaja principal** | Simplicidad, cero administración | Integración profunda con AWS | Separación cómputo/almacenaje |

### Snowflake

Snowflake separa completamente el almacenamiento de la computación. Podés tener un warehouse virtual "chico" para consultas simples y otro "XXL" para ETL pesado, ambos apuntando a los mismos datos, sin interferirse.

```sql
-- Snowflake SQL (casi idéntico a PostgreSQL)
SELECT 
    DATE_TRUNC('month', fecha) AS mes,
    region,
    SUM(monto) AS ventas
FROM ventas
WHERE anio = 2025
GROUP BY 1, 2
ORDER BY 1, 2;
```

---

## Streaming SQL: consultar datos en movimiento

Hasta ahora asumimos que los datos están en reposo (una tabla). Pero hay escenarios donde necesitás analizar datos mientras fluyen: detección de fraude en transacciones, alertas de sistema, monitoreo de sensores.

### KSQL (Kafka SQL)

KSQL permite ejecutar consultas SQL sobre streams de Kafka:

```sql
-- Crear un stream desde un tópico de Kafka
CREATE STREAM transacciones (
    id VARCHAR,
    cuenta_origen VARCHAR,
    cuenta_destino VARCHAR,
    monto DOUBLE,
    moneda VARCHAR
) WITH (
    KAFKA_TOPIC = 'transacciones_bancarias',
    VALUE_FORMAT = 'JSON'
);

-- Filtrar transacciones sospechosas en tiempo real
CREATE STREAM alertas_fraude AS
SELECT cuenta_origen, monto, moneda
FROM transacciones
WHERE monto > 10000
  AND moneda = 'USD';
```

Cada nueva transacción que llegue a Kafka y supere los 10.000 USD se copia automáticamente al stream `alertas_fraude`. No hay batch, no hay ETL nocturno — la consulta corre continuamente.

### Spark Streaming SQL

Spark Streaming permite ejecutar SQL sobre micro-lotes de datos en tiempo real:

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("StreamingSQL").getOrCreate()

# Leer stream de Kafka
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "eventos_app") \
    .load()

# Registrar como tabla temporal
df.createOrReplaceTempView("eventos")

# Consultar con SQL cada 5 segundos
resultado = spark.sql("""
    SELECT tipo_evento, COUNT(*) AS frecuencia
    FROM eventos
    GROUP BY tipo_evento
    WINDOW 5 MINUTES
""")

resultado.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start() \
    .awaitTermination()
```

---

## SQL + Python: consultar grandes volúmenes desde notebooks

Una de las habilidades más valiosas del analista moderno es combinar SQL (para la extracción masiva) con Python (para la transformación, análisis y visualización). Los notebooks de Jupyter son el entorno ideal para esto.

### Desde Python a BigQuery

```python
from google.cloud import bigquery
import pandas as pd
import matplotlib.pyplot as plt

client = bigquery.Client()

query = """
    SELECT 
        DATE_TRUNC(fecha, MONTH) AS mes,
        categoria,
        SUM(monto) AS ventas
    FROM `proyecto.dataset.ventas`
    WHERE fecha >= '2025-01-01'
    GROUP BY 1, 2
    ORDER BY 1, 2
"""

df = client.query(query).to_dataframe()

# Ahora análisis en Python
df_pivot = df.pivot(index='mes', columns='categoria', values='ventas')
df_pivot.plot(kind='line', figsize=(12, 6))
plt.title('Ventas mensuales por categoría — 2025')
plt.ylabel('USD')
plt.tight_layout()
plt.show()
```

### Desde Python a Redshift

```python
import pandas as pd
from sqlalchemy import create_engine

engine = create_engine('redshift+psycopg2://user:pass@host:5439/db')

df = pd.read_sql("""
    SELECT region, SUM(monto) AS total
    FROM fact_ventas
    WHERE fecha_id >= 20250101
    GROUP BY region
""", engine)
```

### Desde Python a Presto/Trino

```python
from pyhive import presto
import pandas as pd

conn = presto.connect(host='presto-coordinator', port=8080)
df = pd.read_sql("SELECT * FROM hive.default.ventas LIMIT 1000", conn)
```

---

## Arquitecturas de referencia según escala

| Escala | Tamaño de datos | Arquitectura típica |
|---|---|---|
| **Pequeña** | < 10 GB | SQLite o PostgreSQL local. Tu laptop basta. |
| **Mediana** | 10 GB – 500 GB | PostgreSQL en servidor dedicado. Consultas en segundos. |
| **Grande** | 500 GB – 10 TB | PostgreSQL particionado o Redshift/Snowflake (cluster chico). |
| **Enorme** | 10 TB – 1 PB | BigQuery, Snowflake XL, Presto sobre S3/HDFS. |
| **Masiva** | > 1 PB | BigQuery/Snowflake multi-cluster con ETL en Spark. |

---

## Cuándo necesitás cada tecnología

| Si tu problema es... | Probablemente necesités... |
|---|---|
| Datos de muchas fuentes distintas, consultas unificadas | Presto/Trino (federated query) |
| Reportes y dashboards sobre datos limpios | Data warehouse (Redshift, BigQuery, Snowflake) |
| Almacenar todo barato por si algún día sirve | Data lake (S3 + Athena para consultas esporádicas) |
| Datos que llegan en tiempo real y necesitan respuesta inmediata | Streaming SQL (KSQL, Spark Streaming) |
| Hacer machine learning sobre datos crudos | Data lake + Spark/Python |
| No quiero administrar servidores, solo escribir SQL | BigQuery (serverless) |

---

## Buenas prácticas al trabajar con big data

1. **Filtrá temprano.** En BigQuery y Redshift, la cláusula `WHERE` sobre columnas particionadas (fecha) reduce drásticamente los datos escaneados = menos costo y más velocidad.

2. **Particioná y clusterizá.** Particionar por fecha (`fecha >= '2025-01-01'` solo lee los archivos de 2025). Clusterizar por una segunda columna (ej: `region`) ordena los datos dentro de cada partición para búsquedas aún más rápidas.

3. **Evitá `SELECT *` en tablas enormes.** Leer columnas que no necesitás en BigQuery te las cobran igual. Sé específico.

4. **Usá CTEs y window functions en vez de múltiples subconsultas.** Los motores modernos optimizan mejor una consulta bien estructurada que muchas consultas chicas.

5. **No hagas JOINs entre data lake y data warehouse todo el tiempo.** Si necesitás cruzar datos frecuentemente, cargalos al mismo sistema. Presto puede federar pero no es mágico: cada JOIN entre sistemas tiene costo de red.

---

En la próxima sección abordamos un tema distinto pero igual de importante: la responsabilidad ética al manejar datos con SQL.

> ⬅ [Anterior: 10.3 Data warehousing y modelado dimensional](03-data-warehousing-y-modelado-dimensional.md) &nbsp; | &nbsp; ▶ [Siguiente: 10.5 Ética de datos en SQL](05-etica-de-datos-en-sql.md)

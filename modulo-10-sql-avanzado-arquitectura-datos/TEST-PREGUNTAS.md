# Test de autoevaluación — Módulo 10: SQL avanzado y arquitectura de datos

**Instrucciones:** elegí la mejor respuesta para cada pregunta. Hay una sola respuesta correcta. Al finalizar, compará con `TEST-RESPUESTAS.md`. Si fallás una pregunta, volvé a la sección indicada antes de avanzar.

---

**1.** (Sección 10.1) Dada esta consulta:

```sql
SELECT vendedor, mes, monto,
       RANK() OVER (PARTITION BY vendedor ORDER BY monto DESC) AS ranking
FROM ventas;
```

Si un vendedor tiene montos (500, 500, 300), ¿qué valores toma `ranking`?

A) 1, 1, 2
B) 1, 1, 3
C) 1, 2, 3
D) 2, 2, 3

---

**2.** (Sección 10.1) ¿Cuál es la diferencia principal entre una window function y un `GROUP BY`?

A) Las window functions son más rápidas que GROUP BY.
B) GROUP BY mantiene todas las filas individuales; las window functions colapsan grupos.
C) Las window functions mantienen todas las filas individuales agregando columnas calculadas; GROUP BY colapsa filas en una por grupo.
D) No hay diferencia: son dos sintaxis para el mismo resultado.

---

**3.** (Sección 10.1) ¿Qué devuelve `LAG(monto, 2, 0)` en una window function?

A) El monto de dos filas adelante. Si no existe, devuelve 0.
B) El monto de dos filas atrás. Si no existe, devuelve 0.
C) El promedio de los últimos 2 montos.
D) La diferencia entre el monto actual y el de hace 2 filas.

---

**4.** (Sección 10.1) ¿Para qué sirve la cláusula `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`?

A) Para limitar el resultado a las últimas 2 filas de toda la tabla.
B) Para definir que la window function opere solo sobre la fila actual y las 2 anteriores.
C) Para crear una tabla temporal con las 2 filas previas.
D) Para ordenar las filas de 2 en 2.

---

**5.** (Sección 10.1) ¿En qué momento del orden lógico de ejecución se procesan las window functions?

A) Antes del WHERE, para tener todas las filas disponibles.
B) Después del WHERE y GROUP BY, pero antes del ORDER BY final.
C) Después del ORDER BY final, para respetar el orden solicitado.
D) Antes del FROM, como las subconsultas.

---

**6.** (Sección 10.2) En PostgreSQL, ¿cuál es la diferencia entre los tipos JSON y JSONB?

A) JSON es más rápido para consultar; JSONB es más rápido para insertar.
B) JSONB es binario, soporta índices GIN y es más rápido para consultar; JSON es texto plano.
C) No hay diferencia práctica, son alias del mismo tipo.
D) JSONB solo existe en PostgreSQL 15+.

---

**7.** (Sección 10.2) ¿Qué hace `jsonb_array_elements()` en PostgreSQL?

A) Cuenta la cantidad de elementos de un array JSON.
B) Convierte un array JSON en un conjunto de filas, una por cada elemento.
C) Ordena los elementos de un array JSON.
D) Elimina elementos duplicados de un array JSON.

---

**8.** (Sección 10.2) ¿Cuál es una ventaja del tipo `GEOGRAPHY` sobre `GEOMETRY` en PostGIS?

A) GEOGRAPHY es más rápido para cualquier tipo de cálculo espacial.
B) GEOGRAPHY considera la curvatura terrestre, lo que lo hace necesario para distancias grandes entre ciudades o países.
C) GEOGRAPHY ocupa menos espacio de almacenamiento.
D) GEOGRAPHY no requiere instalación de PostGIS.

---

**9.** (Sección 10.3) ¿Cuál es la diferencia principal entre OLTP y OLAP?

A) OLTP usa SQL; OLAP usa NoSQL.
B) OLTP está optimizado para operaciones transaccionales rápidas (muchas lecturas/escrituras de pocas filas); OLAP está optimizado para consultas analíticas sobre grandes volúmenes.
C) OLTP es para datos en la nube; OLAP es para datos locales.
D) OLTP y OLAP son dos nombres para la misma arquitectura.

---

**10.** (Sección 10.3) En un esquema estrella, ¿qué contiene la tabla de hechos?

A) Atributos descriptivos como nombre del cliente, categoría del producto y ciudad.
B) Métricas numéricas (monto, cantidad) y claves foráneas hacia las dimensiones.
C) Únicamente claves primarias de todas las tablas relacionadas.
D) Metadatos sobre las consultas ejecutadas contra el warehouse.

---

**11.** (Sección 10.3) ¿Qué es un SCD Tipo 2 (Slowly Changing Dimension)?

A) Una dimensión que se actualiza sobrescribiendo el valor anterior.
B) Una dimensión que nunca cambia después de ser creada.
C) Una dimensión que preserva la historia agregando una nueva fila con fecha de vigencia cada vez que un atributo cambia.
D) Una dimensión que se elimina y recrea cada noche.

---

**12.** (Sección 10.3) ¿Cuál es la función de una `dim_fecha` en un data warehouse?

A) Almacenar copias de seguridad de las fechas de transacciones.
B) Proveer atributos temporales precalculados (año, mes, trimestre, día de semana, feriado) para acelerar y simplificar consultas analíticas.
C) Registrar cuándo se ejecutó cada consulta.
D) Validar que las fechas en la tabla de hechos no sean futuras.

---

**13.** (Sección 10.4) ¿Cuál es la diferencia principal entre un data lake y un data warehouse?

A) El data lake es para datos menores a 1 TB; el data warehouse para volúmenes mayores.
B) El data lake almacena datos crudos en formato original (schema-on-read); el data warehouse almacena datos procesados y modelados listos para consulta (schema-on-write).
C) El data lake usa SQL; el data warehouse usa NoSQL.
D) Son lo mismo pero con distinto nombre según el proveedor cloud.

---

**14.** (Sección 10.4) ¿Qué característica define a BigQuery como "serverless"?

A) No necesita conexión a internet para funcionar.
B) El usuario no administra servidores ni clusters: los recursos de computación se asignan automáticamente al ejecutar cada consulta.
C) Solo puede ejecutar una consulta a la vez.
D) No requiere autenticación para acceder a los datos.

---

**15.** (Sección 10.4) ¿Cuál es una ventaja de usar Presto/Trino?

A) Almacena los datos de forma más eficiente que cualquier base de datos tradicional.
B) Permite consultar datos de múltiples fuentes (MySQL, S3, HDFS, Kafka) con una sola consulta SQL sin mover los datos.
C) Solo funciona con datos menores a 100 GB.
D) Es el motor más rápido para cargas transaccionales.

---

**16.** (Sección 10.5) ¿Qué establece el principio de mínimo privilegio?

A) Todos los empleados deben tener acceso completo a la base de datos para ser eficientes.
B) Cada usuario debe tener acceso exclusivamente a los datos y operaciones que necesita para hacer su trabajo.
C) Solo el gerente general puede consultar la base de datos.
D) Los permisos se otorgan automáticamente sin intervención humana.

---

**17.** (Sección 10.5) ¿Cuál es la forma correcta de prevenir SQL Injection?

A) Validar que el usuario esté autenticado antes de ejecutar cualquier consulta.
B) Escapar manualmente las comillas en los strings que vienen del usuario.
C) Usar consultas parametrizadas (prepared statements) en vez de concatenar strings del usuario.
D) Limitar el largo de los campos de entrada a 255 caracteres.

---

**18.** (Sección 10.5) ¿Qué problema tiene el hashing simple (SHA-256 sin salt) como método de anonimización?

A) El hash es reversible si se conoce el algoritmo.
B) Es vulnerable a ataques de diccionario cuando los valores posibles son pocos (ej: ciudades, nombres comunes).
C) Los hashes ocupan más espacio que los datos originales.
D) No se puede hacer `GROUP BY` sobre columnas hasheadas.

---

**19.** (Sección 10.5) ¿Por qué es problemático que una celda de un reporte agregado represente a una sola persona?

A) Porque viola el principio de k-anonimato: los datos dejan de ser anónimos ya que el valor agregado es idéntico al valor individual.
B) Porque los motores SQL no pueden hacer agregaciones sobre una sola fila.
C) Porque ocupa demasiado espacio en el reporte.
D) Porque es ilegal en todas las jurisdicciones.

---

**20.** (Sección 10.2, 10.3) ¿Cuál de estas combinaciones describe correctamente la arquitectura moderna de datos?

A) El data warehouse reemplaza completamente a las bases transaccionales.
B) Las bases transaccionales (OLTP) alimentan al data warehouse (OLAP) vía ETL; el data lake almacena los datos crudos como fuente de verdad a largo plazo.
C) El data lake y el data warehouse son mutuamente excluyentes: una empresa usa uno u otro.
D) Los tres sistemas (OLTP, OLAP, data lake) ejecutan exactamente las mismas consultas con la misma velocidad.

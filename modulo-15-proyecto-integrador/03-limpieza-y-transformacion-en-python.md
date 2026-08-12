# 15.3: Limpieza y transformación en Python

**Concepto:** cargar los CSVs extraídos con SQL, detectar y tratar valores nulos, duplicados y outliers. Transformar tipos, crear variables derivadas y preparar un dataset analítico limpio y consistente.

> ⬅ [Anterior: 15.2 Extracción con SQL](02-extraccion-con-sql.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.4 Análisis estadístico aplicado](04-analisis-estadistico-aplicado.md)

---

## Por qué esta sección importa

En el mundo real, los datos nunca vienen limpios. La base de datos puede tener errores de carga, duplicados por bugs del sistema, valores nulos donde debería haber números, outliers por fallas de cálculo, y formatos inconsistentes entre tablas. Un analista que corre `df.describe()` sin antes limpiar los datos es un analista que entrega conclusiones equivocadas.

Esta sección es el puente entre los datos crudos que extrajiste con SQL y el análisis estadístico que vas a hacer después. Cada decisión de limpieza que tomes acá — imputar un nulo con la media o con la mediana, eliminar un outlier o mantenerlo, corregir un tipo de dato — afecta todo lo que viene después. Por eso es importante que documentes **qué** hiciste y **por qué**.

El script generador de datos introdujo a propósito varios problemas. Vamos a detectarlos y resolverlos uno por uno.

---

## Paso 1: Cargar todos los CSVs

Cargá los 12 archivos que generaste en la sección anterior en un solo lugar:

```python
import pandas as pd
import numpy as np
import os

# Lista de archivos y nombres de DataFrame
archivos = {
    "p1": "p1_ingresos_mensuales.csv",
    "p2_cat": "p2_ingresos_categoria_mes.csv",
    "p2_sub": "p2_top_subcategorias.csv",
    "p2_mkt": "p2_gastos_marketing.csv",
    "p3_clientes": "p3_comportamiento_clientes.csv",
    "p3_frec": "p3_frecuencia_compra.csv",
    "p3_cohorte": "p3_recurrencia_cohorte.csv",
    "p4_clientes": "p4_metricas_cliente_canal.csv",
    "p4_canal": "p4_resumen_canal.csv",
    "p5_subcat": "p5_devoluciones_subcategoria.csv",
    "p5_motivo": "p5_motivo_devolucion.csv",
    "p5_clientes_dev": "p5_clientes_alta_devolucion.csv",
}

dataframes = {}
for nombre, archivo in archivos.items():
    if os.path.exists(archivo):
        df = pd.read_csv(archivo)
        dataframes[nombre] = df
        print(f"✓ {archivo}: {df.shape[0]} filas × {df.shape[1]} columnas")
    else:
        print(f"✗ {archivo} no encontrado. Ejecutá primero las consultas de la sección 15.2.")
```

---

## Paso 2: Inspección inicial

Antes de tocar nada, mirá cada DataFrame. La inspección tiene cinco preguntas estándar que deberías hacerle a cualquier dataset nuevo:

1. **¿Qué forma tiene?** (`df.shape`) — cantidad de filas y columnas.
2. **¿De qué tipo son las columnas?** (`df.dtypes`) — hay fechas guardadas como texto, números como objetos.
3. **¿Hay nulos?** (`df.isnull().sum()`) — cuántos y dónde.
4. **¿Hay duplicados?** (`df.duplicated().sum()`) — filas repetidas exactas.
5. **¿Hay valores extremos?** (`df.describe()`) — mín, máx, cuartiles, media.

Aplicá estas cinco preguntas a cada DataFrame:

```python
for nombre, df in dataframes.items():
    print(f"\n{'='*60}")
    print(f"  {nombre}  |  {df.shape[0]} filas × {df.shape[1]} columnas")
    print(f"{'='*60}")

    # 1. Tipos de datos
    print("\nTipos de datos:")
    print(df.dtypes.to_string())

    # 2. Nulos
    nulos = df.isnull().sum()
    nulos = nulos[nulos > 0]
    if len(nulos) > 0:
        print("\nValores nulos:")
        print(nulos.to_string())
    else:
        print("\nValores nulos: ✓ ninguno")

    # 3. Duplicados
    dups = df.duplicated().sum()
    print(f"\nFilas duplicadas: {dups}")

    # 4. Estadísticas descriptivas para columnas numéricas
    num_cols = df.select_dtypes(include=[np.number]).columns
    if len(num_cols) > 0:
        print(f"\nEstadísticas ({len(num_cols)} columnas numéricas):")
        print(df[num_cols].describe().to_string())
    else:
        print("\nSin columnas numéricas para describir.")
```

Tipos de problemas que deberías encontrar:

- **`p1` (ingresos mensuales):** fechas como texto, no como `datetime`. Los valores extremos de `ticket_promedio` pueden estar inflados por las órdenes con outlier de monto.
- **`p2_cat` (categorías por mes):** lo mismo con el texto de fechas. Algunas categorías pueden tener meses con 0 órdenes (faltantes).
- **`p3_clientes`:** `fecha_registro`, `primera_orden`, `ultima_orden` como texto. Posibles clientes con `primera_orden` nula (registrados pero nunca compraron). Clientes con `fecha_registro` > `primera_orden` (inconsistencia que introdujo el generador).
- **`p4_clientes`:** valores `total_devuelto` y `monto_total` que pueden ser 0 o nulos para clientes sin órdenes.
- **`p5_subcat`:** subcategorías con `tasa_devolucion_pct` extremadamente alta por tener pocas unidades.

---

## Paso 3: Tratar cada tipo de problema

### 3.1 Conversión de fechas

Muchas columnas de fecha vienen como `object` (texto). Convertilas a `datetime`:

```python
# p1 — ingresos mensuales
df = dataframes["p1"]
df["mes"] = pd.to_datetime(df["mes"] + "-01")  # '2022-01' → datetime
df = df.sort_values("mes").reset_index(drop=True)
dataframes["p1"] = df

# p2_cat — categorías por mes
df = dataframes["p2_cat"]
df["mes"] = pd.to_datetime(df["mes"] + "-01")
df = df.sort_values(["mes", "categoria"]).reset_index(drop=True)
dataframes["p2_cat"] = df

# p2_mkt — gastos marketing
df = dataframes["p2_mkt"]
df["mes"] = pd.to_datetime(df["mes"] + "-01")
df = df.sort_values(["mes", "canal"]).reset_index(drop=True)
dataframes["p2_mkt"] = df

# p3_clientes — comportamiento clientes
df = dataframes["p3_clientes"]
df["fecha_registro"] = pd.to_datetime(df["fecha_registro"])
df["primera_orden"] = pd.to_datetime(df["primera_orden"])
df["ultima_orden"] = pd.to_datetime(df["ultima_orden"])
dataframes["p3_clientes"] = df

print("✓ Fechas convertidas a datetime en p1, p2_cat, p2_mkt, p3_clientes.")
```

### 3.2 Clientes con inconsistencia temporal

El generador introdujo ~30 clientes cuya `fecha_registro` es posterior a su `primera_orden`. Esto simula un error de migración de datos. Vamos a detectarlos:

```python
df = dataframes["p3_clientes"]

# Clientes con registro posterior a su primera compra
inconsistentes = df[
    df["primera_orden"].notna() &
    (df["fecha_registro"] > df["primera_orden"])
]
print(f"Clientes con inconsistencia temporal: {len(inconsistentes)}")

if len(inconsistentes) > 0:
    print("\nMuestra de clientes inconsistentes:")
    print(inconsistentes[["cliente_id", "fecha_registro", "primera_orden"]].head(10))
```

**Qué hacer con estos clientes:** hay dos opciones razonables. Elegí una y justificala:

- **Opción A (corregir):** actualizar `fecha_registro` para que sea igual a `primera_orden` (o un día antes). Es lo que harías si el error fue en la migración.
- **Opción B (excluir):** eliminar estos clientes de los análisis que dependen de la fecha de registro (como las cohortes). Si son pocos (<1% de los datos), el impacto es mínimo.

Para este proyecto, vamos con la opción A porque es más conservadora (no perdemos datos de órdenes) y porque la inconsistencia es un error de registro, no de comportamiento del cliente:

```python
# Opción A: corregir fecha_registro
mascara = df["primera_orden"].notna() & (df["fecha_registro"] > df["primera_orden"])
df.loc[mascara, "fecha_registro"] = df.loc[mascara, "primera_orden"]
print(f"✓ {mascara.sum()} fechas de registro corregidas.")
dataframes["p3_clientes"] = df
```

### 3.3 Tratar valores nulos

El generador introdujo tres tipos de nulos:

**a) `precio_unitario` nulo en detalle_ordenes (~1%):** estos registros representan errores de carga del sistema de facturación. Como no tenemos el precio, no podemos saber el ingreso real de esa línea, pero sí sabemos que la orden existió. Para los análisis de ingresos, estos registros ya se excluyeron en las consultas SQL (`WHERE d.precio_unitario IS NOT NULL`). Verifiquemos que en los CSVs no haya nulos donde no debería:

```python
for nombre, df in dataframes.items():
    nulos = df.isnull().sum()
    nulos = nulos[nulos > 0]
    if len(nulos) > 0:
        print(f"⚠ {nombre}: {nulos.to_dict()}")
```

**b) `fecha_nacimiento` nulo en clientes (~3%):** esto es normal. No toda la gente quiere dar su fecha de nacimiento. Para este proyecto, `fecha_nacimiento` no se usó en las consultas SQL, así que no nos afecta. Si más adelante quisieras segmentar por edad, estos clientes quedarían en una categoría "sin dato".

**c) `monto_total` nulo en órdenes (0.5%):** son errores del sistema. Estas órdenes ya se excluyeron con `WHERE monto_total IS NOT NULL` en las consultas. Confirmamos:

```python
df = dataframes["p1"]
# Verificar que no haya nulos en las columnas que usamos
assert df["ingresos_totales"].isnull().sum() == 0, "Nulos en ingresos_totales"
assert df["cantidad_ordenes"].isnull().sum() == 0, "Nulos en cantidad_ordenes"
assert df["ticket_promedio"].isnull().sum() == 0, "Nulos en ticket_promedio"
print("✓ Sin nulos en las columnas críticas de p1.")
```

**d) Clientes sin órdenes (registrados pero nunca compraron):**

```python
df = dataframes["p3_clientes"]
sin_ordenes = df[df["total_ordenes"] == 0]
print(f"Clientes registrados que nunca compraron: {len(sin_ordenes)} "
      f"({len(sin_ordenes)/len(df)*100:.1f}%)")
```

Estos clientes son relevantes para la pregunta 4 (calidad por canal de adquisición). Si un canal trae muchos registros pero pocas compras, eso es información valiosa. **Los mantenemos en el análisis**, con `total_ordenes = 0` y `gasto_total = 0`.

### 3.4 Detectar y tratar duplicados

El generador introdujo ~50 órdenes duplicadas (mismo `orden_id`, mismo cliente, misma fecha). También introdujo los detalles correspondientes. Como las consultas SQL las hicimos sobre datos ya insertados, los duplicados pueden estar afectando nuestros CSVs. Revisemos:

```python
df = dataframes["p1"]
dups = df[df.duplicated(subset=["mes"], keep=False)]
if len(dups) > 0:
    print(f"⚠ p1: {len(dups)} registros tienen mes duplicado")
    print(dups.sort_values("mes"))
```

Los duplicados de órdenes no deberían crear meses duplicados en `p1` (porque esa consulta agrupa por mes con `SUM`). Pero sí pueden inflar las métricas de `p3_clientes` (si las órdenes duplicadas se cuentan dos veces para el mismo cliente). Revisá la cantidad de órdenes total:

```python
# Verificar coherencia: suma de ordenes por cliente ≈ total de ordenes
df = dataframes["p3_clientes"]
total_ordenes_segun_clientes = df["total_ordenes"].sum()
print(f"Total de órdenes según p3_clientes: {total_ordenes_segun_clientes}")

# Comparar con la consulta directa a la base
import sqlite3
conn = sqlite3.connect("lumina_store.db")
total_real = pd.read_sql_query(
    "SELECT COUNT(*) AS n FROM ordenes WHERE estado = 'completada' AND monto_total IS NOT NULL",
    conn
)["n"].iloc[0]
conn.close()
print(f"Total de órdenes real en la base: {total_real}")
print(f"Factor de inflación por duplicados: {total_ordenes_segun_clientes / total_real:.3f}")
```

Si el factor es > 1.0, hay órdenes duplicadas afectando las métricas. Para resolverlo, podemos volver a la base y extraer los datos excluyendo duplicados explícitos, o podemos deduplicar en Python. La opción más limpia es deduplicar en la consulta SQL:

```python
import sqlite3
conn = sqlite3.connect("lumina_store.db")

# Re-ejecutar la consulta de p1 excluyendo ordenes duplicadas
# (mantenemos la primera ocurrencia de cada orden_id)
df_limpio = pd.read_sql_query("""
    SELECT
        strftime('%Y-%m', fecha_orden) AS mes,
        COUNT(DISTINCT orden_id) AS cantidad_ordenes,
        ROUND(SUM(monto_total), 2) AS ingresos_totales,
        ROUND(AVG(monto_total), 2) AS ticket_promedio,
        COUNT(DISTINCT cliente_id) AS clientes_activos
    FROM (
        SELECT orden_id, cliente_id, fecha_orden, monto_total,
               ROW_NUMBER() OVER (PARTITION BY orden_id ORDER BY orden_id) AS rn
        FROM ordenes
        WHERE estado = 'completada' AND monto_total IS NOT NULL
    )
    WHERE rn = 1
    GROUP BY mes
    ORDER BY mes
""", conn)

# Lo mismo para p3_clientes
df_clientes_limpio = pd.read_sql_query("""
    SELECT
        c.cliente_id,
        c.fecha_registro,
        c.canal_adquisicion,
        COUNT(DISTINCT o.orden_id) AS total_ordenes,
        MIN(o.fecha_orden) AS primera_orden,
        MAX(o.fecha_orden) AS ultima_orden,
        ROUND(SUM(o.monto_total), 2) AS gasto_total,
        ROUND(AVG(o.monto_total), 2) AS ticket_promedio
    FROM clientes c
    LEFT JOIN (
        SELECT orden_id, cliente_id, fecha_orden, monto_total,
               ROW_NUMBER() OVER (PARTITION BY orden_id ORDER BY orden_id) AS rn
        FROM ordenes
        WHERE estado = 'completada' AND monto_total IS NOT NULL
    ) o ON c.cliente_id = o.cliente_id AND o.rn = 1
    GROUP BY c.cliente_id
    ORDER BY c.cliente_id
""", conn)

conn.close()

# Reemplazar los DataFrames
dataframes["p1"] = df_limpio.sort_values("mes").reset_index(drop=True)
dataframes["p1"]["mes"] = pd.to_datetime(dataframes["p1"]["mes"] + "-01")

dataframes["p3_clientes"] = df_clientes_limpio
dataframes["p3_clientes"]["fecha_registro"] = pd.to_datetime(
    dataframes["p3_clientes"]["fecha_registro"]
)
dataframes["p3_clientes"]["primera_orden"] = pd.to_datetime(
    dataframes["p3_clientes"]["primera_orden"]
)
dataframes["p3_clientes"]["ultima_orden"] = pd.to_datetime(
    dataframes["p3_clientes"]["ultima_orden"]
)

print("✓ DataFrames p1 y p3_clientes reemplazados con versiones deduplicadas.")
```

> **Lección importante:** lo ideal es deduplicar en la base de datos antes de extraer. Si encontrás un problema en Python, volvé a SQL y corregí la consulta. No te cases con el primer CSV que generaste.

### 3.5 Detectar y tratar outliers

Los outliers son valores que se alejan mucho del resto de los datos. Pueden ser errores (bug de cálculo) o valores reales pero extremos (un cliente corporativo que hace un pedido enorme). Antes de eliminarlos, hay que entenderlos.

**a) Outliers de `monto_total` en órdenes:**

El generador introdujo que ~0.5% de las órdenes tienen `monto_total` multiplicado por un factor aleatorio entre 3x y 8x. Esto simula un bug de cálculo de impuestos. Detectémoslos:

```python
# Usamos el criterio IQR (rango intercuartílico) para detectar outliers
conn = sqlite3.connect("lumina_store.db")
df_ordenes = pd.read_sql_query("""
    SELECT orden_id, cliente_id, fecha_orden, monto_total
    FROM (
        SELECT *, ROW_NUMBER() OVER (PARTITION BY orden_id ORDER BY orden_id) AS rn
        FROM ordenes
        WHERE estado = 'completada' AND monto_total IS NOT NULL
    )
    WHERE rn = 1
""", conn)
conn.close()

# Boxplot de monto_total
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

ax1.boxplot(df_ordenes["monto_total"].dropna(), vert=False)
ax1.set_title("Monto total — boxplot original")
ax1.set_xlabel("Monto ($)")

# IQR
Q1 = df_ordenes["monto_total"].quantile(0.25)
Q3 = df_ordenes["monto_total"].quantile(0.75)
IQR = Q3 - Q1
limite_superior = Q3 + 1.5 * IQR
limite_inferior = Q1 - 1.5 * IQR

outliers = df_ordenes[
    (df_ordenes["monto_total"] > limite_superior) |
    (df_ordenes["monto_total"] < limite_inferior)
]
print(f"Órdenes con outlier de monto: {len(outliers)} "
      f"({len(outliers)/len(df_ordenes)*100:.2f}%)")
print(f"Rango normal: ${limite_inferior:.0f} a ${limite_superior:.0f}")
print(f"Máximo outlier: ${outliers['monto_total'].max():.0f}")
print(f"Mediana: ${df_ordenes['monto_total'].median():.0f}")
print(f"Media con outliers: ${df_ordenes['monto_total'].mean():.0f}")
print(f"Media sin outliers: ${df_ordenes[~df_ordenes.index.isin(outliers.index)]['monto_total'].mean():.0f}")

# Boxplot sin outliers
ax2.boxplot(
    df_ordenes[~df_ordenes.index.isin(outliers.index)]["monto_total"].dropna(),
    vert=False
)
ax2.set_title("Monto total — sin outliers")
ax2.set_xlabel("Monto ($)")

plt.tight_layout()
plt.savefig("outliers_monto_total.png", dpi=150, bbox_inches="tight")
plt.show()
```

**Qué hacer con estos outliers:** para las órdenes con monto multiplicado por 3x-8x, el valor está claramente errado (es un bug). La opción más razonable es **excluirlas del análisis de ingresos y ticket promedio** porque distorsionan las medias. Ya lo estamos haciendo parcialmente: en las consultas SQL, los outliers inflan los totales mensuales. Vamos a rehacer la consulta de `p1` excluyendo outliers de monto:

```python
conn = sqlite3.connect("lumina_store.db")

# Calculamos el umbral de outlier en Python y lo aplicamos en SQL
# (alternativa: calcular el IQR directamente en SQL con window functions)
Q1_val = float(Q1)
Q3_val = float(Q3)
IQR_val = float(IQR)
limite_sup = Q3_val + 1.5 * IQR_val

df_p1_limpio = pd.read_sql_query(f"""
    SELECT
        strftime('%Y-%m', fecha_orden) AS mes,
        COUNT(DISTINCT orden_id) AS cantidad_ordenes,
        ROUND(SUM(monto_total), 2) AS ingresos_totales,
        ROUND(AVG(monto_total), 2) AS ticket_promedio,
        COUNT(DISTINCT cliente_id) AS clientes_activos
    FROM (
        SELECT orden_id, cliente_id, fecha_orden, monto_total,
               ROW_NUMBER() OVER (PARTITION BY orden_id ORDER BY orden_id) AS rn
        FROM ordenes
        WHERE estado = 'completada'
          AND monto_total IS NOT NULL
          AND monto_total <= {limite_sup}
    )
    WHERE rn = 1
    GROUP BY mes
    ORDER BY mes
""", conn)
conn.close()

dataframes["p1"] = df_p1_limpio.sort_values("mes").reset_index(drop=True)
dataframes["p1"]["mes"] = pd.to_datetime(dataframes["p1"]["mes"] + "-01")
print("✓ p1 actualizado excluyendo outliers de monto total.")
```

> **Justificación:** excluimos órdenes con `monto_total` por encima del umbral IQR porque el generador las marcó explícitamente como errores de cálculo. En un caso real, antes de excluir investigarías: ¿son pedidos B2B legítimos? ¿Son errores del sistema? ¿Hay notas de crédito asociadas? La respuesta determina si las excluís, las corregís o las mantenés.

**b) Productos con `precio_costo = 0`:**

El generador puso ~0.8% de productos con costo 0 (error de carga). Estos ya los excluimos de las consultas de margen con `WHERE p.precio_costo > 0`. Pero si queremos incluirlos en otros análisis, necesitamos imputarles un costo razonable:

```python
conn = sqlite3.connect("lumina_store.db")

# Ver el margen típico por categoría (precio_venta - precio_costo) / precio_venta
df_margen_cat = pd.read_sql_query("""
    SELECT
        categoria,
        AVG((precio_venta - precio_costo) / precio_venta) AS margen_pct_medio
    FROM productos
    WHERE precio_costo > 0 AND precio_venta > 0
    GROUP BY categoria
""", conn)
conn.close()
print("Margen porcentual medio por categoría:")
print(df_margen_cat)

# Podríamos imputar precio_costo = precio_venta * (1 - margen_pct_medio)
# Pero como ya los excluimos de las consultas de margen, no es necesario en este flujo.
```

### 3.6 Crear variables derivadas

Las variables derivadas son columnas nuevas que calculás a partir de las existentes y que son útiles para el análisis. Algunas ya las creaste en SQL; otras conviene crearlas en Python:

```python
# ── p1: tasa de crecimiento mensual ────────────────────────

df = dataframes["p1"]
df["crecimiento_ingresos_pct"] = df["ingresos_totales"].pct_change() * 100
df["crecimiento_ordenes_pct"] = df["cantidad_ordenes"].pct_change() * 100

# Media móvil de 3 meses para suavizar ruido
df["ingresos_ma3"] = df["ingresos_totales"].rolling(window=3, center=True).mean()
df["ordenes_ma3"] = df["cantidad_ordenes"].rolling(window=3, center=True).mean()

dataframes["p1"] = df
print("✓ Variables derivadas en p1: crecimiento mensual y medias moviles.")

# ── p3_clientes: antigüedad y tiempo entre compras ─────────

df = dataframes["p3_clientes"]
hoy = pd.Timestamp("2025-07-01")

# Dias desde el registro
df["antiguedad_dias"] = (hoy - df["fecha_registro"]).dt.days

# Categoria de cliente
def categorizar_cliente(n_ordenes):
    if n_ordenes == 0:
        return "sin_compras"
    elif n_ordenes == 1:
        return "comprador_unico"
    elif n_ordenes <= 3:
        return "comprador_ocasional"
    elif n_ordenes <= 10:
        return "comprador_frecuente"
    else:
        return "comprador_vip"

df["segmento"] = df["total_ordenes"].apply(categorizar_cliente)

# Tasa de recurrencia: >1 orden = recurrente
df["es_recurrente"] = df["total_ordenes"] > 1

# Dias entre primera y ultima orden (solo para quienes tienen >=2)
mascara = df["total_ordenes"] >= 2
df["dias_entre_primera_y_ultima"] = np.nan
df.loc[mascara, "dias_entre_primera_y_ultima"] = (
    df.loc[mascara, "ultima_orden"] - df.loc[mascara, "primera_orden"]
).dt.days

dataframes["p3_clientes"] = df
print("✓ Variables derivadas en p3_clientes: segmento, recurrencia, antiguedad.")

# ── p4_clientes: costo de adquisicion estimado ─────────────

# No tenemos costo por cliente individual, pero podemos hacer una
# estimación gruesa: costo_total_del_canal / clientes_nuevos_del_canal
df_mkt = dataframes["p2_mkt"]
df_clientes_canal = dataframes["p4_clientes"].copy()

# Sumar gasto de marketing por canal (todo el período)
gasto_por_canal = df_mkt.groupby("canal")["monto"].sum()

# Agregarlo al DataFrame de clientes
df_clientes_canal["gasto_marketing_canal"] = df_clientes_canal["canal_adquisicion"].map(gasto_por_canal)

# Nota: "organico" y "referido" no tienen fila en gastos_marketing → NaN.
# Les imputamos 0.
df_clientes_canal["gasto_marketing_canal"] = df_clientes_canal["gasto_marketing_canal"].fillna(0)

# Calcular ROI estimado por cliente
df_clientes_canal["roi_estimado"] = np.where(
    df_clientes_canal["gasto_marketing_canal"] > 0,
    (df_clientes_canal["gasto_total"] - df_clientes_canal["gasto_marketing_canal"])
    / df_clientes_canal["gasto_marketing_canal"],
    0
)

dataframes["p4_clientes"] = df_clientes_canal
print("✓ Variables derivadas en p4_clientes: gasto marketing, ROI estimado.")

# ── p5_subcat: flag de alerta por alta devolucion ──────────

df = dataframes["p5_subcat"]
tasa_media = df["tasa_devolucion_pct"].mean()
tasa_std = df["tasa_devolucion_pct"].std()
umbral_alerta = tasa_media + 2 * tasa_std
df["alerta_devolucion"] = df["tasa_devolucion_pct"] > umbral_alerta
dataframes["p5_subcat"] = df
print(f"✓ Flag de alerta en p5_subcat: umbral = {umbral_alerta:.1f}% "
      f"({df['alerta_devolucion'].sum()} subcategorías marcadas)")
```

---

## Paso 4: Guardar el dataset limpio

Después de toda la limpieza y transformación, guardá los DataFrames limpios para usarlos en las próximas secciones:

```python
# Crear carpeta para datos limpios
os.makedirs("datos_limpios", exist_ok=True)

for nombre, df in dataframes.items():
    archivo = f"datos_limpios/{nombre}_limpio.csv"
    df.to_csv(archivo, index=False)
    print(f"✓ {archivo} ({df.shape[0]} filas × {df.shape[1]} cols)")

print("\nTodos los datos limpios guardados en la carpeta 'datos_limpios/'.")
```

---

## Resumen de las decisiones de limpieza

Documentá tus decisiones. Acá va un ejemplo de cómo deberías registrarlo. Copialo en tu notebook o en un archivo `NOTAS_LIMPIEZA.md`:

| Problema detectado | Cantidad | Decisión | Justificación |
|---|---|---|---|
| Órdenes duplicadas (mismo `orden_id`) | ~50 | Excluir duplicados, quedarse con la primera ocurrencia | Error del sistema de facturación; los duplicados son idénticos, no reflejan compras reales adicionales |
| Órdenes con `monto_total` outlier (>Q3+1.5×IQR) | ~0.5% | Excluir del análisis de ingresos y ticket promedio | El generador las marcó como bug de cálculo de impuestos (3x-8x). No son ingresos reales |
| Clientes con `fecha_registro` > `primera_orden` | ~30 | Corregir: `fecha_registro` ← `primera_orden` | Error de migración. No perdemos datos relevantes y la inconsistencia es de registro, no de comportamiento |
| Productos con `precio_costo = 0` | ~0.8% | Excluir de cálculos de margen (`WHERE precio_costo > 0`) | Error de carga del sistema. Sin costo real no podemos calcular margen; son pocos y no distorsionan |
| `monto_total` nulo en órdenes | ~0.5% | Excluir de todos los análisis (`WHERE monto_total IS NOT NULL`) | Sin monto no podemos calcular ingresos, ticket ni márgenes |
| `fecha_nacimiento` nulo | ~3% | Mantener sin imputar | No se usa en este análisis. Si se necesitara, crear categoría "sin dato" |
| Clientes sin órdenes | Variable | Mantener en los datos | Son información relevante para analizar calidad de canales de adquisición |

---

## Verificación de la sección

Antes de avanzar a la sección 15.4, confirmá que:

- [ ] Cargaste todos los CSVs y los inspeccionaste (tipos, nulos, duplicados).
- [ ] Convertiste las fechas de texto a `datetime`.
- [ ] Detectaste y corregiste las inconsistencias temporales.
- [ ] Deduplicaste las órdenes en las consultas SQL (no manualmente).
- [ ] Detectaste y excluiste los outliers de `monto_total`.
- [ ] Creaste las variables derivadas (crecimiento, segmentos, ROI estimado, flag de alerta).
- [ ] Guardaste todos los DataFrames limpios en `datos_limpios/`.
- [ ] Documentaste cada decisión de limpieza (la tabla de arriba).

Si todo está en orden, pasá a la [Sección 15.4: Análisis estadístico aplicado](04-analisis-estadistico-aplicado.md).

---

> ⬅ [Anterior: 15.2 Extracción con SQL](02-extraccion-con-sql.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.4 Análisis estadístico aplicado](04-analisis-estadistico-aplicado.md)

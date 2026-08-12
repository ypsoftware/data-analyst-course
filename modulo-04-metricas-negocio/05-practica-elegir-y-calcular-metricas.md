# 4.5: Práctica — elegir y calcular métricas

Llegó el momento de ensuciarte las manos. En esta sección vas a:

1. Recibir un caso de negocio con un dataset.
2. Identificar de 3 a 5 métricas relevantes para la pregunta planteada.
3. Calcularlas con SQL y con pandas.
4. Justificar por qué descartaste otras métricas candidatas.
5. Escribir una recomendación basada en los números.

No se trata de que el código sea perfecto. Se trata de que ejercites el músculo de **traducir una pregunta de negocio a consultas que devuelvan números accionables**.

> ⬅ [Anterior: 4.4 De la pregunta de negocio a la métrica](04-de-la-pregunta-de-negocio-a-la-metrica.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## El caso: Suscripciones SaaS

Trabajás como analista de datos en **TaskFlow**, una empresa SaaS que vende una herramienta de gestión de proyectos. La empresa tiene tres planes: **Básico** ($15/mes), **Pro** ($49/mes) y **Enterprise** ($149/mes).

La CEO te llama a una reunión y te dice:

> "No tengo claro si estamos creciendo bien. Los ingresos suben, pero cada mes entra y sale un montón de gente. Quiero entender qué está pasando de verdad: ¿estamos reteniendo a los clientes que traemos? ¿Cuánto nos cuesta traerlos? ¿Los clientes que se van son valiosos o son los que no nos generaban nada?"

Tu misión: elegir y calcular las métricas que responden estas preguntas.

---

## Los datos

La empresa tiene una base de datos SQLite con la siguiente estructura. Vas a trabajar con tres tablas:

### Tabla `clientes`

| Columna | Tipo | Descripción |
|---|---|---|
| cliente_id | INTEGER | Identificador único del cliente |
| fecha_registro | DATE | Fecha en que se registró |
| plan | TEXT | 'basico', 'pro' o 'enterprise' |
| pais | TEXT | País del cliente |
| canal_adquisicion | TEXT | 'google_ads', 'facebook', 'organico', 'referido', 'email' |
| estado | TEXT | 'activo' o 'cancelado' |
| fecha_cancelacion | DATE | Fecha de cancelación (NULL si está activo) |

### Tabla `pagos`

| Columna | Tipo | Descripción |
|---|---|---|
| pago_id | INTEGER | Identificador único del pago |
| cliente_id | INTEGER | FK a clientes |
| fecha_pago | DATE | Fecha del pago |
| monto | REAL | Monto pagado en USD |
| periodo | TEXT | Mes al que corresponde el pago (formato 'YYYY-MM') |

### Tabla `gastos_marketing`

| Columna | Tipo | Descripción |
|---|---|---|
| gasto_id | INTEGER | Identificador único |
| canal | TEXT | Canal de adquisición |
| mes | TEXT | Mes del gasto (formato 'YYYY-MM') |
| monto | REAL | Gasto total en USD |

> **Nota:** las tablas ya existen en la base de datos `taskflow.db`. El código de abajo asume que ya la creaste. Si no, ejecutá primero el script de creación que está al final de la sección.

---

## Paso 1: Elegí tus métricas

Antes de tocar SQL o Python, **definí qué métricas vas a calcular y justificá por escrito por qué las elegiste**. Usá las cinco preguntas de la sección 4.4.

Acá hay una lista de métricas candidatas. No todas son relevantes para las preguntas de la CEO. Tu trabajo es elegir las que sí lo son y descartar las que no.

**Métricas candidatas:**

- A) Ingreso total por mes
- B) Cantidad de clientes nuevos por mes
- C) Tasa de retención mensual (cohorte)
- D) Churn rate mensual
- E) MRR (Monthly Recurring Revenue)
- F) CAC (Costo de Adquisición de Cliente) por canal
- G) ARPU (Average Revenue Per User)
- H) Ratio LTV / CAC
- I) Ticket promedio de soporte
- J) Cantidad de funcionalidades lanzadas por trimestre
- K) Distribución de clientes por plan
- L) MRR perdido por cancelaciones (churn MRR)
- M) Net Promoter Score

> **✏️ Ejercicio 1:** Elegí de 3 a 5 métricas de la lista. Justificá por qué las elegiste y por qué descartaste al menos otras dos. Escribí tu respuesta antes de seguir leyendo.

---

## Paso 2: Elegí métricas (respuesta razonada)

No hay una única respuesta correcta, pero sí hay métricas claramente mejores que otras para las preguntas que hizo la CEO. Acá va un razonamiento posible:

### Métricas elegidas (5):

1. **MRR mensual** → Responde "los ingresos suben". El MRR captura el ingreso recurrente (suscripciones), que es lo que importa en SaaS. Ignora pagos únicos. Es más informativo que "ingreso total".

2. **Churn rate mensual** → Responde "cada mes sale un montón de gente". Mide qué porcentaje de los clientes activos cancelan cada mes. Complementario a la retención.

3. **MRR perdido por churn (churn MRR)** → Responde "los clientes que se van ¿son valiosos?". Si el churn rate es 5 % pero los clientes que se van son todos del plan Enterprise, perdés mucha más plata que si se van del plan Básico.

4. **CAC por canal de adquisición** → Responde "¿cuánto nos cuesta traerlos?". Segmentado por canal porque Google Ads y Facebook tienen costos distintos y atraen clientes de distinta calidad.

5. **Ratio LTV / CAC por canal** → Combina las dos preguntas anteriores: ¿los clientes que traemos valen más de lo que cuesta traerlos? Segmentado por canal para saber dónde invertir más.

### Métricas descartadas (y por qué):

- **Ticket promedio de soporte (I):** mide eficiencia operativa, no crecimiento ni retención. No responde ninguna pregunta de la CEO.
- **Funcionalidades lanzadas (J):** mide velocidad de producto, no salud del negocio.
- **NPS (M):** sería útil si la CEO hubiera preguntado sobre satisfacción. Pero sus preguntas son sobre retención y costo — el NPS es una señal indirecta.
- **ARPU (G):** interesante pero redundante con MRR y LTV para las preguntas actuales.
- **Cantidad de clientes nuevos (B):** métrica de vanidad si no la acompañás con CAC y calidad (LTV). La CEO no preguntó "cuántos entran", preguntó "qué tan bien estamos".

---

## Paso 3: Calculá las métricas con SQL

Conectate a la base de datos y ejecutá las consultas. Si estás usando Python, podés correr SQL desde `sqlite3` o `pandas.read_sql_query`. Si preferís usar DB Browser for SQLite, también funciona.

### 3.1 — MRR mensual

El MRR es la suma de los pagos mensuales de todos los clientes activos en cada mes. Solo contamos suscripciones, no pagos únicos.

```sql
-- MRR mensual: suma de pagos de suscripción por mes
SELECT
    periodo,
    SUM(monto) AS mrr,
    COUNT(DISTINCT cliente_id) AS clientes_activos
FROM pagos
GROUP BY periodo
ORDER BY periodo;
```

### 3.2 — Churn rate mensual

El churn rate es el porcentaje de clientes que estaban activos al inicio del mes y cancelaron durante ese mes.

```sql
-- Churn rate mensual: clientes que cancelaron en el mes / clientes activos al inicio
WITH activos_inicio AS (
    SELECT
        periodo,
        COUNT(DISTINCT cliente_id) AS activos
    FROM pagos
    GROUP BY periodo
),
cancelaciones_mes AS (
    SELECT
        strftime('%Y-%m', fecha_cancelacion) AS periodo,
        COUNT(DISTINCT cliente_id) AS cancelados
    FROM clientes
    WHERE estado = 'cancelado'
    GROUP BY strftime('%Y-%m', fecha_cancelacion)
)
SELECT
    a.periodo,
    a.activos AS clientes_activos_inicio,
    COALESCE(c.cancelados, 0) AS clientes_cancelados,
    ROUND(COALESCE(c.cancelados, 0) * 100.0 / a.activos, 2) AS churn_rate_pct
FROM activos_inicio a
LEFT JOIN cancelaciones_mes c ON a.periodo = c.periodo
ORDER BY a.periodo;
```

### 3.3 — Churn MRR (ingreso perdido por cancelaciones)

No todos los clientes valen lo mismo. Si perdés un cliente Enterprise ($149/mes), perdés 10 veces más ingreso que si perdés un cliente Básico ($15/mes).

```sql
-- MRR perdido por cancelaciones en cada mes
SELECT
    strftime('%Y-%m', c.fecha_cancelacion) AS periodo,
    c.plan,
    COUNT(DISTINCT c.cliente_id) AS clientes_cancelados,
    SUM(p.monto) AS mrr_perdido
FROM clientes c
JOIN pagos p ON c.cliente_id = p.cliente_id
    AND p.periodo = strftime('%Y-%m', c.fecha_cancelacion, '-1 month')
    -- tomamos el último pago antes de cancelar como referencia de MRR perdido
WHERE c.estado = 'cancelado'
GROUP BY periodo, c.plan
ORDER BY periodo, c.plan;
```

### 3.4 — CAC por canal

El CAC se calcula como el gasto total en marketing de un canal en un mes, dividido por los clientes nuevos que entraron por ese canal en ese mismo mes. En la práctica, el CAC se calcula con un desfase (el gasto de este mes atrae clientes que cierran en 1-3 meses), pero para este ejercicio usamos una versión simplificada.

```sql
-- CAC por canal y mes (versión simplificada: gasto del mes / clientes nuevos del mes)
SELECT
    g.mes,
    g.canal,
    g.monto AS gasto_marketing,
    COUNT(DISTINCT c.cliente_id) AS clientes_nuevos,
    ROUND(g.monto * 1.0 / COUNT(DISTINCT c.cliente_id), 2) AS cac
FROM gastos_marketing g
LEFT JOIN clientes c
    ON c.canal_adquisicion = g.canal
    AND strftime('%Y-%m', c.fecha_registro) = g.mes
GROUP BY g.mes, g.canal
ORDER BY g.mes, g.canal;
```

### 3.5 — LTV y ratio LTV / CAC por canal

El LTV simplificado se calcula como ARPU × vida promedio del cliente. La vida promedio es 1 / churn rate mensual.

```sql
-- LTV y ratio LTV/CAC por canal (versión simplificada)
WITH churn_por_canal AS (
    SELECT
        canal_adquisicion,
        COUNT(DISTINCT CASE WHEN estado = 'cancelado' THEN cliente_id END) * 1.0
        / COUNT(DISTINCT cliente_id) AS churn_rate_global
    FROM clientes
    GROUP BY canal_adquisicion
),
arpu_por_canal AS (
    SELECT
        c.canal_adquisicion,
        SUM(p.monto) * 1.0 / COUNT(DISTINCT c.cliente_id) AS arpu_mensual
    FROM clientes c
    JOIN pagos p ON c.cliente_id = p.cliente_id
    GROUP BY c.canal_adquisicion
),
cac_por_canal AS (
    SELECT
        c.canal_adquisicion,
        SUM(g.monto) * 1.0 / COUNT(DISTINCT c.cliente_id) AS cac
    FROM clientes c
    JOIN gastos_marketing g
        ON c.canal_adquisicion = g.canal
    GROUP BY c.canal_adquisicion
)
SELECT
    a.canal_adquisicion AS canal,
    ROUND(a.arpu_mensual, 2) AS arpu_mensual,
    ROUND(ch.churn_rate_global * 100, 2) AS churn_rate_pct,
    ROUND(a.arpu_mensual / ch.churn_rate_global, 2) AS ltv_estimado,
    ROUND(cac.cac, 2) AS cac,
    ROUND((a.arpu_mensual / ch.churn_rate_global) / cac.cac, 2) AS ratio_ltv_cac
FROM arpu_por_canal a
JOIN churn_por_canal ch ON a.canal_adquisicion = ch.canal_adquisicion
JOIN cac_por_canal cac ON a.canal_adquisicion = cac.canal_adquisicion
ORDER BY ratio_ltv_cac DESC;
```

---

## Paso 4: Calculá las métricas con pandas

Si preferís trabajar en Python puro sin SQL, acá tenés el mismo análisis con pandas. Asumimos que los datos están en DataFrames.

```python
import pandas as pd
import numpy as np

# ------------------------------------------------------------------
# Datos simulados para el ejercicio
# ------------------------------------------------------------------
# Si no tenés la base SQLite, podés trabajar con estos DataFrames:

np.random.seed(42)

# Generar clientes
n_clientes = 500
fechas_registro = pd.date_range('2024-01-01', '2024-12-31', freq='D')
planes = ['basico', 'basico', 'basico', 'pro', 'pro', 'enterprise']
canales = ['google_ads', 'facebook', 'organico', 'email', 'referido', 'google_ads']
paises = ['AR', 'MX', 'CL', 'CO', 'PE']

clientes_df = pd.DataFrame({
    'cliente_id': range(1, n_clientes + 1),
    'fecha_registro': np.random.choice(fechas_registro, n_clientes),
    'plan': np.random.choice(planes, n_clientes),
    'pais': np.random.choice(paises, n_clientes),
    'canal_adquisicion': np.random.choice(canales, n_clientes),
})

# 20 % de clientes cancelan en algún momento
cancelan = np.random.choice(clientes_df['cliente_id'], size=int(n_clientes * 0.20), replace=False)
clientes_df['estado'] = 'activo'
clientes_df.loc[clientes_df['cliente_id'].isin(cancelan), 'estado'] = 'cancelado'

# Fecha de cancelación = fecha_registro + random(30 a 270 días)
clientes_df['fecha_cancelacion'] = pd.NaT
clientes_df.loc[clientes_df['estado'] == 'cancelado', 'fecha_cancelacion'] = (
    clientes_df.loc[clientes_df['estado'] == 'cancelado', 'fecha_registro']
    + pd.to_timedelta(np.random.randint(30, 271, size=len(cancelan)), unit='D')
)

# Generar pagos mensuales para cada cliente activo en cada mes
precios = {'basico': 15, 'pro': 49, 'enterprise': 149}
pagos_rows = []
for _, cliente in clientes_df.iterrows():
    inicio = cliente['fecha_registro']
    fin = cliente['fecha_cancelacion'] if cliente['estado'] == 'cancelado' else pd.Timestamp('2025-01-31')
    fecha = inicio + pd.DateOffset(months=0)
    while fecha <= fin:
        pagos_rows.append({
            'cliente_id': cliente['cliente_id'],
            'fecha_pago': fecha.replace(day=1),
            'monto': precios[cliente['plan']],
            'periodo': fecha.strftime('%Y-%m')
        })
        fecha += pd.DateOffset(months=1)

pagos_df = pd.DataFrame(pagos_rows)

# Gastos de marketing por canal y mes
gastos_rows = []
for mes in pd.date_range('2024-01-01', '2024-12-01', freq='MS'):
    for canal in canales:
        gastos_rows.append({
            'canal': canal,
            'mes': mes.strftime('%Y-%m'),
            'monto': np.random.uniform(1000, 5000)
        })
gastos_df = pd.DataFrame(gastos_rows)

print("Datos cargados:")
print(f"  Clientes: {len(clientes_df)}")
print(f"  Pagos: {len(pagos_df)}")
print(f"  Registros de gastos: {len(gastos_df)}")
```

### 4.1 — MRR mensual

```python
mrr_mensual = (
    pagos_df.groupby('periodo')
    .agg(mrr=('monto', 'sum'), clientes_activos=('cliente_id', 'nunique'))
    .reset_index()
    .sort_values('periodo')
)
print("MRR mensual:")
print(mrr_mensual.to_string(index=False))
```

### 4.2 — Churn rate mensual

```python
# Clientes activos al inicio de cada mes (tenían al menos un pago en ese mes)
activos_por_mes = (
    pagos_df.groupby('periodo')['cliente_id'].nunique()
    .reset_index(name='activos')
)

# Clientes que cancelaron en cada mes
clientes_df['mes_cancelacion'] = clientes_df['fecha_cancelacion'].dt.strftime('%Y-%m')
cancelados_por_mes = (
    clientes_df[clientes_df['estado'] == 'cancelado']
    .groupby('mes_cancelacion')['cliente_id'].nunique()
    .reset_index(name='cancelados')
)

# Unir
churn_mensual = activos_por_mes.merge(
    cancelados_por_mes,
    left_on='periodo',
    right_on='mes_cancelacion',
    how='left'
)
churn_mensual['cancelados'] = churn_mensual['cancelados'].fillna(0).astype(int)
churn_mensual['churn_rate_pct'] = (
    (churn_mensual['cancelados'] / churn_mensual['activos']) * 100
).round(2)
churn_mensual = churn_mensual[['periodo', 'activos', 'cancelados', 'churn_rate_pct']]

print("\nChurn rate mensual:")
print(churn_mensual.to_string(index=False))
```

### 4.3 — Churn MRR (ingreso perdido)

```python
# Para cada cliente cancelado, tomamos su último pago como referencia del MRR perdido
cancelados = clientes_df[clientes_df['estado'] == 'cancelado'].copy()
cancelados['mes_cancelacion'] = cancelados['fecha_cancelacion'].dt.strftime('%Y-%m')

# Encontramos el último pago antes de la cancelación
ultimo_pago = (
    pagos_df[pagos_df['cliente_id'].isin(cancelados['cliente_id'])]
    .sort_values(['cliente_id', 'fecha_pago'])
    .groupby('cliente_id')
    .last()
    .reset_index()
)

churn_mrr = cancelados.merge(
    ultimo_pago[['cliente_id', 'monto', 'periodo']],
    on='cliente_id',
    suffixes=('_cancelado', '_ultimo_pago')
)

churn_mrr_agg = (
    churn_mrr.groupby(['mes_cancelacion', 'plan'])
    .agg(clientes_cancelados=('cliente_id', 'nunique'), mrr_perdido=('monto', 'sum'))
    .reset_index()
    .sort_values(['mes_cancelacion', 'plan'])
)

print("\nChurn MRR (ingreso perdido por cancelaciones):")
print(churn_mrr_agg.to_string(index=False))
```

### 4.4 — CAC por canal y mes

```python
# Clientes nuevos por mes y canal
clientes_nuevos = (
    clientes_df.copy()
)
clientes_nuevos['mes_registro'] = clientes_nuevos['fecha_registro'].dt.strftime('%Y-%m')
nuevos_por_mes_canal = (
    clientes_nuevos.groupby(['mes_registro', 'canal_adquisicion'])['cliente_id'].nunique()
    .reset_index(name='clientes_nuevos')
)

# Unir con gastos
cac = gastos_df.merge(
    nuevos_por_mes_canal,
    left_on=['mes', 'canal'],
    right_on=['mes_registro', 'canal_adquisicion'],
    how='left'
)
cac['clientes_nuevos'] = cac['clientes_nuevos'].fillna(0)
cac['cac'] = (cac['monto'] / cac['clientes_nuevos']).round(2)
cac = cac[cac['clientes_nuevos'] > 0]

print("\nCAC por canal y mes:")
print(cac[['mes', 'canal', 'monto', 'clientes_nuevos', 'cac']].to_string(index=False))
```

### 4.5 — LTV y ratio LTV / CAC por canal

```python
# ARPU mensual por canal (ingreso total por canal / clientes únicos por canal)
ingreso_por_canal = (
    pagos_df.merge(clientes_df[['cliente_id', 'canal_adquisicion']], on='cliente_id')
    .groupby('canal_adquisicion')
    .agg(ingreso_total=('monto', 'sum'), clientes_unicos=('cliente_id', 'nunique'))
    .reset_index()
)
ingreso_por_canal['arpu_mensual'] = (
    ingreso_por_canal['ingreso_total'] / ingreso_por_canal['clientes_unicos']
)

# Churn rate global por canal
churn_por_canal = (
    clientes_df.groupby('canal_adquisicion')
    .agg(
        total_clientes=('cliente_id', 'nunique'),
        cancelados=('estado', lambda x: (x == 'cancelado').sum())
    )
    .reset_index()
)
churn_por_canal['churn_rate'] = churn_por_canal['cancelados'] / churn_por_canal['total_clientes']

# CAC global por canal (gasto total / clientes únicos)
cac_por_canal = (
    gastos_df.groupby('canal')
    .agg(gasto_total=('monto', 'sum'))
    .reset_index()
)
clientes_por_canal = (
    clientes_df.groupby('canal_adquisicion')['cliente_id'].nunique()
    .reset_index(name='total_clientes')
)
cac_por_canal = cac_por_canal.merge(clientes_por_canal, left_on='canal', right_on='canal_adquisicion')
cac_por_canal['cac'] = cac_por_canal['gasto_total'] / cac_por_canal['total_clientes']

# LTV / CAC
ltv_cac = ingreso_por_canal.merge(churn_por_canal, on='canal_adquisicion')
ltv_cac = ltv_cac.merge(cac_por_canal[['canal', 'cac']], left_on='canal_adquisicion', right_on='canal')
ltv_cac['ltv_estimado'] = ltv_cac['arpu_mensual'] / ltv_cac['churn_rate']
ltv_cac['ratio_ltv_cac'] = (ltv_cac['ltv_estimado'] / ltv_cac['cac']).round(2)

print("\nLTV y ratio LTV/CAC por canal:")
print(ltv_cac[['canal_adquisicion', 'arpu_mensual', 'churn_rate', 'ltv_estimado', 'cac', 'ratio_ltv_cac']].to_string(index=False))
```

---

## Paso 5: Interpretá los resultados

Con los números en la mano, es hora de responder las preguntas originales de la CEO. Escribí tus conclusiones en 3 a 5 párrafos.

> **✏️ Ejercicio 2:** Usando los resultados de tus consultas (o los DataFrames de pandas), respondé por escrito:
>
> 1. ¿Estamos reteniendo a los clientes que traemos? ¿El churn es constante o empeora?
> 2. ¿Cuánto nos cuesta traerlos? ¿Hay diferencias importantes entre canales?
> 3. ¿Los clientes que se van son valiosos o de bajo valor?
> 4. Si tuvieras que recomendar **una sola acción** a la CEO basada en estos números, ¿cuál sería y por qué?

---

## Paso 6: Verificación

Para saber si hiciste bien el análisis, verificá lo siguiente:

- [ ] Calculaste al menos 3 métricas distintas.
- [ ] Al menos una métrica está segmentada (por canal, por plan o por cohorte).
- [ ] Identificaste correctamente el denominador en cada tasa (no confundiste "clientes totales" con "clientes activos").
- [ ] Justificaste por escrito por qué descartaste al menos 2 métricas de la lista de candidatas.
- [ ] Escribiste una recomendación concreta basada en los números, no en intuición.
- [ ] Si usaste SQL, las consultas corren sin errores.
- [ ] Si usaste pandas, los DataFrames se generan sin errores.

Si algo no te salió, revisá las secciones anteriores del módulo. Si te trabaste con SQL, el Módulo 5 (SQL fundamental) te va a dar todas las herramientas. Si te trabaste con el diseño de métricas, volvé a las secciones 4.3 y 4.4.

---

## Script de creación de la base de datos (opcional)

Si querés crear la base SQLite real para practicar, guardá este script como `crear_taskflow.py` y ejecutalo. Genera datos sintéticos con el mismo patrón que usamos arriba.

```python
import sqlite3
import pandas as pd
import numpy as np

np.random.seed(42)
conn = sqlite3.connect('taskflow.db')

# --- Clientes ---
n = 500
fechas = pd.date_range('2024-01-01', '2024-12-31', freq='D')
planes_lista = ['basico', 'basico', 'basico', 'pro', 'pro', 'enterprise']
canales_lista = ['google_ads', 'facebook', 'organico', 'email', 'referido', 'google_ads']
paises_lista = ['AR', 'MX', 'CL', 'CO', 'PE']

clientes = pd.DataFrame({
    'cliente_id': range(1, n + 1),
    'fecha_registro': np.random.choice(fechas, n),
    'plan': np.random.choice(planes_lista, n),
    'pais': np.random.choice(paises_lista, n),
    'canal_adquisicion': np.random.choice(canales_lista, n),
})

cancelan = np.random.choice(clientes['cliente_id'], size=int(n * 0.20), replace=False)
clientes['estado'] = 'activo'
clientes.loc[clientes['cliente_id'].isin(cancelan), 'estado'] = 'cancelado'

clientes['fecha_cancelacion'] = None
cancelados_mask = clientes['estado'] == 'cancelado'
clientes.loc[cancelados_mask, 'fecha_cancelacion'] = (
    clientes.loc[cancelados_mask, 'fecha_registro']
    + pd.to_timedelta(np.random.randint(30, 271, size=cancelados_mask.sum()), unit='D')
)

clientes.to_sql('clientes', conn, index=False, if_exists='replace')

# --- Pagos ---
precios = {'basico': 15, 'pro': 49, 'enterprise': 149}
pagos_rows = []
for _, c in clientes.iterrows():
    inicio = c['fecha_registro']
    fin = pd.Timestamp(c['fecha_cancelacion']) if c['estado'] == 'cancelado' else pd.Timestamp('2025-01-31')
    fecha = pd.Timestamp(inicio).replace(day=1)
    while fecha <= fin:
        pagos_rows.append({
            'pago_id': len(pagos_rows) + 1,
            'cliente_id': c['cliente_id'],
            'fecha_pago': fecha,
            'monto': precios[c['plan']],
            'periodo': fecha.strftime('%Y-%m')
        })
        fecha += pd.DateOffset(months=1)

pagos = pd.DataFrame(pagos_rows)
pagos.to_sql('pagos', conn, index=False, if_exists='replace')

# --- Gastos marketing ---
gastos = []
for mes in pd.date_range('2024-01-01', '2024-12-01', freq='MS'):
    for canal in canales_lista:
        gastos.append({
            'gasto_id': len(gastos) + 1,
            'canal': canal,
            'mes': mes.strftime('%Y-%m'),
            'monto': round(np.random.uniform(1000, 5000), 2)
        })

gastos_df = pd.DataFrame(gastos)
gastos_df.to_sql('gastos_marketing', conn, index=False, if_exists='replace')

conn.close()
print("Base de datos taskflow.db creada con datos sintéticos.")
```

Ejecutalo una vez:

```bash
python crear_taskflow.py
```

Y después podés conectarte desde Python con:

```python
import sqlite3
conn = sqlite3.connect('taskflow.db')
# tus consultas acá
conn.close()
```

---

Con esto completaste la práctica del Módulo 4. Pasá al test de autoevaluación para medir tu comprensión.

---
⬅ [Anterior: 4.4 De la pregunta de negocio a la métrica](04-de-la-pregunta-de-negocio-a-la-metrica.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

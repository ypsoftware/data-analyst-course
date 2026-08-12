# 15.4: Análisis estadístico aplicado

**Concepto:** para cada una de las cinco preguntas de negocio, elegir la técnica estadística correcta, aplicarla sobre los datos limpios, interpretar los resultados y traducirlos a lenguaje de negocio.

> ⬅ [Anterior: 15.3 Limpieza y transformación](03-limpieza-y-transformacion-en-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.5 Visualización y comunicación](05-visualizacion-y-comunicacion.md)

---

## Elegir la herramienta correcta

En los módulos anteriores estudiaste muchas técnicas estadísticas. La habilidad más importante de esta sección no es calcular un p-valor — eso lo hace `scipy` en una línea — sino **elegir cuál técnica aplicar a cada pregunta**. Usar la herramienta equivocada es peor que no usar ninguna.

Cada pregunta de la CEO requiere una técnica distinta. Veamos cuál aplica a cada una y por qué.

| Pregunta | Tipo de pregunta | Técnica principal | Justificación |
|---|---|---|---|
| 1. Evolución de ingresos | Descriptiva + tendencia | Estadística descriptiva, descomposición de series | Queremos describir el pasado y detectar si la desaceleración es tendencia o estacionalidad |
| 2. Crecimiento por categoría y margen | Descriptiva + comparación | Estadística descriptiva, tasas de crecimiento | Describir y comparar desempeño entre categorías |
| 3. Retención de clientes | Descriptiva + probabilidad | Análisis de cohortes, distribuciones de frecuencia | Medir comportamiento de repetición de compra |
| 4. Diferencias por canal de adquisición | Inferencia (comparación de grupos) | ANOVA de una vía, prueba de Kruskal-Wallis | Comparar medias de gasto entre múltiples grupos (canales) |
| 5. Factores de devolución | Asociación + inferencia | Prueba chi-cuadrado, regresión lineal múltiple | Asociación entre variables categóricas (motivo/categoría) y modelar predictores de devolución |

---

## Pregunta 1: ¿Cómo evolucionaron los ingresos?

**Objetivo estadístico:** describir la serie temporal de ingresos, cuantificar la tendencia de desaceleración, identificar estacionalidad.

### 1.1 Estadística descriptiva de la serie

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import statsmodels.api as sm
import warnings
warnings.filterwarnings("ignore")

# Cargar datos limpios
df = pd.read_csv("datos_limpios/p1_limpio.csv", parse_dates=["mes"])

print("─── Estadística descriptiva de ingresos mensuales ───\n")
print(df[["ingresos_totales", "cantidad_ordenes", "ticket_promedio", "clientes_activos"]].describe())

# Calcular métricas clave
print(f"\nIngreso total en el período: ${df['ingresos_totales'].sum():,.0f}")
print(f"Ingreso mensual promedio:   ${df['ingresos_totales'].mean():,.0f}")
print(f"Ingreso mensual mediano:     ${df['ingresos_totales'].median():,.0f}")
print(f"Desviación estándar mensual: ${df['ingresos_totales'].std():,.0f}")
print(f"Coeficiente de variación:    {df['ingresos_totales'].std() / df['ingresos_totales'].mean() * 100:.1f}%")
print(f"Ticket promedio general:     ${df['ticket_promedio'].mean():.2f}")
```

### 1.2 ¿Hay una tendencia de desaceleración real?

Para responder esto, ajustamos una regresión lineal de `ingresos_totales` contra el tiempo (mes como variable numérica). La pendiente nos dice cuánto cambian los ingresos por mes en promedio. Si la pendiente es negativa, hay desaceleración.

```python
# Crear variable numérica de mes
df["mes_num"] = range(len(df))

# Regresión lineal: ingresos ~ tiempo
X = sm.add_constant(df["mes_num"])  # Agregar intercepto
y = df["ingresos_totales"]

modelo = sm.OLS(y, X).fit()
print("─── Regresión: Ingresos vs. Tiempo ───\n")
print(modelo.summary().tables[1])

pendiente = modelo.params["mes_num"]
p_valor = modelo.pvalues["mes_num"]
r2 = modelo.rsquared

print(f"\nInterpretación:")
print(f"  Pendiente: ${pendiente:,.0f} por mes")
print(f"  p-valor de la pendiente: {p_valor:.4f}")
print(f"  R²: {r2:.3f} ({r2*100:.1f}% de la varianza explicada)")

if p_valor < 0.05:
    if pendiente > 0:
        print(f"  → CONCLUSIÓN: Los ingresos tienen una tendencia CRECIENTE "
              f"significativa (${pendiente:,.0f}/mes). No hay desaceleración "
              f"general; el aplanamiento que percibe la CEO puede ser estacional.")
    else:
        print(f"  → CONCLUSIÓN: Los ingresos tienen una tendencia DECRECIENTE "
              f"significativa (${pendiente:,.0f}/mes). La percepción de la CEO es "
              f"correcta: hay una desaceleración real respaldada por los datos.")
else:
    print(f"  → CONCLUSIÓN: No se detecta una tendencia estadísticamente "
          f"significativa. Los cambios mensuales pueden deberse al azar o a "
          f"estacionalidad.")
```

### 1.3 ¿Hay estacionalidad?

Para detectar estacionalidad, separamos la serie en sus componentes: tendencia, estacionalidad y residuo:

```python
from statsmodels.tsa.seasonal import seasonal_decompose

# Descomposición aditiva (supone que la estacionalidad no crece con la tendencia)
serie = df.set_index("mes")["ingresos_totales"]
descomposicion = seasonal_decompose(serie, model="additive", period=12)

fig, axes = plt.subplots(4, 1, figsize=(14, 10))
descomposicion.observed.plot(ax=axes[0], title="Serie observada (ingresos mensuales)")
descomposicion.trend.plot(ax=axes[1], title="Tendencia")
descomposicion.seasonal.plot(ax=axes[2], title="Estacionalidad")
descomposicion.resid.plot(ax=axes[3], title="Residuo (ruido)")

for ax in axes:
    ax.set_ylabel("$")
axes[3].set_xlabel("")
plt.tight_layout()
plt.savefig("p1_descomposicion_serie.png", dpi=150, bbox_inches="tight")
plt.show()

# Identificar meses pico y valle
estacionalidad = descomposicion.seasonal.dropna()
meses_pico = estacionalidad.nlargest(3)
meses_valle = estacionalidad.nsmallest(3)
print("Meses con mayor efecto estacional positivo:")
print(meses_pico)
print("\nMeses con mayor efecto estacional negativo:")
print(meses_valle)
```

### 1.4 Crecimiento intermensual

```python
# Estadística del crecimiento porcentual mes a mes
crecimiento = df["crecimiento_ingresos_pct"].dropna()

print("─── Crecimiento intermensual ───")
print(f"Media:     {crecimiento.mean():.2f}%")
print(f"Mediana:   {crecimiento.median():.2f}%")
print(f"Desv. est: {crecimiento.std():.2f}%")
print(f"Mínimo:    {crecimiento.min():.2f}%")
print(f"Máximo:    {crecimiento.max():.2f}%")
print(f"Meses con crecimiento negativo: {(crecimiento < 0).sum()} de {len(crecimiento)}")

# ¿La media de crecimiento es significativamente distinta de 0?
t_stat, p_valor_crec = stats.ttest_1samp(crecimiento, 0)
print(f"\nPrueba t (H0: crecimiento medio = 0):")
print(f"  t = {t_stat:.3f}, p = {p_valor_crec:.4f}")
if p_valor_crec < 0.05:
    print(f"  → El crecimiento mensual promedio ({crecimiento.mean():.2f}%) "
          f"es significativamente distinto de cero.")
else:
    print(f"  → No se puede afirmar que el crecimiento mensual promedio sea "
          f"distinto de cero.")
```

---

## Pregunta 2: ¿Qué categorías crecen y cuáles caen?

**Objetivo estadístico:** comparar el desempeño de las tres categorías en ingresos, margen y tendencia.

### 2.1 Ingresos y margen por categoría (todo el período)

```python
df_cat = pd.read_csv("datos_limpios/p2_cat_limpio.csv", parse_dates=["mes"])

# Agregar por categoría para todo el período
resumen_cat = df_cat.groupby("categoria").agg(
    ingresos_totales=("ingresos", "sum"),
    costo_total=("costo_total", "sum"),
    margen_bruto_total=("margen_bruto", "sum"),
    unidades_vendidas=("unidades_vendidas", "sum"),
    ordenes=("cantidad_ordenes", "sum"),
    margen_pct_medio=("margen_pct", "mean"),
    ticket_promedio=("ingresos", lambda x: x.sum() / len(x) if len(x) > 0 else 0),
).reset_index()

resumen_cat["porcentaje_ingresos"] = (
    resumen_cat["ingresos_totales"] / resumen_cat["ingresos_totales"].sum() * 100
)
resumen_cat["porcentaje_margen"] = (
    resumen_cat["margen_bruto_total"] / resumen_cat["margen_bruto_total"].sum() * 100
)

print("─── Resumen por categoría ───\n")
print(resumen_cat[["categoria", "ingresos_totales", "porcentaje_ingresos",
                    "margen_bruto_total", "porcentaje_margen",
                    "margen_pct_medio", "unidades_vendidas", "ordenes"]].to_string(index=False))
```

### 2.2 Tendencia de cada categoría (pendiente de crecimiento)

```python
# Calcular la pendiente de crecimiento para cada categoría
for categoria in df_cat["categoria"].unique():
    df_c = df_cat[df_cat["categoria"] == categoria].sort_values("mes").copy()
    df_c["mes_num"] = range(len(df_c))

    X = sm.add_constant(df_c["mes_num"])
    y = df_c["ingresos"]

    modelo_cat = sm.OLS(y, X).fit()
    pendiente = modelo_cat.params["mes_num"]
    p_val = modelo_cat.pvalues["mes_num"]

    direccion = "↗ CRECE" if pendiente > 0 else "↘ CAE"
    sig = " (significativo)" if p_val < 0.05 else " (no significativo)"

    print(f"  {categoria}: pendiente = ${pendiente:,.0f}/mes {direccion} "
          f"p={p_val:.4f}{sig}")

# Prueba de igualdad de pendientes (interacción categoría × tiempo)
# Esto nos dice si las categorías crecen a ritmos distintos
import statsmodels.formula.api as smf

df_cat["mes_num"] = df_cat.groupby("categoria").cumcount()
modelo_interaccion = smf.ols(
    "ingresos ~ mes_num * categoria", data=df_cat
).fit()
print("\n─── ¿Las categorías crecen a ritmos distintos? ───")
print(f"R² del modelo con interacción: {modelo_interaccion.rsquared:.3f}")
# Tabla ANOVA para ver si la interacción es significativa
from statsmodels.stats.anova import anova_lm
anova_result = anova_lm(modelo_interaccion)
print(anova_result)
```

### 2.3 Relación entre gasto de marketing e ingresos por categoría

```python
df_mkt = pd.read_csv("datos_limpios/p2_mkt_limpio.csv", parse_dates=["mes"])

# Agrupar gasto de marketing por mes (todos los canales)
mkt_por_mes = df_mkt.groupby("mes")["monto"].sum().reset_index()
mkt_por_mes.columns = ["mes", "gasto_mkt_total"]

# Relacionar con ingresos mensuales
df_p1 = pd.read_csv("datos_limpios/p1_limpio.csv", parse_dates=["mes"])
df_roi = df_p1.merge(mkt_por_mes, on="mes", how="left")

# Correlación entre gasto de marketing e ingresos
corr_mkt_ingresos, p_corr_mkt = stats.pearsonr(
    df_roi["gasto_mkt_total"], df_roi["ingresos_totales"]
)
print(f"\n─── Relación Marketing vs. Ingresos ───")
print(f"Correlación de Pearson: r = {corr_mkt_ingresos:.3f}, p = {p_corr_mkt:.4f}")

# ROI global estimado
gasto_mkt_total = df_roi["gasto_mkt_total"].sum()
ingresos_total = df_roi["ingresos_totales"].sum()
roi_global = (ingresos_total - gasto_mkt_total) / gasto_mkt_total
print(f"ROI estimado global: {roi_global:.2f}x "
      f"(por cada $1 en marketing, ${1+roi_global:.2f} en ingresos)")
```

---

## Pregunta 3: ¿Los clientes vuelven a comprar?

**Objetivo estadístico:** medir la tasa de retención, comparar cohortes, describir la distribución de frecuencia de compra.

### 3.1 Distribución de frecuencia de compra

```python
df_frec = pd.read_csv("datos_limpios/p3_frec_limpio.csv")

print("─── Distribución de frecuencia de compra ───\n")
print(df_frec.to_string(index=False))

# ¿Qué porcentaje de clientes compra una sola vez?
compra_unica_pct = df_frec[df_frec["total_ordenes"] == 1]["porcentaje"].values
if len(compra_unica_pct) > 0:
    print(f"\nClientes que compran UNA sola vez: {compra_unica_pct[0]:.1f}%")

# ¿Qué porcentaje compra 3+ veces?
compra_3plus = df_frec[df_frec["total_ordenes"] >= 3]["porcentaje"].sum()
print(f"Clientes que compran 3+ veces:      {compra_3plus:.1f}%")
```

### 3.2 Tasa de recurrencia por cohorte

```python
df_cohorte = pd.read_csv("datos_limpios/p3_cohorte_limpio.csv")

print("─── Tasa de recurrencia por cohorte de registro ───\n")
print(df_cohorte.to_string(index=False))

# ¿Las cohortes más recientes tienen menor recurrencia?
# Prueba chi-cuadrado de independencia entre cohorte y recurrencia
from scipy.stats import chi2_contingency

# Crear tabla de contingencia
tabla_cont = pd.DataFrame({
    "recurrentes": df_cohorte["clientes_recurrentes"],
    "no_recurrentes": df_cohorte["total_clientes"] - df_cohorte["clientes_recurrentes"]
}, index=df_cohorte["cohorte"])

chi2, p_val_cohorte, dof, expected = chi2_contingency(tabla_cont)
print(f"\nPrueba chi-cuadrado de independencia (cohorte vs. recurrencia):")
print(f"  χ² = {chi2:.2f}, p = {p_val_cohorte:.4f}")
if p_val_cohorte < 0.05:
    print(f"  → Las tasas de recurrencia SÍ difieren significativamente entre "
          f"cohortes. No se deben al azar.")
else:
    print(f"  → No hay evidencia suficiente para afirmar que las cohortes "
          f"tienen tasas de recurrencia distintas.")
```

### 3.3 Tiempo entre compras

```python
df_clientes = pd.read_csv("datos_limpios/p3_clientes_limpio.csv")

# Solo clientes con 2+ órdenes
recurrentes = df_clientes[df_clientes["es_recurrente"] == True].copy()

if len(recurrentes) > 0:
    print("─── Tiempo entre primera y última orden (clientes recurrentes) ───\n")
    print(recurrentes["dias_entre_primera_y_ultima"].describe())

    # Mediana de días entre primera y última orden
    mediana_dias = recurrentes["dias_entre_primera_y_ultima"].median()
    print(f"\nMediana: {mediana_dias:.0f} días ({mediana_dias/30:.1f} meses)")

    # Coeficiente de variación
    cv = recurrentes["dias_entre_primera_y_ultima"].std() / recurrentes["dias_entre_primera_y_ultima"].mean()
    print(f"Coeficiente de variación: {cv:.2f} → {'alta' if cv > 1 else 'moderada' if cv > 0.5 else 'baja'} dispersión")
```

---

## Pregunta 4: ¿Hay diferencias por canal de adquisición?

**Objetivo estadístico:** comparar las medias de gasto total, frecuencia de compra y tasa de devolución entre los cinco canales de adquisición.

### 4.1 Estadística descriptiva por canal

```python
df_canal = pd.read_csv("datos_limpios/p4_resumen_canal_limpio.csv")

print("─── Métricas por canal de adquisición ───\n")
print(df_canal.to_string(index=False))
```

### 4.2 Comparación de gasto total entre canales

Como tenemos más de dos grupos (5 canales), usamos ANOVA de una vía. Pero primero verificamos los supuestos.

```python
df_clientes_canal = pd.read_csv("datos_limpios/p4_clientes_limpio.csv")

# Filtrar solo clientes que compraron al menos una vez
con_compras = df_clientes_canal[df_clientes_canal["total_ordenes"] > 0].copy()

# Verificar tamaños de grupo
print("─── Tamaño de muestra por canal ───")
print(con_compras.groupby("canal_adquisicion").size())

# Preparar datos para ANOVA
grupos_canal_gasto = {
    canal: grupo["gasto_total"].values
    for canal, grupo in con_compras.groupby("canal_adquisicion")
}

# Verificar supuesto de normalidad (Shapiro-Wilk para cada grupo)
# Nota: con muestras grandes, ANOVA es robusto a desviaciones de normalidad
print("\n─── Prueba de normalidad (Shapiro-Wilk) por canal ───")
for canal, datos in grupos_canal_gasto.items():
    if len(datos) >= 3 and len(datos) <= 5000:  # Shapiro tiene límites
        stat, p = stats.shapiro(datos[:5000])  # Tomar muestra si es muy grande
        normal = "✓ normal" if p > 0.05 else "✗ no normal"
        print(f"  {canal}: p = {p:.4f} {normal} (n = {len(datos)})")
```

### 4.3 ANOVA de una vía (o Kruskal-Wallis si no se cumple normalidad)

```python
# ANOVA clásico
f_stat, p_anova = stats.f_oneway(*grupos_canal_gasto.values())

print(f"\n─── ANOVA: gasto total ~ canal de adquisición ───")
print(f"  F = {f_stat:.2f}, p = {p_anova:.6f}")

if p_anova < 0.05:
    print(f"  → Existen diferencias significativas en el gasto total "
          f"entre al menos dos canales de adquisición.")
else:
    print(f"  → No se detectan diferencias significativas en el gasto "
          f"total entre canales.")

# Si no se cumple normalidad, usar Kruskal-Wallis (alternativa no paramétrica)
h_stat, p_kruskal = stats.kruskal(*grupos_canal_gasto.values())
print(f"\n─── Kruskal-Wallis (no paramétrico) ───")
print(f"  H = {h_stat:.2f}, p = {p_kruskal:.6f}")
if p_kruskal < 0.05:
    print(f"  → (Confirmado con prueba no paramétrica) Hay diferencias "
          f"significativas entre canales.")
```

### 4.4 ¿Qué canales son distintos entre sí? (prueba post-hoc)

Si el ANOVA fue significativo, necesitamos identificar qué pares de canales difieren:

```python
# Prueba post-hoc: Tukey HSD
from statsmodels.stats.multicomp import pairwise_tukeyhsd

tukey = pairwise_tukeyhsd(
    con_compras["gasto_total"],
    con_compras["canal_adquisicion"],
    alpha=0.05
)
print("\n─── Tukey HSD: comparaciones por pares ───")
print(tukey)

# Identificar el canal con mayor gasto promedio (y si es significativamente mayor)
medias_gasto = con_compras.groupby("canal_adquisicion")["gasto_total"].mean().sort_values(ascending=False)
print(f"\nRanking de canales por gasto promedio:")
for canal, media in medias_gasto.items():
    print(f"  {canal}: ${media:,.2f}")
```

### 4.5 Comparación de tasa de devolución entre canales

```python
# Calcular tasa de devolución por canal
tasa_dev_canal = con_compras.groupby("canal_adquisicion").agg(
    clientes=("cliente_id", "count"),
    gasto_total=("gasto_total", "sum"),
    total_devuelto=("total_devuelto", "sum"),
).reset_index()

tasa_dev_canal["tasa_devolucion_pct"] = (
    tasa_dev_canal["total_devuelto"] / tasa_dev_canal["gasto_total"] * 100
)

print("\n─── Tasa de devolución por canal ───")
print(tasa_dev_canal[["canal_adquisicion", "clientes", "tasa_devolucion_pct"]].to_string(index=False))

# ¿Hay diferencias significativas en tasa de devolución entre canales?
grupos_dev = {
    canal: grupo["tasa_devolucion_pct"].values
    for canal, grupo in con_compras.groupby("canal_adquisicion")
}

h_dev, p_dev = stats.kruskal(*grupos_dev.values())
print(f"\nKruskal-Wallis (tasa de devolución ~ canal):")
print(f"  H = {h_dev:.2f}, p = {p_dev:.4f}")
if p_dev < 0.05:
    print("  → Hay diferencias significativas en tasa de devolución entre canales.")
else:
    print("  → No se detectan diferencias significativas en tasa de devolución.")
```

---

## Pregunta 5: ¿Qué factores están asociados con devoluciones altas?

**Objetivo estadístico:** identificar si ciertas categorías tienen más devoluciones que otras, si los motivos se distribuyen de forma no uniforme, y qué variables predicen la tasa de devolución.

### 5.1 ¿Las devoluciones dependen de la categoría?

```python
df_motivo = pd.read_csv("datos_limpios/p5_motivo_limpio.csv")

print("─── Motivo de devolución por categoría ───\n")
for categoria in df_motivo["categoria"].unique():
    print(f"\n{categoria.upper()}:")
    df_cat = df_motivo[df_motivo["categoria"] == categoria]
    for _, row in df_cat.iterrows():
        print(f"  {row['motivo']:25s}  {row['cantidad']:5d}  ({row['porcentaje']:.1f}%)")

# Prueba chi-cuadrado: ¿los motivos de devolución son independientes de la categoría?
# Reconstruir tabla de contingencia
categorias_unicas = df_motivo["categoria"].unique()
motivos_unicos = df_motivo["motivo"].unique()

tabla_chi = pd.DataFrame(index=motivos_unicos)
for cat in categorias_unicas:
    df_cat = df_motivo[df_motivo["categoria"] == cat].set_index("motivo")
    tabla_chi[cat] = df_cat["cantidad"]

chi2_motivo, p_motivo, dof_motivo, expected_motivo = chi2_contingency(tabla_chi)
print(f"\n─── Chi-cuadrado: motivo ~ categoría ───")
print(f"  χ² = {chi2_motivo:.2f}, p = {p_motivo:.6f}")
if p_motivo < 0.05:
    print(f"  → Los motivos de devolución NO son independientes de la categoría. "
          f"Hay patrones específicos por tipo de producto.")
else:
    print(f"  → Los motivos se distribuyen de forma similar en todas las categorías.")
```

### 5.2 Subcategorías con tasa de devolución anormal

```python
df_subcat = pd.read_csv("datos_limpios/p5_subcat_limpio.csv")

print("─── Top 10 subcategorías con mayor tasa de devolución ───\n")
top_dev = df_subcat.nlargest(10, "tasa_devolucion_pct")
print(top_dev[["categoria", "subcategoria", "unidades_vendidas",
               "tasa_devolucion_pct", "alerta_devolucion"]].to_string(index=False))
```

### 5.3 Modelo de regresión: ¿qué predice la tasa de devolución?

A nivel de subcategoría, queremos ver si el precio, la categoría o el volumen de unidades predicen la tasa de devolución:

```python
# Preparar datos para regresión
df_modelo = df_subcat.copy()

# Variable dependiente: tasa_devolucion_pct
# Variables independientes: categoria (dummy), unidades_vendidas, precio promedio

# Necesitamos precio promedio por subcategoría
conn = sqlite3.connect("lumina_store.db")
precio_subcat = pd.read_sql_query("""
    SELECT subcategoria, AVG(precio_venta) AS precio_promedio
    FROM productos
    WHERE activo = 1
    GROUP BY subcategoria
""", conn)
conn.close()

df_modelo = df_modelo.merge(precio_subcat, on="subcategoria", how="left")

# Variables dummy para categoría
df_modelo = pd.get_dummies(df_modelo, columns=["categoria"], drop_first=True)

# Variables independientes
X_vars = ["unidades_vendidas", "precio_promedio",
          "categoria_moda", "categoria_tecnologia"]
X = df_modelo[X_vars].copy()
X = sm.add_constant(X)
y = df_modelo["tasa_devolucion_pct"]

# Eliminar filas con NaN
mascara = X.notna().all(axis=1)
X = X[mascara]
y = y[mascara]

modelo_dev = sm.OLS(y, X).fit()
print("\n─── Regresión: tasa_devolucion ~ precio + unidades + categoría ───\n")
print(modelo_dev.summary().tables[1])

# Interpretación
for var in ["precio_promedio", "unidades_vendidas", "categoria_moda", "categoria_tecnologia"]:
    if var in modelo_dev.params.index:
        coef = modelo_dev.params[var]
        p_val = modelo_dev.pvalues[var]
        sig = "✓ significativo" if p_val < 0.05 else "✗ no significativo"
        direccion = "aumenta" if coef > 0 else "reduce"
        print(f"  {var}: por cada unidad más, la tasa de devolución {direccion} "
              f"en {abs(coef):.3f} pp ({sig}, p={p_val:.4f})")

print(f"\nR² = {modelo_dev.rsquared:.3f} — el modelo explica "
      f"{modelo_dev.rsquared*100:.1f}% de la varianza en tasa de devolución.")
```

---

## Síntesis de hallazgos

Después de correr todos los análisis, completá esta tabla con tus resultados. Es la base de la presentación ejecutiva de la sección 15.5:

| Pregunta | Técnica usada | Hallazgo principal | Respaldado por... |
|---|---|---|---|
| 1. Ingresos | Regresión lineal + descomposición | ¿Crece, se estanca o cae? ¿Hay estacionalidad? | p-valor de la pendiente, R², patrón estacional |
| 2. Categorías | Descriptiva + ANOVA de interacción | ¿Cuál categoría lidera? ¿Aporta margen? | Pendientes por categoría, márgenes, ROI |
| 3. Retención | Chi-cuadrado + descriptiva | ¿Los clientes repiten? ¿Empeora en cohortes recientes? | % de compra única, tendencia de cohortes |
| 4. Canales | ANOVA + Tukey HSD | ¿Qué canal trae mejores clientes? ¿Diferencias son reales? | F/p-valor, ranking post-hoc |
| 5. Devoluciones | Chi-cuadrado + regresión | ¿Qué productos/categorías devuelven más? ¿Por qué? | χ² motivo×cat, coeficientes de regresión |

---

## Verificación de la sección

Antes de pasar a la sección 15.5, confirmá que:

- [ ] Para cada pregunta de negocio, ejecutaste la técnica correcta según el tipo de dato y de pregunta.
- [ ] Verificaste los supuestos de cada prueba (normalidad, homocedasticidad, independencia) y usaste alternativas no paramétricas cuando correspondía.
- [ ] Interpretaste los resultados en lenguaje de negocio, no solo reportaste p-valores.
- [ ] Identificaste hallazgos accionables: cosas que la CEO o el gerente de marketing pueden hacer con esta información.
- [ ] Completaste la tabla de síntesis con tus resultados concretos.

Si todo está en orden, pasá a la [Sección 15.5: Visualización y comunicación](05-visualizacion-y-comunicacion.md).

---

> ⬅ [Anterior: 15.3 Limpieza y transformación](03-limpieza-y-transformacion-en-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.5 Visualización y comunicación](05-visualizacion-y-comunicacion.md)

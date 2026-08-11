# 0.6: 🔧 Checkpoint de salida

**Concepto:** demostrar que podés combinar pandas, matplotlib y SQL sin ayuda. Si completás estos ejercicios, estás listo para el Módulo 1.

> ⬅ [Anterior: 0.5 SQL y SQLite](05-sql-y-sqlite.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## Ejercicio 1: pandas + matplotlib

**Dataset:** usamos el dataset `tips` de seaborn (propinas en un restaurante).

### Paso 1: Generar el archivo CSV

Ejecutá esto una sola vez para crear `tips.csv`:

```python
import seaborn as sns
tips = sns.load_dataset("tips")
tips.to_csv("tips.csv", index=False)
print(f"Creado tips.csv — {len(tips)} filas, columnas: {list(tips.columns)}")
```

### Paso 2: Análisis

Creá un archivo `checkpoint_pandas.py` que:

1. Lea `tips.csv` con pandas.
2. Muestre por pantalla:
   - Primeras 5 filas con `.head()`.
   - Información de columnas con `.info()`.
   - Estadísticos descriptivos con `.describe()`.
3. Calcule e imprima:
   - La cuenta promedio (`total_bill`).
   - La propina promedio (`tip`).
   - La cuenta total por día de la semana.
4. Genere y guarde como PNG:
   - Un **histograma** de la columna `total_bill` (`tips_histograma.png`).
   - Un **gráfico de barras** con `total_bill` promedio por `day` (`tips_barras.png`).
   - Un **scatter plot** de `total_bill` vs `tip`, coloreando los puntos por `sex` (`tips_scatter.png`).

**Objetivo:** correr el script una vez y obtener las tres imágenes y los resultados por pantalla sin errores.

---

## Ejercicio 2: SQL

Creá un archivo `checkpoint_sql.py` que:

1. Se conecte a `negocio.db`.
2. Escriba y ejecute una consulta que devuelva:
   - Nombre de cada cliente.
   - Cantidad de pedidos del cliente.
   - Monto total gastado por el cliente.
   - Solo clientes con monto total > 500.
   - Ordenado de mayor a menor gasto.
3. Cargue el resultado de la consulta en un DataFrame de pandas y lo muestre.

**Resultado esperado:** 3 clientes (María Gómez: $1535, Carlos López: $1225, Ana Martínez: $1600).

---

## ¿Pasaste el checkpoint?

| Situación | Acción |
|---|---|
| Completaste ambos ejercicios sin mirar secciones anteriores | **Listo para el Módulo 1.** |
| Completaste pero consultaste secciones anteriores | **Repetí el módulo** la semana que viene, sin ayuda. |
| Te trabaste en algún punto | Volvé a la sección indicada, practicá, y repetí este checkpoint. |

No avances con dudas — cada módulo asume que dominás lo anterior.

---

## Solución de referencia

No mires esto hasta haber intentado ambos ejercicios por tu cuenta. Si ya lo hiciste y querés comparar, acá va una solución posible.

### checkpoint_pandas.py

```python
import pandas as pd
import matplotlib.pyplot as plt

# 1. Leer CSV
df = pd.read_csv("tips.csv")

# 2. Explorar
print("=== head ===")
print(df.head())
print("\n=== info ===")
df.info()
print("\n=== describe ===")
print(df.describe())

# 3. Cálculos
print(f"\nCuenta promedio: ${df['total_bill'].mean():.2f}")
print(f"Propina promedio: ${df['tip'].mean():.2f}")
print("\nCuenta total por día:")
print(df.groupby("day")["total_bill"].sum())

# 4. Gráficos
# Histograma
fig, ax = plt.subplots()
ax.hist(df["total_bill"], bins=20, color="steelblue", edgecolor="white")
ax.set_title("Distribución de la cuenta (total_bill)")
ax.set_xlabel("Cuenta ($)")
ax.set_ylabel("Frecuencia")
fig.savefig("tips_histograma.png", dpi=150, bbox_inches="tight")
plt.close()

# Barras: cuenta promedio por día
fig, ax = plt.subplots()
df.groupby("day")["total_bill"].mean().plot(kind="bar", ax=ax, color="steelblue")
ax.set_title("Cuenta promedio por día")
ax.set_xlabel("Día")
ax.set_ylabel("Cuenta promedio ($)")
fig.savefig("tips_barras.png", dpi=150, bbox_inches="tight")
plt.close()

# Scatter: total_bill vs tip
fig, ax = plt.subplots()
for sexo, color in [("Male", "steelblue"), ("Female", "coral")]:
    subset = df[df["sex"] == sexo]
    ax.scatter(subset["total_bill"], subset["tip"], alpha=0.6,
               color=color, label=sexo)
ax.set_title("Relación entre cuenta y propina")
ax.set_xlabel("Cuenta ($)")
ax.set_ylabel("Propina ($)")
ax.legend()
fig.savefig("tips_scatter.png", dpi=150, bbox_inches="tight")
plt.close()

print("\nGráficos guardados: tips_histograma.png, tips_barras.png, tips_scatter.png")
```

### checkpoint_sql.py

```python
import pandas as pd
import sqlite3

conn = sqlite3.connect("negocio.db")

df = pd.read_sql_query("""
    SELECT
        c.nombre,
        COUNT(p.id) AS cantidad_pedidos,
        SUM(p.monto) AS monto_total
    FROM clientes c
    INNER JOIN pedidos p ON c.id = p.cliente_id
    GROUP BY c.id, c.nombre
    HAVING SUM(p.monto) > 500
    ORDER BY monto_total DESC
""", conn)

print("Clientes con gasto total > $500:")
print(df)

conn.close()
```

---

⬅ [Anterior: 0.5 SQL y SQLite](05-sql-y-sqlite.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

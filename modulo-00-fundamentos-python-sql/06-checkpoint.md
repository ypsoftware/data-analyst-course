# 0.6: 🔧 Checkpoint de salida

**Concepto:** demostrar que podés combinar pandas, matplotlib y SQL sin ayuda externa. Este checkpoint evalúa exactamente lo que necesitás para encarar el Módulo 1 y todo lo que sigue.

> ⬅ [Anterior: 0.5 SQL y SQLite](05-sql-y-sqlite.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## Antes de empezar

Este checkpoint **no es un test con puntaje**. Es una verificación honesta con vos mismo: ¿podés hacer estas tareas sin mirar las secciones anteriores?

**Reglas del juego:**
- No mires las secciones 0.2 a 0.5 mientras hacés los ejercicios.
- Si necesitás consultar algo, anotalo. Esa es tu señal de que esa sección necesita refuerzo.
- Los ejercicios no tienen límite de tiempo. Concentrate en hacerlos bien.
- Al final de esta sección hay soluciones de referencia. **No las mires** hasta haber intentado ambos ejercicios por tu cuenta.

---

## Ejercicio 1: pandas + matplotlib

Vas a trabajar con el dataset `tips` incluido en seaborn. Contiene datos de propinas en un restaurante: cuenta total, propina, sexo del cliente, si fumaba, día de la semana, horario y tamaño del grupo.

### Paso 1: Generar el archivo CSV

Ejecutá esto **una sola vez**:

```python
import seaborn as sns

tips = sns.load_dataset("tips")
tips.to_csv("tips.csv", index=False)
print(f"Creado tips.csv — {len(tips)} filas, columnas: {list(tips.columns)}")
# Creado tips.csv — 244 filas, columnas: ['total_bill', 'tip', 'sex', 'smoker', 'day', 'time', 'size']
```

### Paso 2: Análisis completo

Creá un archivo `checkpoint_pandas.py` que haga lo siguiente **sin consultar las secciones anteriores**:

1. **Leer** `tips.csv` con pandas.
2. **Explorar** mostrando por pantalla:
   - Primeras 5 filas con `.head()`.
   - Información de columnas con `.info()`.
   - Estadísticos descriptivos con `.describe()`.
3. **Calcular e imprimir:**
   - La cuenta promedio (`total_bill`).
   - La propina promedio (`tip`).
   - La cuenta total vendida por día de la semana (`groupby day → sum total_bill`).
4. **Generar y guardar tres gráficos como PNG** (cada uno con título, etiquetas en los ejes y grid suave):
   - **Histograma** de `total_bill` (`tips_histograma.png`).
   - **Gráfico de barras** con el promedio de `total_bill` por `day` (`tips_barras.png`).
   - **Scatter plot** de `total_bill` vs `tip`, con puntos coloreados por `sex` (`tips_scatter.png`).

**Objetivo:** ejecutar `checkpoint_pandas.py` una vez y obtener los resultados en pantalla más los tres archivos PNG, sin errores.

---

## Ejercicio 2: SQL

Trabajá con la base `negocio.db` que creaste en la sección 0.5.

Creá un archivo `checkpoint_sql.py` que:

1. Se conecte a `negocio.db`.
2. Escriba y ejecute **una sola consulta SQL** que devuelva, para cada cliente:
   - Su nombre.
   - La cantidad de pedidos que hizo.
   - El monto total gastado.
   - Solo clientes cuyo monto total supere los $500.
   - Ordenados de mayor a menor gasto.
3. Cargue el resultado de la consulta en un DataFrame de pandas y lo muestre.

**Pistas (no mires hasta que lo intentes):**
- Vas a necesitar `JOIN` entre `clientes` y `pedidos`.
- Vas a necesitar `GROUP BY`, `COUNT()`, `SUM()` y `HAVING`.
- Vas a necesitar `ORDER BY ... DESC`.

---

## Resultado esperado

Tu `checkpoint_sql.py` debería mostrar algo muy parecido a esto:

```
          nombre  cantidad_pedidos  monto_total
0    Ana Martínez                 2       1600.0
1    María Gómez                 3       1535.0
2   Carlos López                 3       1225.0
```

Tres clientes superan los $500. Laura Díaz ($48) y Pedro Ramírez ($22) no aparecen.

---

## ¿Pasaste el checkpoint?

| Situación | Acción |
|---|---|
| **Completaste ambos ejercicios sin mirar secciones anteriores.** | Excelente. Pasá al test de autoevaluación y después al Módulo 1. |
| **Completaste pero tuviste que consultar alguna sección.** | Normal. Volvé a practicar esa sección durante la semana y repetí el checkpoint sin ayuda. |
| **Te trabaste en varios puntos.** | No pasa nada. Identificá las secciones donde te perdiste, rehacé los ejercicios de verificación de cada una (están al final de cada sección), y volvé a intentar este checkpoint. |

**Regla de oro:** no avances al Módulo 1 con dudas. El Módulo 2 asume que leés un CSV y hacés un histograma sin pensar. Si eso te lleva más de 5 minutos de prueba y error, quedate en el Módulo 0 una semana más.

---

## Soluciones de referencia

No mires esto hasta haber intentado ambos ejercicios por tu cuenta. **En serio.** Si los mirás ahora, solo estás aprendiendo a leer soluciones, no a resolver problemas. La diferencia entre un analista junior y uno senior no es cuánto saben, sino cuánto pueden resolver sin que nadie les diga cómo.

### checkpoint_pandas.py

```python
import pandas as pd
import matplotlib.pyplot as plt

# 1. Leer CSV
df = pd.read_csv("tips.csv")

# 2. Explorar
print("=== Primeras filas ===")
print(df.head())
print()

print("=== Información ===")
df.info()
print()

print("=== Estadísticos ===")
print(df.describe())
print()

# 3. Cálculos
print(f"Cuenta promedio: ${df['total_bill'].mean():.2f}")
print(f"Propina promedio: ${df['tip'].mean():.2f}")
print()

print("Cuenta total por día:")
print(df.groupby("day")["total_bill"].sum())
print()

# 4. Gráficos

# Histograma de total_bill
fig, ax = plt.subplots()
ax.hist(df["total_bill"], bins=20, color="steelblue", edgecolor="white")
ax.set_title("Distribución de la cuenta (total_bill)")
ax.set_xlabel("Cuenta ($)")
ax.set_ylabel("Frecuencia")
fig.savefig("tips_histograma.png", dpi=150, bbox_inches="tight")
plt.close()
print("Guardado: tips_histograma.png")

# Barras: promedio de total_bill por día
fig, ax = plt.subplots()
promedio_por_dia = df.groupby("day")["total_bill"].mean()
ax.bar(promedio_por_dia.index, promedio_por_dia.values, color="steelblue")
ax.set_title("Cuenta promedio por día")
ax.set_xlabel("Día")
ax.set_ylabel("Cuenta promedio ($)")
ax.grid(True, linestyle="--", alpha=0.3)
fig.savefig("tips_barras.png", dpi=150, bbox_inches="tight")
plt.close()
print("Guardado: tips_barras.png")

# Scatter: total_bill vs tip, coloreado por sex
fig, ax = plt.subplots()
for sexo, color in [("Male", "steelblue"), ("Female", "coral")]:
    subset = df[df["sex"] == sexo]
    ax.scatter(subset["total_bill"], subset["tip"],
               alpha=0.6, color=color, label=sexo)
ax.set_title("Relación entre cuenta y propina")
ax.set_xlabel("Cuenta ($)")
ax.set_ylabel("Propina ($)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.3)
fig.savefig("tips_scatter.png", dpi=150, bbox_inches="tight")
plt.close()
print("Guardado: tips_scatter.png")

print("\n¡Checkpoint pandas completado!")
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

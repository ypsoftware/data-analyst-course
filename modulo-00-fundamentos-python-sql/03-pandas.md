# 0.3: Primer contacto con pandas

**Concepto:** leer un archivo CSV, entender las dos estructuras centrales de pandas (Series y DataFrame), y explorar datos con los métodos fundamentales.

> ⬅ [Anterior: 0.2 Fundamentos de Python](02-fundamentos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.4 Matplotlib](04-matplotlib.md)

---

## Series y DataFrame

**Series:** una columna. Piensalo como una lista con índice (etiquetas en vez de posiciones numéricas). Cada valor tiene una etiqueta.

**DataFrame:** una tabla completa, como una hoja de Excel. Es una colección de Series que comparten el mismo índice.

```python
import pandas as pd

# Series: una sola columna
ventas = pd.Series([1500, 2300, 1800], index=["ene", "feb", "mar"], name="ventas")
print(ventas)
# ene    1500
# feb    2300
# mar    1800
# Name: ventas, dtype: int64

# DataFrame: varias columnas
datos = {
    "mes": ["ene", "feb", "mar"],
    "ventas": [1500, 2300, 1800],
    "gastos": [800, 900, 750]
}
df = pd.DataFrame(datos)
print(df)
#    mes  ventas  gastos
# 0  ene    1500     800
# 1  feb    2300     900
# 2  mar    1800     750
```

---

## Leer un CSV con `read_csv`

CSV significa *comma-separated values*. Es el formato más común para compartir datos tabulares. Cada línea es una fila; cada coma separa columnas.

```python
import pandas as pd

df = pd.read_csv("datos.csv")
```

**Parámetros útiles** que vas a necesitar:

| Parámetro | Cuándo usarlo | Ejemplo |
|---|---|---|
| `sep=";"` | El archivo usa punto y coma en vez de coma | `pd.read_csv("datos.csv", sep=";")` |
| `encoding="latin-1"` | Hay errores de caracteres (tildes, ñ) | `pd.read_csv("datos.csv", encoding="latin-1")` |
| `skiprows=3` | Las primeras N líneas no son datos | `pd.read_csv("datos.csv", skiprows=3)` |
| `decimal=","` | Los decimales usan coma (1,5 en vez de 1.5) | `pd.read_csv("datos.csv", decimal=",")` |

### Ejemplo

Creá un archivo `ventas.csv` con este contenido:

```csv
producto,cantidad,precio_unitario,region
laptop,5,1200,Norte
mouse,23,25,Norte
teclado,15,45,Sur
monitor,8,300,Sur
laptop,12,1150,Este
mouse,30,22,Este
```

Ahora leelo:

```python
import pandas as pd

df = pd.read_csv("ventas.csv")
print(df)
#   producto  cantidad  precio_unitario region
# 0   laptop         5             1200  Norte
# 1    mouse        23               25  Norte
# 2  teclado        15               45    Sur
# 3  monitor         8              300    Sur
# 4   laptop        12             1150   Este
# 5    mouse        30               22   Este
```

---

## Explorar con `.head()`, `.info()`, `.describe()`

Estas tres funciones son tu primer paso **siempre** que cargás datos nuevos. Cada una responde una pregunta distinta:

```python
df.head()        # ¿Cómo se ven las primeras filas?
df.info()        # ¿Qué columnas hay? ¿De qué tipo? ¿Hay nulos?
df.describe()    # ¿Cómo se distribuyen los valores numéricos?
```

### Detalle de cada una

```python
df.head()       # primeras 5 filas
df.head(10)     # primeras 10 filas (pasás el número que quieras)
df.tail(3)      # últimas 3 filas
df.sample(4)    # 4 filas aleatorias (útil para datasets grandes)
```

```python
# .info() muestra:
# - Cuántas filas y columnas hay
# - Nombre de cada columna
# - Cuántos valores no-nulos tiene cada columna
# - El tipo de dato (int64, float64, object=texto)
# - Uso de memoria
df.info()
```

```python
# .describe() muestra estadísticos de las columnas numéricas:
# count, mean, std, min, 25%, 50% (mediana), 75%, max
df.describe()
```

### Ejemplo

```python
import pandas as pd

df = pd.read_csv("ventas.csv")

print("=== Primeras filas ===")
print(df.head(3))

print("\n=== Información ===")
df.info()

print("\n=== Estadísticos ===")
print(df.describe())
```

Salida típica:

```
=== Primeras filas ===
  producto  cantidad  precio_unitario region
0   laptop         5             1200  Norte
1    mouse        23               25  Norte
2  teclado        15               45    Sur

=== Información ===
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 6 entries, 0 to 5
Data columns (total 4 columns):
 #   Column           Non-Null Count  Dtype
---  ------           --------------  -----
 0   producto         6 non-null      object
 1   cantidad         6 non-null      int64
 2   precio_unitario  6 non-null      int64
 3   region           6 non-null      object

=== Estadísticos ===
        cantidad  precio_unitario
count   6.000000          6.000000
mean   15.500000        457.000000
std     9.565563        552.743719
min     5.000000         22.000000
25%     9.000000         26.500000
50%    13.500000        172.500000
75%    21.000000       1062.500000
max    30.000000       1200.000000
```

Fijate que `describe()` solo incluye las columnas numéricas (`cantidad`, `precio_unitario`). Las columnas de texto (`producto`, `region`) no aparecen.

---

## Seleccionar columnas y filas

### Seleccionar columnas

```python
# Una columna → devuelve una Series
df["producto"]

# Varias columnas → devuelve un DataFrame (nota los dobles corchetes)
df[["producto", "cantidad"]]
```

### Seleccionar filas por posición: `.iloc[]`

```python
df.iloc[0]          # primera fila (índice 0)
df.iloc[1:4]        # filas 1, 2, 3 (el 4 es exclusivo)
df.iloc[-3:]        # últimas 3 filas
df.iloc[2, 0]       # fila 2, columna 0 → "teclado"
```

### Seleccionar filas por etiqueta: `.loc[]`

```python
df.loc[0]                     # fila con etiqueta de índice 0
df.loc[0, "producto"]         # fila 0, columna "producto"
df.loc[1:3, ["producto", "region"]]  # filas 1 a 3, columnas específicas
```

### Diferencia entre `.iloc[]` y `.loc[]`

```python
# Al inicio, el índice es 0, 1, 2... y coinciden:
df.iloc[2] == df.loc[2]   # ambos devuelven "teclado"

# Pero si cambiás el índice:
df2 = df.set_index("producto")
print(df2)
#           cantidad  precio_unitario region
# producto
# laptop           5             1200  Norte
# mouse           23               25  Norte
# teclado         15               45    Sur
# monitor          8              300    Sur
# laptop          12             1150   Este
# mouse           30               22   Este

df2.iloc[2]   # tercera fila → teclado (por posición)
df2.loc["teclado"]   # fila con etiqueta "teclado" (por índice)
```

> `.iloc[]` = *integer location* (posición numérica). `.loc[]` = *location* (etiqueta del índice). Cuando cambiás el índice, la diferencia se vuelve crítica.

### Filtrar filas por condición (filtrado booleano)

Esta es la forma más común de filtrar datos. Funciona así: generás una Series de `True`/`False` y pandas devuelve solo las filas donde es `True`.

```python
# Filtrar por una condición
df[df["cantidad"] > 10]

# Filtrar por texto
df[df["region"] == "Sur"]

# Combinar condiciones con & (AND) y | (OR)
# IMPORTANTE: cada condición va entre paréntesis
df[(df["cantidad"] > 10) & (df["region"] == "Norte")]   # AND
df[(df["cantidad"] < 8) | (df["region"] == "Este")]     # OR
```

> En pandas usás `&` y `|`, no `and` y `or`. Y cada condición debe ir entre paréntesis. Si escribís `df[df["cantidad"] > 10 and df["region"] == "Norte"]` da error.

### Crear columnas nuevas

```python
df["venta_total"] = df["cantidad"] * df["precio_unitario"]
print(df[["producto", "cantidad", "precio_unitario", "venta_total"]])
```

### Ejemplo completo

```python
import pandas as pd

df = pd.read_csv("ventas.csv")

# 1. Crear columna calculada
df["venta_total"] = df["cantidad"] * df["precio_unitario"]

# 2. Filtrar ventas grandes en la región Norte
grandes_norte = df[(df["venta_total"] > 1000) & (df["region"] == "Norte")]
print("Ventas grandes en el Norte:")
print(grandes_norte[["producto", "venta_total"]])
print()

# 3. Calcular total de ventas por región
for region in df["region"].unique():
    ventas_region = df[df["region"] == region]["venta_total"].sum()
    print(f"Región {region}: ${ventas_region}")
# Ventas grandes en el Norte:
#   producto  venta_total
# 0   laptop         6000
#
# Región Norte: $6575
# Región Sur: $3075
# Región Este: $14460
```

---

## Verificación

Creá un archivo `prueba_pandas.py` que:

1. Lea el archivo `ventas.csv` que creaste arriba.
2. Muestre `.info()` y `.describe()`.
3. Cree la columna `venta_total` (cantidad × precio_unitario).
4. Filtre las filas donde `region == "Sur"` y las muestre.
5. Agrupe por región y muestre la suma de `venta_total` por región.

Si corre sin errores, **pasá a la sección 0.4**.

---

⬅ [Anterior: 0.2 Fundamentos de Python](02-fundamentos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.4 Matplotlib](04-matplotlib.md)

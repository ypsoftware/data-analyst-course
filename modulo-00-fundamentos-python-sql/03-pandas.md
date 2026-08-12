# 0.3: Primer contacto con pandas

**Concepto:** leer archivos CSV, entender las dos estructuras centrales de pandas (Series y DataFrame), y explorar datos con los métodos fundamentales que vas a usar todos los días como analista.

> ⬅ [Anterior: 0.2 Fundamentos de Python](02-fundamentos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.4 Matplotlib](04-matplotlib.md)

---

## ¿Qué es pandas y por qué existe?

pandas es la biblioteca más importante del ecosistema de datos en Python. Fue creada por Wes McKinney en 2008 mientras trabajaba en una firma de inversiones. Su problema era simple: necesitaba manipular tablas de datos financieros y las herramientas que existían (Excel, SQL, R) no se integraban bien con Python. Así que construyó la suya.

El nombre viene de *panel data* (datos de panel), un término de econometría para datasets que observan múltiples entidades a lo largo del tiempo. Hoy pandas es mucho más que eso: lee, limpia, transforma, agrupa, une y analiza cualquier tipo de dato tabular.

pandas está construida sobre **NumPy**, la biblioteca de computación numérica de Python. Esto significa que las operaciones de pandas son rápidas (ejecutadas en C por debajo) y se integran naturalmente con todo el ecosistema científico de Python: scipy para estadística, matplotlib y seaborn para visualización, scikit-learn para machine learning.

---

## Las dos estructuras centrales: Series y DataFrame

Todo en pandas gira alrededor de dos objetos. Entenderlos bien te ahorra horas de frustración.

### Series: una columna

Una **Series** es un arreglo unidimensional con etiquetas. Pensalo como una lista donde cada valor tiene un nombre (el índice) además de una posición numérica.

```python
import pandas as pd

ventas = pd.Series([1500, 2300, 1800],
                    index=["ene", "feb", "mar"],
                    name="ventas")
print(ventas)
# ene    1500
# feb    2300
# mar    1800
# Name: ventas, dtype: int64
```

Cada valor (`1500`, `2300`, `1800`) tiene una etiqueta de índice (`ene`, `feb`, `mar`). Podés acceder por posición o por etiqueta. La `Series` también tiene un `dtype` (data type) que indica el tipo de todos sus valores: `int64`, `float64`, `object` (texto), `bool`, etc.

### DataFrame: una tabla completa

Un **DataFrame** es una colección de Series que comparten el mismo índice. Es el equivalente a una hoja de Excel o una tabla SQL: filas, columnas, y etiquetas en ambos ejes.

```python
datos = {
    "mes":     ["ene",   "feb",   "mar"],
    "ventas":  [1500,    2300,    1800],
    "gastos":  [800,     900,     750]
}
df = pd.DataFrame(datos)
print(df)
#    mes  ventas  gastos
# 0  ene    1500     800
# 1  feb    2300     900
# 2  mar    1800     750
```

Cada columna del diccionario se convierte en una columna del DataFrame. El índice por defecto es `0, 1, 2, ...` — pandas lo crea automáticamente. Cada columna es internamente una `Series`.

```python
# Acceder a una columna devuelve una Series
print(type(df["ventas"]))      # <class 'pandas.core.series.Series'>
print(df["ventas"])
# 0    1500
# 1    2300
# 2    1800
# Name: ventas, dtype: int64
```

**Pensalo así:** si un DataFrame es una tabla de Excel, cada columna es una Series. El índice de la Series es el número de fila. Cuando seleccionás una columna, obtenés una Series. Cuando seleccionás varias columnas, obtenés un DataFrame más chico.

### Crear un DataFrame vacío y agregar columnas

```python
df = pd.DataFrame()
df["producto"] = ["laptop", "mouse", "teclado"]
df["precio"] = [1200, 25, 45]
print(df)
#   producto  precio
# 0   laptop    1200
# 1    mouse      25
# 2  teclado      45
```

### Ejemplo: crear una Series y un DataFrame desde cero

```python
import pandas as pd

# Series: precios de productos
precios = pd.Series(
    [1200, 25, 45, 300],
    index=["laptop", "mouse", "teclado", "monitor"],
    name="precio"
)
print(precios)
print()

# DataFrame: inventario combinando dos Series
stock = pd.Series([5, 30, 15, 8], index=["laptop", "mouse", "teclado", "monitor"], name="stock")

inventario = pd.DataFrame({"precio": precios, "stock": stock})
inventario["valor_total"] = inventario["precio"] * inventario["stock"]
print(inventario)

#          precio  stock  valor_total
# laptop     1200      5         6000
# mouse        25     30          750
# teclado      45     15          675
# monitor     300      8         2400
```

---

## Leer un CSV con `read_csv`

CSV significa *comma-separated values* (valores separados por comas). Es el formato más común para intercambiar datos tabulares: cada línea es una fila, y dentro de cada línea, las comas separan las columnas.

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

Leerlo es una línea:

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

### Parámetros clave de `read_csv`

El mundo real no te da CSVs perfectos. Estos son los parámetros que te van a salvar:

| Parámetro | Cuándo usarlo | Ejemplo |
|---|---|---|
| `sep=";"` | El archivo usa punto y coma en vez de coma | `pd.read_csv("datos.csv", sep=";")` |
| `encoding="latin-1"` | Hay errores con tildes o ñ (UnicodeDecodeError) | `pd.read_csv("datos.csv", encoding="latin-1")` |
| `encoding="utf-8"` | El archivo viene con caracteres especiales (por defecto) | Rara vez necesitás especificarlo |
| `skiprows=3` | Las primeras N líneas son metadata, no datos | `pd.read_csv("datos.csv", skiprows=3)` |
| `decimal=","` | Los decimales usan coma (estilo europeo: 1,5 en vez de 1.5) | `pd.read_csv("datos.csv", decimal=",")` |
| `header=None` | El archivo no tiene fila de encabezados | `pd.read_csv("datos.csv", header=None)` |
| `names=["a","b","c"]` | Querés poner nombres de columna manualmente | `pd.read_csv("datos.csv", names=["producto", "venta"])` |
| `usecols=["col1","col3"]` | Solo te interesan algunas columnas (archivos gigantes) | `pd.read_csv("datos.csv", usecols=["producto", "precio"])` |
| `nrows=100` | Solo leer las primeras N filas (explorar archivos enormes) | `pd.read_csv("gigante.csv", nrows=100)` |

### Ejemplo: archivo problemático

```python
# Un CSV que usa punto y coma, tiene encabezados en español con tildes,
# decimales con coma, y dos líneas de metadata al principio.
df = pd.read_csv(
    "datos_europeos.csv",
    sep=";",
    encoding="latin-1",
    decimal=",",
    skiprows=2
)
```

> **Tip:** si `read_csv` falla con un error críptico, abrí el archivo con un editor de texto y mirá las primeras 5 líneas. Ahí vas a ver si usa coma o punto y coma, si tiene tildes rotas, o si hay filas de metadata que sobran.

---

## Explorar los datos: `.head()`, `.info()`, `.describe()`

Cada vez que cargás un dataset nuevo, tu primer paso debería ser ejecutar estas tres funciones — en ese orden. No son opcionales: son tu primer contacto con los datos y te dicen si el archivo se leyó bien, si hay valores faltantes, y cómo se distribuyen los números.

### `.head()` — ¿cómo se ven los datos?

```python
df.head()        # primeras 5 filas
df.head(10)      # primeras 10 filas
df.tail(3)       # últimas 3 filas
df.sample(4)     # 4 filas aleatorias (muy útil para datasets grandes)
```

`.head()` responde: "¿el archivo se leyó correctamente?" Si ves columnas sin nombre, filas corridas, o símbolos raros, algo falló en `read_csv`. Arreglalo antes de seguir.

### `.info()` — ¿qué columnas hay y de qué tipo?

```python
df.info()
```

`.info()` te dice:
- Cuántas entradas (filas) y columnas tiene el DataFrame.
- El nombre y tipo de cada columna: `int64` (entero), `float64` (decimal), `object` (texto), `datetime64` (fecha), `bool`.
- Cuántos valores no nulos tiene cada columna. Si una columna debería tener 1000 valores y ves 850, tenés 150 nulos — eso es una bandera roja.
- El uso de memoria del DataFrame.

### `.describe()` — ¿cómo se distribuyen los valores numéricos?

```python
df.describe()
```

`.describe()` calcula estadísticos descriptivos para cada columna numérica:

| Estadístico | Qué te dice |
|---|---|
| `count` | Cuántos valores no nulos hay |
| `mean` | Promedio |
| `std` | Desviación estándar (qué tan dispersos están los datos) |
| `min` | Valor mínimo |
| `25%` | Primer cuartil (25% de los datos son menores que este valor) |
| `50%` | Mediana (el valor del medio) |
| `75%` | Tercer cuartil (75% de los datos son menores que este valor) |
| `max` | Valor máximo |

> Las columnas de texto no aparecen en `.describe()` porque no tiene sentido calcularles media o cuartiles. Para ver las categorías de una columna de texto, usá `df["region"].value_counts()`.

### Ejemplo: exploración completa

```python
import pandas as pd

df = pd.read_csv("ventas.csv")

print("=== Primeras 3 filas ===")
print(df.head(3))
print()

print("=== Información de columnas ===")
df.info()
print()

print("=== Estadísticos descriptivos ===")
print(df.describe())
print()

print("=== Regiones ===")
print(df["region"].value_counts())
```

Salida típica:

```
=== Primeras 3 filas ===
  producto  cantidad  precio_unitario region
0   laptop         5             1200  Norte
1    mouse        23               25  Norte
2  teclado        15               45    Sur

=== Información de columnas ===
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 6 entries, 0 to 5
Data columns (total 4 columns):
 #   Column           Non-Null Count  Dtype
---  ------           --------------  -----
 0   producto         6 non-null      object
 1   cantidad         6 non-null      int64
 2   precio_unitario  6 non-null      int64
 3   region           6 non-null      object

=== Estadísticos descriptivos ===
        cantidad  precio_unitario
count   6.000000          6.000000
mean   15.500000        457.000000
std     9.565563        552.743719
min     5.000000         22.000000
25%     9.000000         26.500000
50%    13.500000        172.500000
75%    21.000000       1062.500000
max    30.000000       1200.000000

=== Regiones ===
region
Norte    2
Sur      2
Este     2
Name: count, dtype: int64
```

**¿Qué aprendimos de esta exploración?**
- El archivo tiene 6 filas y 4 columnas. Sin nulos — buena señal.
- `cantidad` va de 5 a 30, con promedio 15.5.
- `precio_unitario` va de 22 a 1200. La media (457) está muy por encima de la mediana (172.5). Esto sugiere una distribución asimétrica con valores altos que empujan la media hacia arriba (más sobre esto en el Módulo 2).
- Hay 3 regiones con 2 ventas cada una.

### Otros atributos útiles

```python
df.shape        # (6, 4) → tupla (filas, columnas)
df.columns      # Index(['producto', 'cantidad', 'precio_unitario', 'region'], dtype='object')
df.dtypes       # tipo de cada columna
df.index        # RangeIndex(start=0, stop=6, step=1)
len(df)         # 6 → cantidad de filas (atajo para df.shape[0])
```

---

## Seleccionar columnas

Hay dos formas principales, y la diferencia entre ellas es importante:

```python
# Una columna → devuelve una Series
df["producto"]

# Varias columnas → devuelve un DataFrame
# Notá los DOBLES corchetes: una lista de nombres de columna
df[["producto", "cantidad"]]
```

**¿Por qué dobles corchetes?** Porque `df[algo]` interpreta `algo` así:
- Si `algo` es un string (`"producto"`), devuelve una *Series* (una columna).
- Si `algo` es una lista de strings (`["producto", "cantidad"]`), devuelve un *DataFrame* con esas columnas.

Es sutil pero importa: muchas operaciones funcionan distinto sobre Series que sobre DataFrames.

```python
columna = df["producto"]        # Series — una dimensión
print(type(columna))            # <class 'pandas.core.series.Series'>

subconjunto = df[["producto"]]  # DataFrame con una sola columna
print(type(subconjunto))        # <class 'pandas.core.frame.DataFrame'>
```

---

## Seleccionar filas: `.iloc[]` vs `.loc[]`

Este es uno de los conceptos que más confunde al principio. Tomate el tiempo de entenderlo bien: lo vas a usar todos los días.

Hay dos formas de seleccionar filas en pandas, y la diferencia es **qué significa el identificador que usás para ubicar la fila**.

### `.iloc[]` — por posición numérica

`.iloc[]` (integer location) selecciona filas y columnas por su **posición numérica**, empezando desde 0. Es como los índices de una lista de Python.

```python
df.iloc[0]            # primera fila (posición 0)
df.iloc[1:4]          # filas en posición 1, 2, 3 (4 es exclusivo, como en los slices)
df.iloc[-3:]          # últimas 3 filas
df.iloc[2, 0]         # fila en posición 2, columna en posición 0 → "teclado"
df.iloc[0:3, 1:3]     # primeras 3 filas, columnas 1 y 2
```

### `.loc[]` — por etiqueta del índice

`.loc[]` (location) selecciona filas y columnas por la **etiqueta** del índice. Al principio, el índice por defecto es 0, 1, 2, ..., así que `iloc` y `loc` parecen funcionar igual.

```python
df.loc[0]                       # fila con etiqueta de índice 0
df.loc[0:2]                     # filas con etiquetas 0, 1, 2 (el final es INCLUSIVO en .loc)
df.loc[0, "producto"]           # fila 0, columna "producto"
df.loc[1:3, ["producto", "region"]]  # filas 1 a 3, columnas específicas
```

> **Diferencia clave con slices:** en `.iloc[]`, `[1:4]` es exclusivo (devuelve posiciones 1,2,3). En `.loc[]`, `[1:4]` es **inclusivo** (devuelve etiquetas 1,2,3,4). Esto desconcierta a todos al principio.

### La diferencia se vuelve crítica cuando cambiás el índice

```python
# Por defecto: índice numérico 0, 1, 2...
# En este caso iloc y loc devuelven lo mismo.

# Pero mirá qué pasa cuando cambiás el índice:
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

# Ahora:
df2.iloc[2]              # TERCERA FILA por posición → teclado
df2.loc["teclado"]       # fila con ETIQUETA "teclado" → teclado

df2.loc["laptop"]        # TODAS las filas con etiqueta "laptop" (hay dos)
```

Cuando el índice tiene strings como etiquetas, `.iloc[]` sigue funcionando por posición, pero `.loc[]` ahora espera strings.

**Regla mnemotécnica:**
- `.iloc[]` → la **i** es de **índice numérico** (integer). Pensá en "i = posición".
- `.loc[]` → busca por el **nombre** de la etiqueta. Pensá en "loc = label".

---

## Filtrar filas con condiciones (filtrado booleano)

Esta es la forma más común de filtrar datos. La lógica es:

1. Escribís una condición sobre una columna.
2. pandas evalúa esa condición para cada fila y produce una Series de `True`/`False`.
3. Usás esa Series como filtro: el DataFrame devuelve solo las filas donde hay `True`.

```python
# Paso a paso
condicion = df["cantidad"] > 10
print(condicion)
# 0    False
# 1     True
# 2     True
# 3    False
# 4     True
# 5     True
# Name: cantidad, dtype: bool

# Usar la condición para filtrar
df_filtrado = df[df["cantidad"] > 10]
print(df_filtrado)
#   producto  cantidad  precio_unitario region
# 1    mouse        23               25  Norte
# 2  teclado        15               45    Sur
# 4   laptop        12             1150   Este
# 5    mouse        30               22   Este
```

### Condiciones comunes

```python
# Comparación numérica
df[df["cantidad"] > 10]

# Igualdad (un solo = es asignación; == es comparación)
df[df["region"] == "Sur"]

# Distinto de
df[df["region"] != "Norte"]

# Rango con between()
df[df["precio_unitario"].between(100, 1000)]

# Valores en una lista con isin()
df[df["producto"].isin(["laptop", "monitor"])]

# Texto que contiene un patrón con str.contains()
df[df["producto"].str.contains("lap")]      # laptop

# Valores nulos / no nulos
df[df["region"].isna()]                      # filas donde región es NaN
df[df["region"].notna()]                     # filas donde región NO es NaN
```

### Combinar condiciones con `&` (AND) y `|` (OR)

```python
# AND: ambas condiciones deben cumplirse
df[(df["cantidad"] > 10) & (df["region"] == "Norte")]

# OR: al menos una condición debe cumplirse
df[(df["cantidad"] < 8) | (df["region"] == "Este")]

# NOT: negar una condición
df[~(df["region"] == "Sur")]    # regiones que NO son Sur
```

**Tres reglas que siempre se cumplen:**

1. Usá `&` y `|`, **no** `and` y `or`. Python estándar usa `and`/`or`, pero pandas necesita `&`/`|` porque trabaja con arreglos de booleanos.
2. Cada condición va **entre paréntesis**. Sin paréntesis, el orden de evaluación es impredecible.
3. `df[df["cantidad"] > 10 and df["region"] == "Norte"]` da **error**. No lo hagas.

### Ejemplo: filtro combinado

```python
# Ventas de laptops o monitores en el Norte o Sur, con cantidad mayor a 5
filtro = df[
    (df["producto"].isin(["laptop", "monitor"])) &
    (df["region"].isin(["Norte", "Sur"])) &
    (df["cantidad"] > 5)
]
print(filtro)
#   producto  cantidad  precio_unitario region
# 3  monitor         8              300    Sur
```

---

## Crear columnas nuevas

Crear una columna nueva es tan simple como asignarle un valor a `df["nombre_nuevo"]`. Lo más común es calcularla a partir de columnas existentes:

```python
df["venta_total"] = df["cantidad"] * df["precio_unitario"]
```

Las operaciones entre columnas son **vectorizadas**: pandas aplica la multiplicación fila por fila automáticamente. No necesitás un `for`.

```python
# Varios ejemplos en una sola línea
df["precio_con_iva"] = df["precio_unitario"] * 1.10
df["es_venta_grande"] = df["venta_total"] > 3000    # columna booleana
df["region_mayuscula"] = df["region"].str.upper()   # transformar texto

print(df[["producto", "venta_total", "precio_con_iva", "es_venta_grande"]])
#   producto  venta_total  precio_con_iva  es_venta_grande
# 0   laptop         6000          1320.0             True
# 1    mouse          575            27.5            False
# 2  teclado          675            49.5            False
# 3  monitor         2400           330.0            False
# 4   laptop        13800          1265.0             True
# 5    mouse          660            24.2            False
```

---

## Agrupar y resumir con `groupby()`

El patrón *split-apply-combine* (dividir-aplicar-combinar) es una de las operaciones más poderosas de pandas:

1. **Split:** dividir los datos en grupos según los valores de una columna.
2. **Apply:** aplicar una función (suma, promedio, conteo) a cada grupo.
3. **Combine:** juntar los resultados en una nueva tabla.

```mermaid
flowchart LR
    A["🔵 DataFrame original<br/>región: N, S, E, N, S...<br/>ventas: 100, 200, 150..."] --> B["🔪 SPLIT<br/>dividir por región"]
    B --> C1["Norte"]
    B --> C2["Sur"]
    B --> C3["Este"]
    C1 --> D1["APPLY<br/>sum( )"]
    C2 --> D2["APPLY<br/>sum( )"]
    C3 --> D3["APPLY<br/>sum( )"]
    D1 --> E["🔷 COMBINE<br/>Norte: 450<br/>Sur: 380<br/>Este: 520"]
    D2 --> E
    D3 --> E
```

```python
# Agrupar por región y sumar las ventas
df.groupby("region")["venta_total"].sum()
# region
# Este     14460
# Norte     6575
# Sur       3075
# Name: venta_total, dtype: int64

# Agrupar por región y producto
df.groupby(["region", "producto"])["cantidad"].sum()
# region  producto
# Este    laptop      12
#         mouse       30
# Norte   laptop       5
#         mouse       23
# Sur     monitor      8
#         teclado     15
```

### Múltiples agregaciones en una sola operación

```python
resumen = df.groupby("region").agg(
    venta_total=("venta_total", "sum"),
    venta_promedio=("venta_total", "mean"),
    cantidad_pedidos=("venta_total", "count"),
    producto_mas_caro=("precio_unitario", "max")
)
print(resumen)
#         venta_total  venta_promedio  cantidad_pedidos  producto_mas_caro
# region
# Este          14460          7230.0                  2               1150
# Norte          6575          3287.5                  2               1200
# Sur            3075          1537.5                  2                300
```

### Ejemplo completo: análisis de ventas con groupby

```python
import pandas as pd

df = pd.read_csv("ventas.csv")
df["venta_total"] = df["cantidad"] * df["precio_unitario"]

# 1. Total vendido por producto
print("=== Ventas totales por producto ===")
print(df.groupby("producto")["venta_total"].sum().sort_values(ascending=False))
print()

# 2. Ticket promedio por región
print("=== Ticket promedio por región ===")
print(df.groupby("region")["venta_total"].mean())
print()

# 3. Producto más vendido en cada región (en unidades)
print("=== Unidades vendidas por región y producto ===")
print(df.groupby(["region", "producto"])["cantidad"].sum())

# === Ventas totales por producto ===
# producto
# laptop     19800
# mouse       1235
# monitor     2400
# teclado      675
# Name: venta_total, dtype: int64
#
# === Ticket promedio por región ===
# region
# Este     7230.000000
# Norte    3287.500000
# Sur      1537.500000
# Name: venta_total, dtype: float64
```

---

## Ordenar datos con `sort_values()`

```python
# Ordenar por una columna
df_ordenado = df.sort_values("venta_total", ascending=False)

# Ordenar por varias columnas (primero región, luego venta descendente)
df_ordenado = df.sort_values(["region", "venta_total"], ascending=[True, False])
```

---

## Ejemplo completo: de CSV a análisis

Juntemos todo lo que vimos en un script completo de análisis:

```python
import pandas as pd

# 1. Cargar datos
df = pd.read_csv("ventas.csv")

# 2. Explorar
print("Dimensiones:", df.shape)
print("\nColumnas:", list(df.columns))
print("\nTipos:\n", df.dtypes)

# 3. Crear columna calculada
df["venta_total"] = df["cantidad"] * df["precio_unitario"]

# 4. Filtrar: solo ventas grandes (> $1000)
grandes = df[df["venta_total"] > 1000]
print(f"\nVentas mayores a $1000: {len(grandes)} de {len(df)}")
print(grandes[["producto", "region", "venta_total"]])

# 5. Agrupar y resumir
print("\n--- Resumen por región ---")
for region in df["region"].unique():
    datos_region = df[df["region"] == region]
    print(f"{region}: {len(datos_region)} ventas, total ${datos_region['venta_total'].sum():.0f}")

# 6. Identificar el producto estrella
producto_top = df.groupby("producto")["venta_total"].sum().idxmax()
venta_top = df.groupby("producto")["venta_total"].sum().max()
print(f"\nProducto estrella: {producto_top} (${venta_top:.0f} total)")
```

---

## Verificación

Creá un archivo `prueba_pandas.py` que:

1. Lea el archivo `ventas.csv`.
2. Muestre `.head()`, `.info()` y `.describe()`.
3. Cree la columna `venta_total = cantidad * precio_unitario`.
4. Filtre las filas donde `region == "Sur"` y las muestre.
5. Filtre las filas donde `cantidad > 10` **y** `precio_unitario < 100`, mostrando solo las columnas `producto` y `region`.
6. Agrupe por `region` y muestre la suma y el promedio de `venta_total`.
7. Ordene el DataFrame por `venta_total` de mayor a menor y muestre las 3 filas superiores.

Si corre sin errores y los resultados tienen sentido, **pasá a la sección 0.4**.

---

⬅ [Anterior: 0.2 Fundamentos de Python](02-fundamentos-python.md) &nbsp; | &nbsp; ▶ [Siguiente: 0.4 Matplotlib](04-matplotlib.md)

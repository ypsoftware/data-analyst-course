# 9.1: Exploración y limpieza de series temporales

Imaginate esto: sos analista en una concesionaria de autos. Tu gerente te pide que pronostiques cuántos autos se van a vender en los próximos seis meses para planificar el inventario. Te entregan un archivo con las ventas mensuales desde enero de 1960 hasta diciembre de 1968 — casi una década de datos. Abrís el archivo y... las fechas están guardadas como texto, la última fila es una nota al pie que no debería estar ahí, y hay meses donde las ventas caen a cero sin explicación.

Antes de correr un solo modelo, tenés que **explorar y limpiar la serie**. Este paso no es glamoroso, pero es el 70% del trabajo de un analista con series temporales. Si tus datos están sucios, ningún pronóstico — por más elegante que sea el modelo — va a valer nada.

En esta sección vas a aprender cómo preparar una serie temporal para poder analizarla. Es la base sobre la que se construye todo lo demás del módulo.

> ▶ [Siguiente: 9.2 Descomposición de series temporales](02-descomposicion-de-series-temporales.md)

---

## ¿Qué hace que una serie temporal sea distinta?

En módulos anteriores trabajaste con datos donde cada fila era una observación independiente de las demás. La altura de Juan no depende de la altura de María; la nota del examen de un alumno no influye en la nota del siguiente.

**En una serie temporal, el orden sí importa.** La venta de este mes depende — aunque sea parcialmente — de lo que pasó el mes anterior. Las observaciones no son independientes: están **autocorrelacionadas**. El valor de hoy es informativo sobre el valor de mañana.

Una serie temporal tiene tres características que la distinguen de cualquier otro conjunto de datos:

1. **Tiene un índice de tiempo.** Cada observación está anclada a un momento específico: un día, una hora, un mes. El índice de tiempo le da estructura a la serie.
2. **El orden de las filas es significativo.** No podés mezclar las filas como si fueran barajas. Si reordenás aleatoriamente una serie temporal, destruís toda la información que contiene.
3. **La frecuencia es regular.** Las observaciones suelen estar espaciadas de manera uniforme: cada día, cada mes, cada trimestre. Una serie con frecuencia irregular es un dolor de cabeza (y un tema que no cubrimos en este curso).

Sigamos con el ejemplo de la concesionaria. Tenemos 108 meses de ventas. Veamos qué hay que hacer antes de poder usarlas.

---

## Cargar una serie temporal e inspeccionarla

Cuando cargás datos con pandas, lo primero es asegurarte de que las fechas se interpreten como fechas y no como texto. Parece obvio, pero es la causa número uno de dolores de cabeza con series temporales.

**Ejemplo.** Supongamos que tu archivo viene así:

```
month,sales
1960-01,6550
1960-02,8728
1960-03,12026
...
1968-12,22701
```

Si lo cargás sin más:

```python
import pandas as pd
df = pd.read_csv("ventas_autos.csv")
```

La columna `month` es texto (`object`), no una fecha. Si intentás graficar ventas contra mes, pandas no va a entender que es una serie temporal y los resultados van a ser impredecibles.

La solución es decirle a pandas quién es la columna de fecha y que la convierta:

```python
df = pd.read_csv("ventas_autos.csv", parse_dates=["month"], index_col="month")
```

Con `parse_dates=["month"]`, pandas convierte el texto "1960-01" en un objeto `Timestamp`. Con `index_col="month"`, usamos esa columna como índice del DataFrame en lugar de un índice numérico genérico.

Ahora `df.index` devuelve un `DatetimeIndex`:

```
DatetimeIndex(['1960-01-01', '1960-02-01', '1960-03-01', ...
              '1968-12-01'],
              dtype='datetime64[ns]', name='month', freq=None)
```

Fijate que `freq=None`. Más adelante vamos a ver por qué conviene que diga `freq='MS'` (month start). Por ahora, con que el tipo de dato sea `datetime64` ya ganamos mucho.

---

## Las tres preguntas de exploración inicial

Una vez que la serie está cargada con el índice correcto, hay tres preguntas que tenés que hacer sí o sí antes de seguir:

### 1. ¿Cuántas observaciones tengo y cada cuánto tiempo?

```python
print(f"Primera fecha: {df.index.min()}")
print(f"Última fecha:  {df.index.max()}")
print(f"Total de registros: {len(df)}")
```

Si tus datos van de enero 1960 a diciembre 1968, esperás 108 registros (9 años × 12 meses). Si tenés 112 o 104, hay algo raro: o sobran filas o faltan meses.

**La frecuencia es importante de verificar.** Si esperás datos mensuales pero hay meses duplicados o meses que faltan, todo lo que hagas después — descomposición, pronóstico — va a estar mal. Las bibliotecas de series temporales asumen que la frecuencia es regular, y si no lo es, pueden producir resultados silenciosamente incorrectos.

Para detectar meses faltantes:

```python
# Crear un rango completo de meses esperados
rango_esperado = pd.date_range(start=df.index.min(), end=df.index.max(), freq='MS')
faltantes = rango_esperado.difference(df.index)
print(f"Meses faltantes: {len(faltantes)}")
```

### 2. ¿Hay valores atípicos que no tengan sentido de negocio?

En una serie de ventas de autos, los valores atípicos pueden ser:
- **Cero ventas en un mes normal:** si una concesionaria vendió cero autos en marzo, probablemente hay un dato faltante o un error de registro.
- **Un pico de ventas imposible:** si la concesionaria vende ~10,000 autos por mes y de golpe un mes registra 100,000, alguien se equivocó al cargar el dato.
- **Valores negativos:** no se pueden vender autos negativos.

**Ojo con eliminar valores atípicos reales.** Que un valor sea extremo no significa que sea erróneo. Diciembre puede tener el doble de ventas que enero por las promociones navideñas, y eso es información valiosa. El criterio para decidir si un valor atípico se elimina o se conserva es: **¿tiene sentido de negocio?** Si la respuesta es sí, conservalo. Si no, investigá antes de eliminar.

En la práctica, lo más común en datos de negocio son los **valores cero erróneos** (cuando un sistema no registró correctamente) y los **valores duplicados por error de carga**.

### 3. ¿Cómo se ve la serie en un gráfico?

Siempre — **siempre** — empezá graficando. Ningún resumen numérico reemplaza lo que tus ojos detectan en segundos: una tendencia, un quiebre abrupto, un dato disparatado.

```python
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 5))
plt.plot(df.index, df["sales"], color="steelblue", linewidth=1)
plt.title("Ventas mensuales de autos — 1960 a 1968")
plt.xlabel("Fecha")
plt.ylabel("Ventas")
plt.grid(True, alpha=0.3)
plt.show()
```

Lo que deberías buscar en ese primer gráfico:

| Lo que ves en el gráfico | Lo que significa |
|---|---|
| Una línea que sube de izquierda a derecha | Hay **tendencia creciente**. El negocio está creciendo. |
| Una línea que baja de izquierda a derecha | Hay **tendencia decreciente**. Alarma. |
| Picos y valles que se repiten cada 12 meses | Hay **estacionalidad anual**. |
| Picos y valles que se repiten cada 7 días | Hay **estacionalidad semanal**. |
| Subidas y bajadas erráticas sin patrón visible | La serie es muy **ruidosa**; alto componente aleatorio. |
| Un salto abrupto que no se repite | Puede ser un **cambio estructural** (nueva tienda, cambio de política). |
| Un dato que sale completamente de la escala | **Valor atípico** para investigar. |

---

## Limpieza específica de series temporales

La limpieza de series temporales tiene desafíos propios que no aparecen en datos transversales. Veamos los más comunes.

### Fechas que no son fechas

El problema más frecuente: las fechas vienen como texto (`"1960-01"`, `"Enero 1960"`, `"01/1960"`) y pandas no las reconoce automáticamente. La función `pd.to_datetime()` es tu mejor amiga para esto:

```python
# Caso 1: formato estándar ISO
df["fecha"] = pd.to_datetime("1960-01")  # Funciona directo

# Caso 2: formato raro
df["fecha"] = pd.to_datetime("Enero 1960", format="%B %Y")

# Caso 3: año y mes en columnas separadas
df["fecha"] = pd.to_datetime(df["anio"].astype(str) + "-" + df["mes"].astype(str) + "-01")
```

Cuando tengas la fecha bien como `datetime64`, asignala como índice:

```python
df = df.set_index("fecha")
```

### Agujeros en la serie (missing values)

Imaginá que el sistema no registró las ventas de marzo y mayo de 1963. Tu DataFrame tiene esos meses, pero con `NaN` en la columna de ventas. ¿Qué hacés?

Las opciones, de mejor a peor:

1. **Interpolar.** Si faltan uno o dos meses aislados, podés estimar el valor como el promedio de los meses vecinos. Es la opción más razonable para agujeros chicos.

   ```python
   df["sales"] = df["sales"].interpolate(method="linear")
   ```

   Con `method="linear"`, si enero tiene 100 y marzo tiene 200, febrero se estima como 150.

2. **Rellenar con el valor del período anterior (forward fill).** Útil cuando el valor faltante debería ser igual al último conocido (por ejemplo, inventario que no cambió).

   ```python
   df["sales"] = df["sales"].ffill()
   ```

3. **Eliminar la fila.** Solo si el agujero es mínimo y no rompe la regularidad de la frecuencia. Con series mensuales, eliminar un mes te deja un salto de 60 días entre abril y junio que puede confundir a los algoritmos.

   ```python
   df = df.dropna()
   ```

**Lo que nunca hay que hacer:** reemplazar el valor faltante con cero. Cero es una venta de cero autos, no un dato desconocido. Si ponés ceros donde no los hay, estás inventando información falsa.

### Valores atípicos en contexto temporal

Un valor de 50,000 ventas en un mes donde todos los demás meses andan por 10,000 es obviamente sospechoso. La regla práctica más común:

- **Regla del rango intercuartílico ampliada:** considerá atípico cualquier valor que esté a más de 3 veces el IQR por encima del tercer cuartil o por debajo del primero. Pero en series temporales esto es peligroso porque ignora la tendencia: un valor que hoy es atípico podría ser normal dentro de 3 años si el negocio crece.

Mejor enfoque: usá **ventanas móviles**. Compará cada valor con los valores de los meses alrededor:

```python
# Media móvil de 12 meses centrada
df["rolling_mean"] = df["sales"].rolling(window=12, center=True).mean()
df["rolling_std"] = df["sales"].rolling(window=12, center=True).std()

# Un valor es atípico si está a más de 3 desviaciones de la media local
df["es_atipico"] = abs(df["sales"] - df["rolling_mean"]) > 3 * df["rolling_std"]
```

Esto es más robusto porque un valor se juzga contra su contexto temporal inmediato, no contra toda la historia de la serie.

Cuando encontrás un valor atípico confirmado (error de carga, no fenómeno real), las opciones son:
- **Reemplazarlo con la interpolación** de los vecinos.
- **Reemplazarlo con la media de la misma estación** en otros años (si sabés que es un error y querés preservar la estacionalidad).
- **Acotarlo (winsorizar):** en lugar de 50,000, poner el valor máximo "razonable" del resto de la serie.

---

## Detectar la estructura temporal: tendencia, estacionalidad y ruido

Después de limpiar, lo siguiente es entender **qué patrones tiene tu serie**. Toda serie temporal se puede pensar como la combinación de tres componentes:

1. **Tendencia (T):** el movimiento de largo plazo. ¿Las ventas están subiendo, bajando o planas?
2. **Estacionalidad (E):** patrones que se repiten en intervalos fijos. Todos los diciembres suben las ventas. Todos los lunes baja el tráfico del sitio web.
3. **Residuo o ruido (R):** lo que queda después de sacar tendencia y estacionalidad. Variación impredecible.

En la siguiente sección vas a aprender a descomponer formalmente una serie en T + E + R. Por ahora, concentrámonos en lo que el ojo puede detectar en un gráfico.

### Ejemplo con datos reales

Volvamos a nuestro dataset de ventas de autos (1960-1968). Después de limpiarlo — eliminamos la última fila que era una nota al pie con NaN, y renombramos columnas — lo graficamos:

```
Ventas mensuales de autos — Quebec, 1960-1968

     |
25000 |                                    *
     |                                *  *
20000 |                   *   *    *  *     *
     |             *  *    *    *
15000 |    *  *   *     *
     |  *      **
10000 | *
     |
 5000 |*
     +------------------------------------------------
      1960  1961  1962  1963  1964  1965  1966  1967  1968
```

¿Qué vemos?
- **Tendencia:** las ventas suben claramente de 1960 a 1968. En 1960 rondaban los 10,000 autos por mes; en 1968 pasan los 20,000. El negocio creció.
- **Estacionalidad:** hay 9 picos visibles, uno por año. Los picos caen aproximadamente a mitad de año (junio-julio) y los valles a principio de año (enero-febrero). Tiene sentido: en un país con inviernos duros como Canadá, la gente compra menos autos en invierno y más en verano.
- **Ruido:** alrededor de la tendencia y los ciclos estacionales, los datos "tiemblan". Hay meses que son más altos o más bajos de lo que la tendencia y la estacionalidad solas predecirían. Ese temblor es el residuo.

---

## El índice numérico: cuando la fecha estorba

Hay una paradoja: para modelar una serie temporal con regresión, las fechas son un problema. Si tu predictor es una fecha (`1960-01-01`), el algoritmo de regresión no sabe qué hacer con eso. Los `Timestamp` de pandas no son números que puedas multiplicar por un coeficiente.

La solución, que puede parecer poco elegante pero funciona, es crear una **variable de período**: un contador que empieza en 0 y avanza de a 1 por cada observación.

```python
df["periodo"] = range(len(df))  # 0, 1, 2, ..., 107
```

Si tu serie tiene 108 meses, `periodo` va de 0 a 107. El mes 0 es enero de 1960; el mes 107 es diciembre de 1968. La tendencia la modelás como `ventas = a + b * periodo`.

**¿Qué perdemos?** La noción de que entre diciembre de un año y enero del siguiente hay un cambio de año. Para la recta de regresión, el mes 11 (diciembre de 1960) y el mes 12 (enero de 1961) son simplemente valores consecutivos de `periodo`.

**¿Qué ganamos?** Que la regresión funciona. Y la estacionalidad la podemos capturar con otros trucos (que vas a ver en la sección 9.3).

---

## Resumen visual: el antes y después de la limpieza

| Antes de limpiar | Después de limpiar |
|---|---|
| Columna de fecha es `object` (texto) | Columna de fecha es `datetime64[ns]` e índice del DataFrame |
| Frecuencia desconocida | Frecuencia explícita (`'MS'` = month start) |
| Última fila es basura (nota al pie) | Última fila eliminada |
| Datos solo como vienen | Columna `periodo` creada para modelado |
| Valores atípicos sin investigar | Valores atípicos detectados y tratados según criterio de negocio |
| Meses faltantes ignorados | Meses faltantes identificados e interpolados |

---

## Un caso completo: limpiando la serie de ventas

Vamos a recorrer el proceso de limpieza de principio a fin con el dataset de ventas de autos. Supongamos que el archivo crudo `ventas_autos_sucio.csv` se ve así:

```
"Month","Sales"
"1960-01",6550
"1960-02",8728
"1960-03",12026
...
"1968-12","22,701"
"(Source: Statistics Canada, Table 14-10-0001-01)",""
```

Problemas visibles:
1. La última fila no es un dato de ventas, es una nota.
2. Los valores de `Sales` en 1968 tienen comillas y comas como separador de miles (`"22,701"`).
3. Las fechas vienen como texto.

**Paso 1: Cargar y descartar la última fila.**

Podemos saber que la última fila es basura porque la columna `Month` tiene texto que no es una fecha:

```python
df = pd.read_csv("ventas_autos_sucio.csv")
# Eliminar filas donde Month no pueda convertirse a fecha
df = df[pd.to_datetime(df["Month"], errors="coerce").notna()]
```

`errors="coerce"` convierte a `NaT` (Not a Time) cualquier cosa que no sea una fecha. Filtramos las filas donde eso pasó.

**Paso 2: Limpiar la columna de ventas.**

Las comas como separador de miles y las comillas hay que eliminarlas:

```python
# Si la columna se cargó como texto por las comillas
df["Sales"] = df["Sales"].str.replace(",", "").str.replace('"', "").astype(int)
```

**Paso 3: Convertir fechas y establecer índice.**

```python
df["Month"] = pd.to_datetime(df["Month"])
df = df.set_index("Month")
```

**Paso 4: Verificar frecuencia y completar huecos.**

```python
# Crear el rango completo esperado
rango = pd.date_range(start=df.index.min(), end=df.index.max(), freq="MS")
df = df.reindex(rango)

# Interpolar los NaN que puedan haber aparecido
df["Sales"] = df["Sales"].interpolate(method="linear")
```

**Paso 5: Crear la variable de período.**

```python
df["periodo"] = range(len(df))
```

**Paso 6: Gráfico de verificación.**

```python
plt.figure(figsize=(12, 4))
plt.plot(df.index, df["Sales"], color="steelblue")
plt.title("Ventas mensuales de autos — datos limpios")
plt.ylabel("Ventas")
plt.grid(True, alpha=0.3)
plt.show()
```

Si el gráfico se ve razonable — sin saltos inexplicables, sin huecos visibles, con la tendencia y la estacionalidad que esperabas — la serie está lista para las próximas etapas.

---

## Lo que te llevás de esta sección

1. Una serie temporal necesita que su índice sea de tipo `datetime`. Sin eso, nada funciona.
2. Antes de modelar, detectá y tratá: filas basura, fechas mal formateadas, valores atípicos sin sentido de negocio y meses faltantes.
3. Interpolar es mejor que eliminar o rellenar con cero cuando faltan datos aislados.
4. El gráfico de línea es tu primera y mejor herramienta de exploración. Te muestra en segundos lo que las tablas no pueden.
5. Para modelar con regresión, creá una variable numérica `periodo` que reemplace las fechas.
6. Juzgá cada valor atípico en su contexto temporal, no contra toda la serie. Usá ventanas móviles para detectarlos.

En la próxima sección, vas a aprender a **descomponer** formalmente la serie en sus tres componentes: tendencia, estacionalidad y residuo. Es el paso previo indispensable para pronosticar.

---
▶ [Siguiente: 9.2 Descomposición de series temporales](02-descomposicion-de-series-temporales.md)


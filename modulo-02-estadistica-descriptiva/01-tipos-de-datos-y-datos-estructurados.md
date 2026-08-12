# 2.1: Tipos de datos y datos estructurados

Antes de calcular promedios, hacer gráficos o sacar conclusiones, necesitás saber **con qué tipo de datos estás trabajando**. No todas las variables se tratan igual: no es lo mismo el precio de un producto que la categoría a la que pertenece, ni es lo mismo una temperatura que un código de cliente. Tratar una variable categórica como si fuera numérica es uno de los errores más comunes — y más peligrosos — del análisis de datos.

> ▶ [Siguiente: 2.2 Medidas de posición central](02-medidas-de-posicion-central.md)

---

## La gran división: datos numéricos y categóricos

Todos los datos que vas a analizar entran en una de estas dos grandes familias. Esta clasificación no es una formalidad académica: determina qué tipo de análisis podés hacer y qué gráficos tienen sentido.

```mermaid
graph TD
    VAR["📦 Variables"] --> NUM["🔢 Numéricas<br/>cuantitativas"]
    VAR --> CAT["🏷️ Categóricas<br/>cualitativas"]
    NUM --> CONT["Continuas<br/>temperatura, ingreso, altura<br/>infinitos valores posibles"]
    NUM --> DISC["Discretas<br/>cantidad de hijos, pedidos<br/>valores enteros contables"]
    CAT --> NOM["Nominales<br/>color, país, método de pago<br/>sin orden natural"]
    CAT --> ORD["Ordinales<br/>nivel educativo, satisfacción<br/>hay orden pero no distancia fija"]
    DISC -.->|"⚠️ cuidado"| TRAP["Códigos numéricos disfrazados:<br/>código postal, DNI,<br/>estado civil codificado 1-2-3"]
```

### Variables numéricas (cuantitativas)

Representan **cantidades**. Podés sumarlas, restarlas, promediarlas y calcular cualquier estadístico descriptivo. Miden "cuánto" o "cuántos".

Dentro de las numéricas, la distinción clave es entre continuas y discretas:

| Subtipo | Definición | Ejemplos |
|---|---|---|
| **Continua** | Puede tomar cualquier valor dentro de un rango. Entre dos valores siempre hay infinitos valores posibles | Temperatura (23,7 °C), ingreso mensual ($1542,33), altura (1,724 m), peso (68,3 kg), tiempo de carga de una web (2,43 segundos) |
| **Discreta** | Solo puede tomar valores enteros, normalmente por conteo. No existen "fracciones" con sentido físico | Cantidad de hijos (0, 1, 2...), número de pedidos en un día, tickets de soporte abiertos, empleados por sucursal, edad en años cumplidos |

> **Ejemplo concreto:** la temperatura corporal es continua: podés medir 36,1 °C, 36,15 °C, 36,153 °C... La cantidad de pacientes en una sala de espera es discreta: hay 0, 1, 2, 3... pero nunca 3,4 pacientes. Y si medís la temperatura con un termómetro digital que solo muestra un decimal (36,1 °C), el dato reportado parece discreto, pero la variable subyacente es continua — el instrumento simplemente redondea.

> **Ejemplo de negocio:** los ingresos mensuales de una empresa son continuos ($45,231.67 tiene sentido). La cantidad de clientes nuevos por mes es discreta (37 clientes, no 37.4). Confundirlas no suele traer problemas graves en la práctica, pero sí afecta qué gráficos son adecuados: un histograma para variables continuas, un gráfico de barras para conteos discretos.

**Una sutileza que importa:** ¿la edad es continua o discreta? Depende de cómo la midas. Si preguntás "edad en años cumplidos" (23, 47, 61), es discreta. Si medís "edad exacta en años" (23,7 años), es continua. En la práctica, la tratamos como discreta si los datos vienen en años enteros, pero conceptualmente es continua.

### Variables categóricas (cualitativas)

Representan **categorías o etiquetas**. No tiene sentido calcular un promedio. No podés promediar colores, países ni tipos de cliente.

Dentro de las categóricas, la distinción fundamental es si las categorías tienen un orden natural o no:

| Subtipo | Definición | Ejemplos |
|---|---|---|
| **Nominal** | Categorías sin orden natural. Una no es "mayor" ni "mejor" que otra | Color de producto (rojo, azul, verde), país de origen, género, tipo de cliente (minorista, mayorista), método de pago (efectivo, tarjeta, transferencia), estado civil |
| **Ordinal** | Categorías con un orden lógico, pero sin distancia numérica fija entre ellas | Nivel educativo (primario, secundario, universitario), escala de satisfacción ("malo", "regular", "bueno", "muy bueno", "excelente"), talles de ropa (S, M, L, XL), rango militar, nivel de dolor del 1 al 10 |

> **Ejemplo concreto:** en una encuesta de satisfacción, las respuestas posibles son "muy insatisfecho", "insatisfecho", "neutral", "satisfecho", "muy satisfecho". Sabés que "muy satisfecho" es mejor que "satisfecho", pero ¿es la distancia entre "neutral" y "satisfecho" igual a la distancia entre "satisfecho" y "muy satisfecho"? No tenés forma de saberlo. Es ordinal: hay orden, pero no distancias fijas. Podés calcular la mediana ("el cliente típico está satisfecho"), pero no la media (¿qué significa "satisfecho promedio = 3,7"?).

> **Ejemplo de negocio:** los niveles de suscripción de un SaaS — "free", "basic", "pro", "enterprise" — son ordinales. Enterprise > Pro > Basic > Free. Pero el salto de funcionalidades entre Free y Basic no es necesariamente comparable al salto entre Pro y Enterprise. Una variable ordinal te permite ordenar, pero no medir distancias.

### La trampa más común: códigos numéricos disfrazados

Este error destruye análisis todos los días en empresas reales. Una columna tiene valores 1, 2, 3... y el software los trata como números, calcula promedios y hace regresiones. Pero esos números representan categorías.

> **Ejemplo clásico:** una base de clientes tiene la columna `estado_civil` con valores 1, 2, 3, 4:
> - 1 = Soltero
> - 2 = Casado
> - 3 = Divorciado
> - 4 = Viudo
>
> Si dejás que Excel o Python calculen el "estado civil promedio", vas a obtener algo como 2,1. ¿Qué significa 2,1? ¿"Casado pero no mucho"? Es un sinsentido. Y sin embargo, más de un dashboard automático lo calcula si no corregís el tipo de dato.

> **Ejemplo adicional:** los códigos postales. Son números, sí. Pero no son una variable numérica. El código postal 1406 no es "el doble" que el 703, ni tiene sentido promediarlos. Son etiquetas expresadas con dígitos. Lo mismo aplica a números de teléfono, DNIs, números de factura y cualquier identificador.

**¿Cómo detectarlo?** Preguntate: ¿tiene sentido sumar dos valores de esta columna? ¿Tiene sentido que un valor sea "el doble" que otro? Si la respuesta es no, **no es numérica**, aunque use dígitos.

En pandas, la forma de protegerse es explícito:
```python
# Marcar una columna como categórica
df['estado_civil'] = df['estado_civil'].astype('category')

# O al cargar el CSV, para columnas que son códigos
df = pd.read_csv('clientes.csv', dtype={'codigo_postal': 'str'})
```

---

## Datos estructurados: el formato rectangular

El 90 % de los datos que vas a analizar vienen **estructurados**: organizados en filas y columnas, como una planilla de Excel. A esto se le llama **datos rectangulares** o **datos tabulares**. Es el formato universal del análisis de datos.

```
         cliente_id    nombre    edad   ciudad         gasto_total
        ──────────────────────────────────────────────────────────
fila 0 │ C001          María     34     Asunción       450000
fila 1 │ C002          Carlos    28     Encarnación    120000
fila 2 │ C003          Ana       45     Ciudad del Este 890000
fila 3 │ C004          Pedro     31     Asunción       670000
```

Cada **fila** es una **observación** o **registro**: un cliente, una venta, un evento. Cada **columna** es una **variable** o **característica** (feature): edad, ciudad, gasto. A esta estructura se le llama **data frame** en Python (pandas) y R, o simplemente **tabla** en SQL.

> **Ejemplo mental:** pensá en una planilla de Excel con pestañas. Cada pestaña es una tabla. Las filas son los registros individuales (cada cliente, cada producto, cada transacción). Las columnas son los atributos de esos registros (nombre, precio, fecha). Eso es un data frame.

### Componentes de un data frame

| Componente | Qué es | Ejemplo |
|---|---|---|
| **Índice** | Identificador de cada fila. Puede ser numérico automático (0, 1, 2...) o una columna elegida (cliente_id) | 0, 1, 2, 3 o C001, C002... |
| **Columnas** | Las variables del dataset. Cada una tiene un nombre y un tipo de dato | cliente_id, nombre, edad, ciudad, gasto_total |
| **Tipos de dato (dtypes)** | Qué tipo de valor guarda cada columna: numérico, texto, fecha, booleano | `object` para texto, `int64` para edad, `float64` para gasto |

> **Ejemplo en pandas:**
> ```python
> import pandas as pd
>
> df = pd.read_csv('clientes.csv')
> print(df.dtypes)
> # cliente_id      object    ← texto
> # nombre          object    ← texto
> # edad             int64    ← entero
> # ciudad          object    ← texto (categórica)
> # gasto_total    float64    ← decimal (numérico continuo)
> ```
>
> Este primer vistazo a los tipos de dato ya te alerta: `ciudad` debería tratarse como categórica, no como texto genérico. Y `edad` es numérica discreta, lo cual es correcto.

### Terminología: varios nombres para lo mismo

El análisis de datos junta disciplinas distintas (estadística, computación, negocios), y cada una usa su propio vocabulario. Es importante conocer los sinónimos para no confundirte al leer documentación o hablar con colegas:

| Concepto | Término en estadística | Término en computación / datos | Término en negocio |
|---|---|---|---|
| Una fila | Observación, caso, sujeto | Registro, instancia, fila, sample | Cliente, transacción, evento |
| Una columna | Variable | Feature, atributo, campo | Métrica, indicador, campo |
| La columna objetivo | Variable dependiente, respuesta | Target, etiqueta (label) | KPI, resultado |

> **Cuidado con "sample":** en estadística, una muestra (*sample*) es un conjunto de observaciones. En machine learning y algunas librerías, un *sample* es una sola fila. El contexto te dice cuál es cuál.

---

## Datos no rectangulares (mención breve)

No todo viene en filas y columnas prolijas. Existen otros formatos que vas a encontrar en tu carrera. Por ahora es suficiente con saber que existen:

| Formato | Descripción | ¿Cuándo lo vemos? |
|---|---|---|
| **Series temporales** | Datos indexados por tiempo (fecha y hora). Cada registro es una medición en un instante | Módulo 9 |
| **Datos espaciales** | Coordenadas geográficas, polígonos de regiones, mapas | Módulo 11 (mapas de coropletas) |
| **JSON / datos anidados** | Registros dentro de registros: un cliente con una lista de pedidos embebida, cada pedido con sus ítems | Módulo 10 (SQL avanzado) |
| **Datos de texto no estructurado** | Documentos, reseñas, comentarios, tweets — texto libre sin columnas predefinidas | No se cubre en profundidad en este curso |
| **Grafos / redes** | Conexiones entre entidades: redes sociales, rutas de transporte, recomendaciones | Fuera del alcance de este curso |

Por ahora, el 100 % de tu trabajo en este curso usa **datos tabulares** (filas × columnas). Es el formato más productivo y el que cubre la enorme mayoría de preguntas de negocio.

---

## Vocabulario esencial que vas a usar todo el curso

Antes de seguir, asegurate de tener claros estos términos. Van a aparecer en cada módulo:

| Término | Significado |
|---|---|
| **Dataset** | El conjunto completo de datos con el que trabajás. Puede ser un archivo CSV, una tabla de base de datos, una planilla de Excel |
| **Variable** | Una columna del dataset; algo que medís u observás. Puede ser numérica o categórica |
| **Observación** | Una fila del dataset; un registro individual. Sinónimo: caso, instancia, registro |
| **Dato faltante (missing value)** | Una celda sin valor; en pandas se representa como `NaN`. No es lo mismo que cero: "no sé" no es "vale cero" |
| **Outlier** | Un valor extremadamente alejado del resto de los datos. Puede ser un error de medición o una observación genuina pero inusual |
| **Feature** | Término tomado de machine learning; sinónimo de variable o columna. Muy usado en la documentación de pandas y scikit-learn |

---

> **En criollo:** antes de tocar un dato, preguntate qué tipo de dato es. Si es numérico, ¿es continuo o discreto? Si es categórico, ¿tiene orden o no? Si la columna tiene números, ¿es realmente numérica o es un código disfrazado? Saber esto te ahorra errores tontos como promediar códigos postales, graficar colores como si fueran números, o calcular la "satisfacción promedio" con decimales que no significan nada.
>
> La regla de oro: **el tipo de dato determina qué análisis podés hacer**. Si tratás una categórica como numérica, tu software va a calcular obedientemente cualquier estadístico que le pidas — pero el resultado va a ser basura.

---
▶ [Siguiente: 2.2 Medidas de posición central](02-medidas-de-posicion-central.md)

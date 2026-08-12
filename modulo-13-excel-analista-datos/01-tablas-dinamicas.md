# 13.1: Tablas dinámicas

Imaginate esto: te entregan una planilla con 50,000 filas de ventas. Cada fila tiene fecha, vendedor, región, producto, categoría, cantidad vendida e importe total. Tu gerente te pide: "mostrame las ventas por región y por mes, pero solo de la categoría Electrónica, y quiero verlo discriminado por vendedor". Si tuvieras que resolverlo con fórmulas, escribir `SUMAR.SI.CONJUNTO` una y otra vez para cada combinación de región, mes y vendedor, te volverías loco. Y además, cada vez que cambie la pregunta, tendrías que reescribir todo.

Las tablas dinámicas existen para resolver exactamente este problema: **resumir, agrupar, filtrar y reordenar grandes volúmenes de datos sin escribir una sola fórmula.** Son — junto con `BUSCARX` — las dos herramientas que más tiempo le ahorran a un analista en Excel.

En esta sección vas a aprender a crearlas desde cero, configurarlas para responder preguntas de negocio, agrupar fechas automáticamente y agregar tus propios cálculos. Es la base sobre la que construimos el resto del módulo.

> ▶ [Siguiente: 13.2 Fórmulas esenciales del analista](02-formulas-esenciales-del-analista.md)

---

## Qué es una tabla dinámica

Una tabla dinámica toma una tabla de datos fuente — con filas y columnas bien definidas — y te deja reorganizarla interactivamente. Vos decidís:

- Qué campo va en las **filas** (por ejemplo, Región)
- Qué campo va en las **columnas** (por ejemplo, Mes)
- Qué campo va en los **valores** (por ejemplo, suma de Importe)
- Qué **filtros** aplicar (por ejemplo, solo categoría Electrónica)

La tabla dinámica hace el trabajo pesado: agrupa, suma, cuenta y estructura todo automáticamente. Y lo mejor: si cambiás de opinión, arrastrás los campos a otra posición y la tabla se recalcula al instante.

---

## El requisito indispensable: datos tabulares limpios

Antes de crear una tabla dinámica, tus datos fuente tienen que cumplir cuatro condiciones. Si falla una, la tabla dinámica va a funcionar mal o directamente no va a funcionar:

1. **Una fila por registro, una columna por variable.** Nada de filas de subtotales intercaladas, ni celdas combinadas, ni títulos partidos en dos filas.
2. **Nada de filas o columnas completamente vacías.** Una fila totalmente en blanco le dice a Excel "acá termina la tabla". Si querés separar visualmente, usá formato, no filas vacías.
3. **Cada columna tiene un encabezado único.** Dos columnas con el mismo nombre confunden a Excel. Si dos columnas se llaman "Importe", renombralas: "Importe USD" e "Importe ARS".
4. **Tipos de datos consistentes dentro de cada columna.** Si una columna es de fechas, que todas las celdas sean fechas. Nada de "N/A" como texto en una columna numérica.

**Ejemplo concreto: así NO.**

| | Enero | | Febrero | |
|---|---|---|---|---|
| Región | Ventas | Costo | Ventas | Costo |
| Norte | 1000 | 600 | 1200 | 700 |
| **Subtotal** | **1000** | | | |

Este formato es ilegible para una tabla dinámica. Los meses están como columnas repetidas, hay subtotales intercalados, y la estructura no es tabular.

**Así SÍ.**

| Región | Mes | Ventas | Costo |
|---|---|---|---|
| Norte | 2025-01-01 | 1000 | 600 |
| Norte | 2025-02-01 | 1200 | 700 |
| Sur | 2025-01-01 | 800 | 500 |
| Sur | 2025-02-01 | 900 | 550 |

Cada fila es una observación única (región + mes). Cada columna es una variable. Sin subtotales, sin celdas combinadas.

---

## Crear tu primera tabla dinámica

Vamos a trabajar con este dataset de ejemplo:

| Fecha | Región | Vendedor | Producto | Categoría | Cantidad | Importe |
|---|---|---|---|---|---|---|
| 01/01/2025 | Norte | Laura | Notebook | Electrónica | 2 | 2400 |
| 03/01/2025 | Sur | Carlos | Monitor | Electrónica | 3 | 900 |
| 05/01/2025 | Norte | Laura | Teclado | Accesorios | 5 | 250 |
| 10/01/2025 | Este | Miguel | Notebook | Electrónica | 1 | 1200 |
| 12/01/2025 | Sur | Carlos | Escritorio | Muebles | 2 | 800 |
| 15/01/2025 | Norte | Ana | Silla | Muebles | 4 | 1200 |
| 18/01/2025 | Este | Miguel | Monitor | Electrónica | 2 | 600 |
| 20/01/2025 | Norte | Laura | Mouse | Accesorios | 10 | 300 |
| ... | ... | ... | ... | ... | ... | ... |

**Paso a paso:**

**1. Seleccioná cualquier celda dentro de la tabla de datos.** No hace falta seleccionar todo el rango; Excel lo detecta automáticamente si tus datos cumplen las condiciones de arriba.

**2. Insertá la tabla dinámica.**
- En Excel moderno (2016+): pestaña *Insertar* → *Tabla dinámica*.
- Atajo de teclado: `Alt + N, V` (funciona en español e inglés).
- Excel te muestra un diálogo. Confirmá que el rango detectado sea correcto y elegí dónde poner la tabla dinámica: en una hoja nueva (recomendado) o en la actual.

**3. Configurá los campos.**

Del panel lateral derecho arrastrás los campos a las cuatro zonas:

| Zona | Qué va acá | Ejemplo |
|---|---|---|
| **Filtros** | Campos para segmentar todo el reporte | Categoría (para ver solo Electrónica) |
| **Filas** | Campos que definen las filas del reporte | Región, Vendedor |
| **Columnas** | Campos que definen las columnas del reporte | Mes (agrupado desde Fecha) |
| **Valores** | Campos numéricos a resumir | Suma de Importe, Conteo de Cantidad |

```mermaid
graph TD
    subgraph PIVOT["🧩 Tabla Dinámica"]
        FILTROS["🔽 FILTROS<br/>segmentar todo<br/>ej: Año = 2024"]
        COLUMNAS["↔️ COLUMNAS<br/>desglose horizontal<br/>ej: Mes"]
        FILAS["↕️ FILAS<br/>desglose vertical<br/>ej: Región"]
        VALORES["📊 VALORES<br/>métrica a mostrar<br/>ej: Suma de Ventas"]
    end
```

**4. Pregunta de negocio: "¿Cuánto vendió cada vendedor por región?"**

Configuración:
- **Filas:** Región, y debajo Vendedor
- **Valores:** Suma de Importe

Resultado:

| | Suma de Importe |
|---|---|
| **Este** | 1800 |
| Miguel | 1800 |
| **Norte** | 4150 |
| Laura | 2950 |
| Ana | 1200 |
| **Sur** | 1700 |
| Carlos | 1700 |
| **Total general** | **7650** |

En tres clics armaste un reporte que con fórmulas te habría llevado veinte minutos.

---

## Cambiar la función de resumen

Por defecto, Excel suma los valores numéricos y cuenta los valores de texto. Pero podés elegir otras funciones: **clic derecho sobre cualquier celda de la zona de Valores → Configuración de campo de valor →** y elegís entre:

| Función | Cuándo usarla | Ejemplo |
|---|---|---|
| **Suma** | Total de una variable | Ventas totales por región |
| **Cuenta** | Frecuencia de ocurrencias | Pedidos por vendedor |
| **Promedio** | Valor típico | Ticket promedio por sucursal |
| **Máx / Mín** | Valores extremos | Mayor venta del mes |
| **Desvest** | Dispersión | Variabilidad de ventas por región |

También podés mostrar los valores como **porcentaje del total**, **diferencia respecto al período anterior** o **acumulado**. Esto se configura en la pestaña *Mostrar valores como*.

**Ejemplo.** Para ver qué porcentaje del total vendió cada vendedor:
- Campo en Valores: Suma de Importe
- *Mostrar valores como → % del total general*

Resultado:

| | Suma de Importe | % del Total |
|---|---|---|
| Laura | 2950 | 38.6% |
| Carlos | 1700 | 22.2% |
| Miguel | 1800 | 23.5% |
| Ana | 1200 | 15.7% |
| **Total** | **7650** | **100%** |

---

## Agrupar fechas automáticamente

Una de las funciones más potentes de las tablas dinámicas es la agrupación automática de fechas. Si tenés una columna de fecha, Excel puede agruparla en meses, trimestres y años **con un clic derecho**.

**Procedimiento:**
1. Arrastrá el campo **Fecha** a la zona de Filas (o Columnas).
2. Clic derecho sobre cualquier fecha en la tabla dinámica → **Agrupar**.
3. Seleccioná una o varias opciones: **Segundos, Minutos, Horas, Días, Meses, Trimestres, Años**.
4. Aceptar.

Excel crea automáticamente campos de agrupación que podés reordenar. Si agrupás por Meses y Años, podés poner Años en Columnas y Meses en Filas para tener una vista matricial.

**Caso real.** Supongamos que nuestro dataset tiene datos de todo el año 2025. Para responder "¿cómo evolucionaron las ventas mensuales por región?":

- **Filas:** Región
- **Columnas:** Fecha (agrupada por Mes)
- **Valores:** Suma de Importe

Resultado:

| | Ene | Feb | Mar | Abr | May | Jun |
|---|---|---|---|---|---|---|
| Este | 1800 | 2100 | 1950 | 2300 | 1900 | 2200 |
| Norte | 4150 | 3800 | 4200 | 4500 | 4000 | 4300 |
| Sur | 1700 | 1900 | 1800 | 2100 | 1750 | 2000 |

Ahora tu gerente puede ver en segundos que el Norte lidera todos los meses y que el Sur tuvo un pico en abril.

**Precaución con las fechas.** Si una sola celda de la columna Fecha está vacía o contiene texto, Excel no va a reconocerla como campo de fecha y la opción *Agrupar* no va a aparecer. Limpiá siempre las fechas antes de armar la tabla dinámica.

---

## Segmentación de datos (slicers)

Los filtros tradicionales de las tablas dinámicas funcionan, pero son difíciles de ver de un vistazo y requieren varios clics. Los **slicers** (segmentadores de datos) resuelven esto mostrando botones visuales con los valores disponibles.

**Para insertar un slicer:**
1. Seleccioná cualquier celda de la tabla dinámica.
2. Pestaña *Análisis de tabla dinámica* → *Insertar segmentación de datos*.
3. Elegí los campos que querés filtrar (por ejemplo, Categoría y Vendedor).
4. Aceptar.

Ahora aparecen uno o más paneles con botones. Al hacer clic en "Electrónica", la tabla dinámica se filtra instantáneamente para mostrar solo esa categoría. Con Ctrl+clic podés seleccionar varios valores. Para limpiar el filtro, usá el ícono de embudo con una X roja en la esquina superior derecha del slicer.

**Ventaja clave sobre los filtros normales:** los slicers muestran visualmente qué filtros están activos. Si tu gerente mira el dashboard, ve de inmediato que los datos están filtrados por "Electrónica" y "Laura", sin tener que abrir ningún menú desplegable.

---

## Campos calculados

A veces los datos fuente no contienen exactamente la variable que necesitás, pero podés calcularla a partir de las columnas existentes. Un **campo calculado** crea una nueva variable dentro de la tabla dinámica usando una fórmula que opera sobre los campos del dataset.

El caso más común es el margen: si tenés columnas de Ventas y Costo, pero no de Margen.

**Para crear un campo calculado:**
1. Seleccioná la tabla dinámica.
2. Pestaña *Análisis de tabla dinámica* → *Campos, elementos y conjuntos* → *Campo calculado*.
3. Poné un nombre (por ejemplo, "Margen %").
4. Escribí la fórmula: `=(Importe - Costo) / Importe`
5. Aceptar.

**Reglas de los campos calculados:**
- Solo operan sobre **totales agregados**, no sobre valores individuales. La fórmula `Margen = Importe - Costo` calcula `(Suma de Importe) - (Suma de Costo)`, no `Importe fila 1 - Costo fila 1 + Importe fila 2 - Costo fila 2...`. En la mayoría de los casos el resultado es el mismo, pero no siempre.
- No pueden hacer referencia a celdas individuales de la hoja. Todo se expresa en términos de los campos del origen de datos.
- No podés usar funciones de Excel como `SUMAR.SI` o `BUSCARX` dentro de un campo calculado.

**Alternativa más robusta para márgenes y ratios:**
Si necesitás control fino (por ejemplo, margen ponderado que no sea simplemente la suma de márgenes), agregá la columna calculada directamente en la tabla de datos fuente. Después, usá esa nueva columna como campo de valor en la tabla dinámica. Esto te da control total y evita las limitaciones de los campos calculados.

---

## Elementos calculados

Un **elemento calculado** es primo del campo calculado, pero opera a nivel de ítems dentro de un campo, no de campos completos. Por ejemplo, si tu campo Región tiene los valores Norte, Sur y Este, podés crear un elemento calculado "Norte+Sur" que sume esas dos regiones.

**Ejemplo.** Tu campo Vendedor tiene a Laura, Carlos, Ana y Miguel. Laura y Ana forman el "Equipo Norte" (comparten supervisor) y vos querés un renglón que sume ambas sin tocar el dataset fuente. Vas a *Análisis de tabla dinámica → Campos, elementos y conjuntos → Elemento calculado*, elegís el campo Vendedor, lo nombrás "Equipo Norte" y escribís la fórmula `= Laura + Ana`. La tabla dinámica agrega una fila nueva "Equipo Norte" con la suma de ambas, sin alterar las filas individuales de Laura y Ana.

> **Advertencia y contraejemplo.** Los elementos calculados son frágiles. Seguí con el caso anterior: dos meses después contratan a Pedro, que se suma al Equipo Norte. El elemento calculado "Equipo Norte" sigue sumando solo Laura + Ana — Pedro queda afuera silenciosamente, y nadie se da cuenta hasta que alguien nota que el total del equipo "no cierra". Para la mayoría de los casos de negocio, es mejor simplemente seleccionar múltiples valores con Ctrl+clic en un filtro o slicer que crear elementos calculados: un filtro sí se actualiza solo si cambiás qué vendedores pertenecen al equipo, pero para agrupaciones fijas que casi nunca cambian (por ejemplo, "Norte+Sur" como regiones geográficas que no se van a redefinir) el elemento calculado sigue siendo válido.

---

## Actualizar la tabla dinámica

Las tablas dinámicas **no se actualizan automáticamente** cuando modificás los datos fuente. Si agregaste filas nuevas o cambiaste valores, tenés que actualizar:

- Clic derecho en la tabla dinámica → **Actualizar**.
- O mejor: pestaña *Análisis de tabla dinámica* → *Actualizar todo* (actualiza todas las tablas dinámicas del libro).

**Tip profesional:** si sabés que tus datos van a crecer (nuevos meses, nuevas ventas), convertí el rango fuente en una **Tabla de Excel** (*Ctrl+T*) antes de crear la tabla dinámica. Las tablas de Excel se expanden automáticamente cuando agregás filas nuevas. Después, en las propiedades de la tabla dinámica, referenciá la tabla (`Tabla1`) en lugar del rango (`A1:G500`). Así, al agregar datos y actualizar, la tabla dinámica siempre captura el rango completo.

---

## Tablas dinámicas desde múltiples tablas: el Modelo de Datos

Hasta ahora trabajamos con una sola tabla fuente. Pero en el mundo real los datos viven en varias tablas relacionadas, igual que en SQL. Excel permite crear tablas dinámicas que consultan **varias tablas a la vez** usando el Modelo de Datos y relaciones entre tablas.

**Escenario:** tenés una tabla de Ventas (Fecha, ID_Cliente, ID_Producto, Importe), una tabla de Clientes (ID_Cliente, Nombre, Región) y una tabla de Productos (ID_Producto, Nombre, Categoría, Costo). Querés un reporte que muestre ventas por Región (de Clientes) y por Categoría (de Productos).

**Procedimiento:**
1. Convertí cada tabla en una Tabla de Excel (*Ctrl+T*) y poneles nombres descriptivos (Ventas, Clientes, Productos).
2. Al crear la tabla dinámica, **marcá la casilla "Agregar estos datos al Modelo de Datos"**.
3. En *Análisis de tabla dinámica* → *Relaciones*, definí las relaciones: `Ventas[ID_Cliente] → Clientes[ID_Cliente]` y `Ventas[ID_Producto] → Productos[ID_Producto]`.
4. Ahora en el panel de campos ves las tres tablas. Arrastrá Región (de Clientes) a Filas, Categoría (de Productos) a Columnas, e Importe (de Ventas) a Valores.

El Modelo de Datos ejecuta internamente los joins entre tablas y te devuelve el resultado como si hubieras hecho un `SELECT ... JOIN ... GROUP BY` en SQL. Para datasets que no justifican una base de datos completa pero tienen estructura relacional, esta funcionalidad es oro puro.

---

## Buenas prácticas con tablas dinámicas

| Práctica | Por qué |
|---|---|
| **Nombrá las tablas fuente.** Llamá "Ventas" a tu tabla de ventas, no "Tabla1". Facilita referencias futuras y el Modelo de Datos. |
| **No uses subtotales cuando no suman valor.** Para algunos reportes, los subtotales por región son clave; para otros, solo agregan ruido. Configuralos en *Diseño → Subtotales*. |
| **Repetí etiquetas de fila.** Si una tabla dinámica muestra Región y Vendedor, y querés usar esos datos para otra fórmula, activá *Diseño → Repetir todas las etiquetas de elemento*. Sin esto, las celdas vacías te complican cualquier `BUSCARX` posterior. |
| **Elegí un diseño tabular.** Por defecto, Excel usa diseño compacto. Para reportes que otros van a leer, preferí *Diseño → Diseño de informe → Mostrar en formato tabular*. Es más limpio y más fácil de entender. |
| **Desactivá las líneas de cuadrícula.** Como aprendiste en el Módulo 12 para cualquier gráfico, el clutter visual resta. En *Vista*, desmarcá *Líneas de cuadrícula*. |
| **Usá formato condicional en los valores.** Una escala de color sobre la columna de Importe le da a tu audiencia información instantánea sobre dónde están los números más altos y más bajos. |

---

## 🔧 Verificación

Antes de pasar a la siguiente sección, asegurate de poder hacer esto:

1. Crear una tabla dinámica que muestre ventas totales por región y por mes, con un slicer para filtrar por vendedor.
2. Agrupar fechas por trimestre y año, y reordenar los campos para ver los totales por año en columnas y por trimestre en filas.
3. Crear un campo calculado que muestre el ticket promedio (Importe / Cantidad) y detectar si alguna región tiene un ticket anormalmente alto o bajo.
4. Actualizar la tabla dinámica después de agregar 5 filas nuevas a los datos fuente.

Si podés hacer todo esto con soltura, las tablas dinámicas ya son tuyas. Si algo te trabó, volvé a la subsección correspondiente y practicá con tus propios datos.

---

En la próxima sección vas a aprender las fórmulas que toda persona que trabaja con datos en Excel necesita dominar. Muchas de ellas las vas a usar para preparar los datos fuente antes de armar tus tablas dinámicas.

---

▶ [Siguiente: 13.2 Fórmulas esenciales del analista](02-formulas-esenciales-del-analista.md)

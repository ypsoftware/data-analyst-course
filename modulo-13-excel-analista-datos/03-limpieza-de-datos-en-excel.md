# 13.3: Limpieza de datos en Excel

Hay una verdad incómoda en el mundo del análisis de datos: **el 80% del tiempo no estás analizando; estás limpiando.** Los datos del mundo real llegan con duplicados, fechas en tres formatos distintos, nombres de categorías con faltas de ortografía, valores numéricos guardados como texto y celdas vacías donde debería haber un cero. Antes de poder armar una tabla dinámica, antes de poder calcular un promedio, antes de graficar nada, tenés que poner la casa en orden.

La buena noticia es que Excel tiene herramientas muy buenas para este trabajo. En esta sección vas a aprender las cinco operaciones de limpieza que más vas a usar como analista, y — más importante — cómo verificar que los datos quedaron realmente limpios antes de seguir adelante.

> ⬅ [Anterior: 13.2 Fórmulas esenciales del analista](02-formulas-esenciales-del-analista.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.4 Análisis estadístico en Excel](04-analisis-estadistico-en-excel.md)

---

## El mantra de la limpieza: inspeccioná, no asumas

Antes de tocar una sola celda, **mirá los datos.** Parece obvio, pero la tentación de empezar a borrar cosas sin entender qué representan es fuerte.

Recorré visualmente cada columna con este checklist mental:

| Pregunta | Herramienta de inspección |
|---|---|
| ¿Hay celdas vacías? ¿Qué significan: cero, desconocido, no aplica? | `Ctrl + Fin` para ver la última celda usada, filtros por (Vacías) |
| ¿Todas las celdas de una columna tienen el mismo tipo de dato? | Formato condicional con `=ESTEXTO(A1)` para detectar texto en columna numérica |
| ¿Hay valores fuera de rango? (ej: una edad de 150 años) | `MIN` y `MAX`, o un histograma rápido |
| ¿Hay duplicados exactos o casi exactos? | Quitar duplicados y formato condicional para valores duplicados |
| ¿Los textos son consistentes? ("Norte" vs "norte" vs "Nte") | Filtro y revisión visual de valores únicos |

La inspección te toma cinco minutos y te ahorra horas de corregir análisis basados en datos defectuosos.

---

## 1. Quitar duplicados

Los duplicados aparecen por tres razones: extracciones repetidas de una base de datos, múltiples envíos de un formulario, o errores de pegado al consolidar archivos de distintas fuentes.

### El comando Quitar Duplicados

**Procedimiento:**
1. Seleccioná cualquier celda dentro de la tabla.
2. Pestaña *Datos* → *Quitar duplicados*.
3. Elegí qué columnas definen "duplicado". Si seleccionás todas las columnas, Excel elimina solo filas **idénticas en todo**. Si seleccionás solo ID_Cliente, elimina filas con el mismo cliente, conservando la primera aparición.
4. Aceptar. Excel te informa cuántos duplicados eliminó y cuántos valores únicos quedan.

**Caso concreto.** Dataset de 5,000 pedidos. Seleccionás las columnas Fecha, ID_Cliente e ID_Producto como criterio de duplicado. ¿Por qué? Porque dos pedidos del mismo cliente, del mismo producto y en la misma fecha probablemente sean un error de carga. Pero un mismo cliente comprando el mismo producto en fechas distintas es normal, y no queremos eliminarlo.

Resultado: Excel reporta 12 valores duplicados eliminados, 4,988 valores únicos restantes.

**Precaución fundamental: siempre trabajá sobre una copia.** El comando Quitar Duplicados es destructivo: las filas eliminadas desaparecen para siempre. Antes de usarlo, duplicá la hoja (clic derecho en la pestaña → *Mover o copiar* → marcar *Crear una copia*).

### Formato condicional para duplicados

Si no querés eliminar sino solo **identificar** duplicados:

1. Seleccioná la columna.
2. *Inicio → Formato condicional → Resaltar reglas de celdas → Valores duplicados*.
3. Elegí el formato (relleno rojo claro, por ejemplo).

Así podés revisar manualmente los duplicados antes de decidir qué hacer con cada uno. A veces el "duplicado" es legítimo (dos ventas iguales en distinto turno), y borrar a ciegas destruye información.

---

## 2. Rellenar celdas vacías

Las celdas vacías son un problema porque rompen las tablas dinámicas (que interpretan un vacío como fin de los datos), distorsionan promedios (`PROMEDIO` ignora vacíos pero `CONTAR` también, lo cual puede inflar o desinflar métricas dependiendo del contexto) y confunden a cualquier persona que lea tu planilla.

### De dónde vienen los vacíos

- **Sistemas que exportan jerarquías.** Un reporte de ventas por región y sucursal suele mostrar "Norte" una sola vez y dejar las filas siguientes en blanco para las sucursales del Norte. Visualmente se entiende; para análisis, es un desastre.
- **Campos opcionales en formularios.** Si el teléfono no es obligatorio, vas a tener vacíos en esa columna.
- **Errores de importación.** Un CSV con delimitadores inconsistentes puede dejar celdas desplazadas.

### Cómo rellenar hacia abajo

Para el caso de jerarquías (región que aparece una vez y abajo vacíos):

1. Seleccioná toda la columna (Ctrl + Espacio).
2. *Inicio → Buscar y seleccionar → Ir a especial → Celdas en blanco* (o `Ctrl + G → Especial → Celdas en blanco`).
3. Con las celdas vacías seleccionadas, escribí `=` y la referencia a la celda de arriba (por ejemplo, `=A2` si A3 está seleccionada y A2 tiene "Norte").
4. **Presioná Ctrl + Enter** (no solo Enter). Esto llena todas las celdas vacías seleccionadas con la fórmula.
5. Copiá la columna entera y pegá *Solo valores* para reemplazar las fórmulas por los valores fijos.

Este truco te ahorra arrastrar manualmente cientos de celdas.

### Qué hacer con los vacíos según el contexto

| Tipo de vacío | Qué significa | Qué hacer |
|---|---|---|
| Dato que falta (ej: teléfono) | No se recopiló | Dejarlo vacío o marcar "No informado". No inventar un valor. |
| Cero que se muestra como vacío (ej: ventas = 0) | No hubo venta | Rellenar con 0. El cero es información; el vacío es ausencia. |
| Repetición implícita (ej: misma región para varias filas) | Dato presente pero oculto | Rellenar hacia abajo. |
| Error de importación | Dato perdido en el proceso | Recuperar de la fuente si es posible. Si no, decidir entre eliminar la fila o imputar (Módulo 2). |

---

## 3. Texto en columnas

Recibís un archivo donde nombres y apellidos vienen en una sola columna: "González, Laura". Necesitás separarlos para hacer un `BUSCARX` por apellido. O peor: un sistema exporta todo en una columna con un carácter delimitador, tipo "P001|Notebook|Electrónica|1200". **Texto en columnas** parte ese caos en columnas ordenadas.

### Separar por delimitador

1. Seleccioná la columna problemática.
2. *Datos → Texto en columnas*.
3. Elegí **Delimitados** (si hay un carácter que separa los campos: coma, pipe, tabulación, punto y coma).
4. Seleccioná el delimitador. Activá la casilla *Considerar delimitadores consecutivos como uno solo* si hay espacios múltiples.
5. En el paso 3, podés elegir el formato de cada columna resultante. **Muy importante:** para columnas con códigos tipo `001`, elegí *Texto* como formato. Si elegís *General*, Excel interpreta `001` como el número 1 y perdés los ceros a la izquierda.
6. Finalizar.

**Ejemplo.** Columna A contiene "2025-01-15|Norte|Laura|Notebook|2400". Delimitador: `|` (pipe). Resultado: cinco columnas limpias con Fecha, Región, Vendedor, Producto e Importe.

### Separar por ancho fijo

Cuando los datos no tienen delimitador pero todas las filas tienen el mismo formato posicional. Es común en archivos legacy de sistemas mainframe.

Ejemplo: cada fila tiene exactamente 50 caracteres, donde las posiciones 1-10 son la fecha, 11-25 el nombre y 26-30 el importe.

1. Elegí **Ancho fijo** en el asistente.
2. Hacé clic en la regla para crear líneas de división.
3. Ajustá visualmente y finalizá.

### Relleno rápido (Flash Fill)

A veces no necesitás Texto en columnas, sino extraer un patrón. **Relleno rápido** (`Ctrl + E`) detecta patrones en lo que escribís manualmente y los aplica al resto de la columna.

**Ejemplo.** En la columna A tenés "laura.gonzalez@ empresa.com". En B2 escribís "Laura Gonzalez". En B3 empezás a escribir "Carlos" y Excel detecta que estás capitalizando la primera letra del nombre y apellido y eliminando el dominio del email. Presionás `Ctrl + E` y toda la columna se rellena con el patrón.

El relleno rápido es mágico cuando funciona, pero es frágil: si el patrón no es perfectamente consistente en las primeras filas, los resultados son impredecibles. Siempre revisá la columna completa después de usarlo.

---

## 4. Validación de datos

Hasta ahora hablamos de limpiar datos que ya están sucios. La validación de datos te ayuda a **prevenir** que se ensucien en primer lugar. Es especialmente útil cuando vos o alguien más va a seguir ingresando datos a la planilla después de tu análisis inicial.

### Crear una regla de validación

1. Seleccioná las celdas a validar.
2. *Datos → Validación de datos*.
3. En la pestaña *Configuración*, elegí el criterio:

| Tipo de validación | Cuándo usarla | Ejemplo |
|---|---|---|
| **Número entero** | Cantidad, edad, unidades | Entre 1 y 999 |
| **Decimal** | Precio, porcentaje | Mayor o igual que 0 |
| **Lista** | Categorías, regiones, estados | Norte, Sur, Este, Oeste |
| **Fecha** | Fechas de pedido | Entre 01/01/2024 y 31/12/2025 |
| **Longitud de texto** | Códigos de producto | Exactamente 4 caracteres |
| **Personalizada** | Cualquier lógica | `=Y(LARGO(A1)=4; ES NUMERO(A1))` |

4. En la pestaña *Mensaje de entrada*, escribí una ayuda para quien llene la celda (por ejemplo: "Ingresá el código de producto de 4 dígitos").
5. En la pestaña *Mensaje de error*, escribí qué mostrar cuando alguien ingresa algo inválido. Elegí el estilo *Grave* (no deja ingresar el dato) o *Advertencia* (permite pero avisa).

**Caso real.** Planilla de registro de ventas que usan los vendedores. Validación por lista en la columna Región: solo acepta "Norte", "Sur", "Este", "Oeste". Si un vendedor escribe "Nte" o "norte", Excel lo rechaza y muestra "Región inválida. Usá Norte, Sur, Este u Oeste". Te ahorraste cien errores de tipeo que después habría que corregir con `BUSCARX` y tablas de equivalencia.

### Validación personalizada

Cuando las opciones predefinidas no alcanzan, usás una fórmula.

**Ejemplo.** No permitir que la Fecha de Entrega sea anterior a la Fecha de Pedido:

```
=B2 >= A2
```

Donde A2 es Fecha de Pedido y B2 es Fecha de Entrega.

**Ejemplo.** Verificar que un código de producto tenga exactamente el formato "P" + tres dígitos:

```
=Y(LARGO(A1)=4; IZQUIERDA(A1; 1) = "P"; ES NUMERO(VALOR(EXTRAE(A1; 2; 3))))
```

---

## 5. Formato condicional para detectar anomalías

El formato condicional no es solo para hacer tableros bonitos. Es una herramienta de **detección de datos sospechosos**. Antes de calcular nada, aplicá estas tres reglas sistemáticamente:

### Valores duplicados

Como vimos antes. Aplicado a columnas de ID, revela registros repetidos en segundos.

### Barras de datos o escalas de color

Aplicadas a columnas numéricas, hacen que los outliers salten a la vista. En una columna de Importes, si 499 celdas tienen barras cortas y una tiene una barra que ocupa toda la celda, ese valor extremo merece ser investigado.

### Reglas personalizadas con fórmulas

Para detectar patrones específicos. Algunas recetas útiles:

**Fechas futuras** (imposibles si son fechas de pedido):
```
=Celda > HOY()
```
Formato: relleno rojo.

**Valores negativos donde no debería haberlos** (cantidad, precio):
```
=Y(Celda < 0; NO(ESBLANCO(Celda)))
```
Formato: texto rojo.

**Números almacenados como texto** (problema común post-importación):
```
=ES TEXTO(Celda)
```
Formato: relleno amarillo.

**Texto que contiene espacios al principio o al final**:
```
=O(IZQUIERDA(Celda; 1) = " "; DERECHA(Celda; 1) = " ")
```
Formato: relleno naranja.

---

## El flujo completo de limpieza

En la práctica, la limpieza no es una lista de tareas en orden fijo. Es un ciclo iterativo. Pero este orden suele ser eficiente:

```
1. Inspeccioná     → 2. Corregí tipos      → 3. Rellená vacíos
      ↑                                              ↓
6. Documentá        ← 5. Validá resultados  ← 4. Eliminá duplicados
```

Veamos cada paso con nuestro dataset de ventas de ejemplo:

**Paso 1: Inspeccioná.**
Abrís el archivo. Lo primero que ves: la columna Fecha tiene valores como "1/15/2025" y "2025-01-20" mezclados (formato inconsistente). La columna Importe tiene "N/A" en tres filas. La columna Región tiene "Norte", "norte" y "Nte" como valores distintos.

**Paso 2: Corregí tipos.**
- Seleccionás la columna Fecha, *Datos → Texto en columnas → Delimitados → Sin delimitador → Formato: Fecha (DMY)*. Esto fuerza a Excel a reinterpretar todas las celdas como fechas. Las que no pueda interpretar quedarán como texto, y las detectás con el formato condicional de `=ES TEXTO(celda)`.
- Para Importe, usás *Buscar y reemplazar* (`Ctrl + L`): reemplazás "N/A" por vacío. Después, seleccionás la columna y la formateás como Número.
- Para Región, usás *Buscar y reemplazar*: "norte" → "Norte", "Nte" → "Norte".

**Paso 3: Rellená vacíos.**
En la columna Importe, las tres filas que antes decían "N/A" ahora están vacías. ¿Qué hacer? Si tenés el dato original, lo recuperás. Si no, dependiendo del contexto: si son tres filas de 5,000, podés eliminarlas. Si son datos críticos y no podés eliminarlos, los imputás con la mediana de la región (técnica del Módulo 2).

**Paso 4: Eliminá duplicados.**
Seleccionás las columnas ID_Pedido, Fecha e ID_Cliente. Quitás duplicados. Excel reporta 0 duplicados encontrados — lo cual también es información valiosa: los IDs de pedido son únicos, podés confiar en eso para el resto del análisis.

**Paso 5: Validá.**
Aplicás formato condicional a la columna Importe: *Barras de datos*. Ves que hay un valor que duplica en barra al segundo más alto. Vas a esa fila: $95,000 en una venta de accesorios. ¿Es real? Llamás al vendedor y resulta que fue un error de carga: eran $9,500. Corregís.

**Paso 6: Documentá.**
En una hoja aparte llamada `Limpieza`, anotás cada cambio que hiciste:

| Columna | Problema | Acción | Filas afectadas |
|---|---|---|---|
| Fecha | Formatos inconsistentes | Texto en columnas para reinterpretar | 3 |
| Importe | "N/A" como texto | Reemplazado por vacío, luego imputado con mediana | 3 |
| Región | Inconsistencias de tipeo | Reemplazo masivo | 14 |
| Importe | Outlier ($95,000) | Corregido a $9,500 tras verificar | 1 |

Cuando tu gerente te pregunte dentro de tres meses "¿por qué esta venta dice 9500 y en el sistema dice 95000?", vos tenés la respuesta documentada. La trazabilidad es parte del trabajo del analista.

---

## 🔧 Verificación

Tomá el siguiente dataset sucio y limpialo completamente:

| ID | Fecha | Cliente | Producto | Cant | Precio |
|---|---|---|---|---|---|
| 001 | 01/15/2025 | Juan Pérez | Notebook | 1 | 1200 |
| 002 | 2025-01-15 | juan pérez | notebook | 1 | 1200 |
| 003 | 01/16/2025 | María Gómez | Monitor |  | 450 |
| 004 | 01/16/2025 | Maria Gomez | Monitor | 2 | 450 |
| 005 | 01/17/2025 | Carlos Ruiz | Teclado | -1 | 50 |
| 006 | 13/01/2025 | Carlos Ruiz | N/A | 3 | 50 |

Tareas:
1. Identificá todos los problemas (hay al menos 8).
2. Corregilos uno por uno, documentando cada cambio.
3. Al terminar, ¿cuántas filas quedan? ¿Por qué eliminaste las que eliminaste?
4. Escribí una nota de 3 líneas para tu gerente explicando qué estaba sucio y qué hiciste.

Si al terminar tu dataset tiene tipos de datos consistentes, fechas válidas, sin duplicados ni inconsistencias de texto, y está todo documentado, estás listo para seguir.

---

En la próxima sección vas a aprovechar esta limpieza para hacer análisis estadístico con el complemento Analysis ToolPak y funciones nativas de Excel. Porque los datos limpios son la base, pero lo que importa es lo que podés extraer de ellos.

---

⬅ [Anterior: 13.2 Fórmulas esenciales del analista](02-formulas-esenciales-del-analista.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.4 Análisis estadístico en Excel](04-analisis-estadistico-en-excel.md)

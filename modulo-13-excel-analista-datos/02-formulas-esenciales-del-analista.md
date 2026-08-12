# 13.2: Fórmulas esenciales del analista

Si las tablas dinámicas son la artillería pesada de Excel para analizar datos, las fórmulas son el bisturí. Con una tabla dinámica respondés "¿cuánto vendió cada región?" en segundos. Pero cuando necesitás cruzar datos de dos tablas distintas, validar si un valor cumple cierta condición o extraer el mes de una fecha, necesitás fórmulas.

En esta sección vas a aprender las fórmulas que un analista de datos usa todos los días. Las organicé en cinco familias: búsqueda y referencia, lógica, texto, fecha y agregación condicional. No pretendo que memorices la sintaxis de cada una — para eso está Google. Sí pretendo que sepas **qué existe** y **cuándo usarlo**. El resto es práctica.

```mermaid
mindmap
  root((Fórmulas del<br/>analista en Excel))
    Búsqueda y referencia
      BUSCARX
      INDICE + COINCIDIR
      BUSCARV
    Lógica
      SI
      Y / O
      SI.ERROR
    Texto
      CONCAT
      IZQUIERDA / DERECHA
      ESPACIOS
    Fecha y hora
      HOY
      DIAS.LAB
      SIFECHA
    Agregación condicional
      SUMAR.SI.CONJUNTO
      CONTAR.SI.CONJUNTO
      PROMEDIO.SI.CONJUNTO
```

> ⬅ [Anterior: 13.1 Tablas dinámicas](01-tablas-dinamicas.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.3 Limpieza de datos en Excel](03-limpieza-de-datos-en-excel.md)

---

## 1. Búsqueda y referencia: traer datos de otro lado

El 90% del trabajo de un analista en Excel es conectar información que vive en distintos lugares. Tenés una tabla de ventas con código de producto, y en otra hoja tenés la tabla de productos con nombre, categoría y precio de costo. Necesitás traer el precio de costo a la tabla de ventas para calcular el margen. Para eso existen las funciones de búsqueda.

### BUSCARX (XLOOKUP) — la función definitiva de búsqueda

Durante décadas, los analistas sufrieron con `BUSCARV`, que solo buscaba hacia la derecha, requería contar columnas a mano y rompía si insertabas una columna. En 2019, Microsoft lanzó `BUSCARX` y el mundo fue un lugar mejor.

**Sintaxis:**
```
=BUSCARX(valor_buscado; rango_busqueda; rango_resultado; [si_no_encontrado]; [modo_coincidencia]; [modo_busqueda])
```

Los tres primeros argumentos son obligatorios; los últimos tres, opcionales.

**Ejemplo.** En la hoja `Productos`, la columna A tiene códigos (`P001`, `P002`...) y la columna C tiene el costo unitario. En tu hoja de `Ventas`, la columna D tiene el código de producto vendido. Querés traer el costo:

```
=BUSCARX(D2; Productos!A:A; Productos!C:C; "No encontrado")
```

Esto busca el valor de `D2` en la columna A de Productos y devuelve el valor correspondiente de la columna C. Si no encuentra el código, devuelve "No encontrado". Sin contar columnas, sin limitación de dirección.

**Comparación con BUSCARV:**

| Característica | BUSCARV | BUSCARX |
|---|---|---|
| Dirección de búsqueda | Solo hacia la derecha | Izquierda o derecha, indistinto |
| Insertar columnas | Rompe la referencia numérica | No afecta |
| Valor por defecto si no encuentra | `#N/A` (hay que envolver en `SI.ERROR`) | Se configura en el cuarto argumento |
| Modo de coincidencia | Exacta o aproximada, con un solo argumento ambiguo | Exacta, comodín, aproximada — claramente separadas |
| Devolver múltiples columnas | No | Sí, con un solo `BUSCARX` |
| Búsqueda desde abajo | No | Sí, con el último argumento |

**Pero ojo:** `BUSCARX` solo está disponible en Excel 2021 y posteriores, y en Microsoft 365. Si tu empresa usa Excel 2019 o anterior, vas a necesitar `INDICE + COINCIDIR` (que igual es más potente que `BUSCARV`, así que no perdés nada aprendiéndola).

### INDICE + COINCIDIR

Es la combinación clásica y sigue siendo excelente. `COINCIDIR` encuentra la posición de un valor en un rango, e `INDICE` devuelve el valor en esa posición.

**Sintaxis:**
```
=INDICE(rango_resultado; COINCIDIR(valor_buscado; rango_busqueda; 0))
```

El `0` al final de `COINCIDIR` indica coincidencia exacta (como el `FALSE` de `BUSCARV`).

**Ejemplo.** Mismo caso que antes:

```
=INDICE(Productos!C:C; COINCIDIR(D2; Productos!A:A; 0))
```

`COINCIDIR(D2; Productos!A:A; 0)` devuelve, digamos, `5`, porque `P001` está en la fila 5. `INDICE(Productos!C:C; 5)` devuelve el valor de C5, o sea el costo.

**Ventajas sobre BUSCARV:**
- Buscás en cualquier dirección (no solo izquierda a derecha).
- No usa números de columna fijos; si insertás columnas, la fórmula sigue funcionando.
- Es marginalmente más rápida en datasets muy grandes.

**Ventajas sobre BUSCARX:**
- Funciona en cualquier versión de Excel de los últimos 15 años.
- Te obliga a entender la estructura de los datos, lo cual te hace mejor analista.

### BUSCARV (VLOOKUP) — para sobrevivir en código heredado

Aunque ya no deberías usarla para trabajo nuevo, vas a encontrarte con `BUSCARV` en planillas de otras personas constantemente. Conocerla es cuestión de supervivencia profesional.

```
=BUSCARV(valor_buscado; rango_tabla; num_columna; [ordenado])
```

El cuarto argumento casi siempre debe ser `FALSO` (coincidencia exacta). Si lo dejás en blanco o ponés `VERDADERO`, Excel asume que los datos están ordenados y hace una búsqueda aproximada — lo cual produce resultados incorrectos si no entendés lo que estás haciendo.

**Limitaciones insalvables de BUSCARV:**
- La columna de búsqueda **tiene que ser la primera** del rango. Si tus códigos de producto están en la columna D y el nombre en la A, `BUSCARV` no puede hacer nada.
- Si insertás una columna en el rango, el `num_columna` queda apuntando a la columna equivocada. La fórmula no se actualiza.
- Solo puede devolver una columna por llamada.

---

## 2. Lógica: decidir basado en condiciones

### SI (IF)

La fórmula condicional más básica y más usada.

```
=SI(condicion; valor_si_verdadero; valor_si_falso)
```

**Ejemplo.** Tenés una columna de Importe y querés clasificar cada venta como "Mayorista" (≥ $1000) o "Minorista" (< $1000):

```
=SI(F2 >= 1000; "Mayorista"; "Minorista")
```

**SI anidado.** A veces necesitás más de dos resultados posibles:

```
=SI(F2 >= 5000; "Premium"; SI(F2 >= 1000; "Mayorista"; "Minorista"))
```

Esto evalúa en orden: si es ≥ 5000, devuelve "Premium"; si no, evalúa si es ≥ 1000 y devuelve "Mayorista"; si no, "Minorista".

Para más de 3 o 4 condiciones, los `SI` anidados se vuelven ilegibles. En esos casos usá `BUSCARX` con el modo de coincidencia aproximada (`-1` o `1`) o una tabla de referencia aparte. O mejor: armá una tabla de categorización en otra hoja y usá `BUSCARX` para buscar el rango.

### Y (AND) y O (OR)

Combinan múltiples condiciones lógicas dentro de un `SI`.

```
=SI(Y(F2 >= 1000; E2 = "Electrónica"); "Electrónica mayorista"; "Estándar")
```

Esto devuelve "Electrónica mayorista" solo cuando el importe es ≥ 1000 **y** la categoría es Electrónica. Si falla cualquiera de las dos, devuelve "Estándar".

```
=SI(O(B2 = "Norte"; B2 = "Sur"); "Nacional"; "Internacional")
```

Devuelve "Nacional" si la región es Norte **o** Sur. Cualquiera de las dos alcanza.

### SI.ERROR (IFERROR)

En análisis de datos, los errores (`#N/A`, `#DIV/0!`, `#VALOR!`) son inevitables. Pero presentarle una celda con `#N/A` a tu gerente es inaceptable. `SI.ERROR` captura cualquier error y lo reemplaza con un valor limpio.

```
=SI.ERROR(BUSCARX(D2; Productos!A:A; Productos!C:C); "Sin costo")
```

Si `D2` contiene un código de producto que no existe en la tabla Productos, en vez de `#N/A`, la celda muestra "Sin costo". También podés usar `0`, `""` (texto vacío), o cualquier valor que tenga sentido en tu contexto.

---

## 3. Texto: manipular y limpiar strings

En el mundo real, los datos vienen sucios. Nombres con espacios de más, códigos que mezclan letras y números, fechas almacenadas como texto. Las funciones de texto te ayudan a domar el caos.

### CONCAT y UNIRCADENAS

Unen dos o más cadenas de texto.

```
=CONCAT(B2; " "; C2)
```

Si B2 contiene "Laura" y C2 contiene "González", el resultado es "Laura González".

`UNIRCADENAS` es la versión moderna (Excel 2019+) que permite especificar un delimitador para múltiples celdas:

```
=UNIRCADENAS(", "; VERDADERO; B2:E2)
```

Esto une el contenido de B2 a E2 separado por coma y espacio, ignorando celdas vacías si el segundo argumento es `VERDADERO`. Ideal para concatenar etiquetas de un reporte.

### IZQUIERDA, DERECHA y EXTRAE

Extraen partes de un texto.

```
=IZQUIERDA(A2; 4)     → Extrae los primeros 4 caracteres
=DERECHA(A2; 3)       → Extrae los últimos 3 caracteres
=EXTRAE(A2; 5; 2)     → Extrae 2 caracteres empezando en la posición 5
```

**Caso concreto.** Tenés una columna con códigos de producto tipo `P001-Norte-2025`. Necesitás extraer solo la región (lo que está entre los guiones):

```
=EXTRAE(A2; ENCONTRAR("-"; A2) + 1; ENCONTRAR("-"; A2; ENCONTRAR("-"; A2) + 1) - ENCONTRAR("-"; A2) - 1)
```

Es intimidante, sí. Pero descomponela: el primer `ENCONTRAR` halla la posición del primer guión; `EXTRAE` toma desde un carácter después de ese guión, y la cantidad de caracteres es la diferencia entre la posición del segundo guión y el primero menos uno. Con práctica, este tipo de manipulaciones se vuelven naturales.

### ESPACIOS (TRIM)

Elimina espacios sobrantes: al principio, al final, y múltiples espacios entre palabras. Los datos que vienen de sistemas legacy, de PDFs copiados a mano o de formularios web casi siempre tienen espacios de más.

```
=ESPACIOS(A2)
```

"  Laura    González  " → "Laura González"

Esta función es tan importante que muchos analistas la aplican **siempre** a cualquier columna de texto que venga de una fuente externa, por las dudas.

### TEXTO (TEXT)

Convierte números y fechas en texto con un formato específico.

```
=TEXTO(FECHA(2025; 1; 15); "mmmm aaaa")     → "enero 2025"
=TEXTO(1234.5; "$#,##0.00")                  → "$1,234.50"
=TEXTO(0.15; "0.0%")                         → "15.0%"
```

Es muy útil para concatenar números o fechas dentro de un texto sin que pierdan el formato:

```
="Las ventas de " & TEXTO(F2; "$#,##0") & " superaron el objetivo"
```

---

## 4. Fecha y hora: trabajar con el calendario

Las fechas en Excel son números. El 1 de enero de 1900 es el día 1; el 2 de enero es el día 2, y así. Esta decisión de diseño — que lleva más de 40 años — significa que podés sumar y restar fechas como si fueran números, pero también significa que tenés que usar funciones específicas para extraer componentes como el mes o el día de la semana.

### HOY (TODAY) y AHORA (NOW)

```
=HOY()     → 11/08/2026 (fecha actual, sin hora)
=AHORA()   → 11/08/2026 14:35 (fecha y hora actual)
```

Se actualizan cada vez que la hoja se recalcula. No llevan argumentos, pero llevan los paréntesis vacíos obligatorios.

**Caso analista.** Para calcular la antigüedad de un cliente desde su fecha de alta:

```
=HOY() - B2     → devuelve días transcurridos (formatealo como número)
=REDONDEAR((HOY() - B2) / 365; 1)    → antigüedad en años, con un decimal
```

### DIAS.LAB (NETWORKDAYS)

Calcula días hábiles entre dos fechas, excluyendo fines de semana y feriados que vos especifiques.

```
=DIAS.LAB(fecha_inicio; fecha_fin; [feriados])
```

**Ejemplo.** Un pedido se creó el 1 de agosto y se entregó el 15 de agosto. ¿Cuántos días hábiles tomó?

```
=DIAS.LAB(FECHA(2025; 8; 1); FECHA(2025; 8; 15))
```

Si agosto de 2025 tiene 10 días de sábado y domingo entre esas fechas, el resultado es 11 (15 días totales − 4 días de fin de semana).

Si además hay feriados el 6 y el 15 de agosto, agregalos en un rango aparte y pasalo como tercer argumento:

```
=DIAS.LAB(FECHA(2025; 8; 1); FECHA(2025; 8; 15); G2:G3)
```

### SIFECHA (DATEDIF)

Calcula la diferencia entre dos fechas en años, meses o días. Es una función no documentada de Excel (no aparece en el autocompletado), pero funciona perfectamente desde hace décadas.

```
=SIFECHA(fecha_inicio; fecha_fin; unidad)
```

Donde `unidad` puede ser `"Y"` (años completos), `"M"` (meses completos), `"D"` (días), `"YM"` (meses sobrantes después de años completos, ignorando días y años), `"MD"` (días sobrantes ignorando meses y años).

**Ejemplo.** Antigüedad exacta:
```
=SIFECHA(B2; HOY(); "Y") & " años, " & SIFECHA(B2; HOY(); "YM") & " meses"
```

Si B2 es `15/03/2021` y hoy es `11/08/2026`, el resultado es `"5 años, 4 meses"`.

### MES, AÑO, DIASEM

Extraen componentes de una fecha para usar en tablas dinámicas o fórmulas condicionales.

```
=MES(B2)      → 8  (agosto)
=AÑO(B2)      → 2025
=DIASEM(B2)   → 1 a 7 (domingo a sábado por defecto; configurable con segundo argumento)
```

---

## 5. Agregación condicional: sumar, contar y promediar con criterios

Imaginate este escenario: tenés 20,000 filas de ventas y querés saber el total vendido por Laura en la región Norte durante enero. Con `SUMAR.SI.CONJUNTO` lo resolvés en una celda, sin tabla dinámica, sin filtros manuales.

### SUMAR.SI (SUMIF) y SUMAR.SI.CONJUNTO (SUMIFS)

`SUMAR.SI` suma los valores que cumplen **un** criterio. `SUMAR.SI.CONJUNTO` suma los que cumplen **varios** criterios simultáneamente.

```
=SUMAR.SI(rango_criterio; criterio; rango_suma)
=SUMAR.SI.CONJUNTO(rango_suma; rango_criterio1; criterio1; rango_criterio2; criterio2; ...)
```

**Ojo con el orden de los argumentos.** En `SUMAR.SI`, el rango a sumar va al final. En `SUMAR.SI.CONJUNTO`, el rango a sumar va **al principio**. Esto es confuso al principio, pero tiene sentido: `SUMAR.SI.CONJUNTO` acepta pares ilimitados de rango_criterio + criterio, y poner el rango_suma primero evita ambigüedades.

**Ejemplo.** Total de ventas de Laura en la región Norte durante enero de 2025:

```
=SUMAR.SI.CONJUNTO(F:F; C:C; "Laura"; B:B; "Norte"; A:A; ">=" & FECHA(2025;1;1); A:A; "<=" & FECHA(2025;1;31))
```

Donde A es Fecha, B es Región, C es Vendedor y F es Importe.

**Criterios útiles que deberías conocer:**

| Criterio | Significado | Ejemplo |
|---|---|---|
| `"Electrónica"` | Coincidencia exacta | Categoría = "Electrónica" |
| `">=1000"` | Mayor o igual a 1000 | Importe ≥ 1000 |
| `"<>Norte"` | Distinto de "Norte" | Región ≠ "Norte" |
| `"*Laura*"` | Contiene "Laura" | Nombre contiene "Laura" |
| `">=" & FECHA(...)` | Fecha mayor o igual | Ventas desde cierta fecha |

### CONTAR.SI (COUNTIF) y CONTAR.SI.CONJUNTO (COUNTIFS)

Idéntica lógica que `SUMAR.SI`, pero para contar.

```
=CONTAR.SI(rango; criterio)
=CONTAR.SI.CONJUNTO(rango1; criterio1; rango2; criterio2; ...)
```

**Ejemplo.** ¿Cuántos pedidos de más de $2000 hubo en la región Sur?

```
=CONTAR.SI.CONJUNTO(F:F; ">2000"; B:B; "Sur")
```

### PROMEDIO.SI (AVERAGEIF) y PROMEDIO.SI.CONJUNTO (AVERAGEIFS)

Promedian valores que cumplen los criterios.

```
=PROMEDIO.SI.CONJUNTO(rango_promedio; rango_criterio1; criterio1; ...)
```

**Ejemplo.** Ticket promedio de ventas de Electrónica en cada región:

```
=PROMEDIO.SI.CONJUNTO(F:F; E:E; "Electrónica"; B:B; "Norte")
```

Esta fórmula responde una pregunta de negocio específica en una sola línea: ¿cuánto gasta en promedio un cliente cuando compra electrónica en el Norte?

---

## Las fórmulas no viven solas: combinarlas es el verdadero poder

Una sola fórmula aislada resuelve poco. El verdadero poder aparece cuando las combinás. Veamos un caso completo.

**Escenario.** Tenés una tabla de `Pedidos` con Fecha, ID_Cliente e Importe, y una tabla de `Clientes` con ID_Cliente, Nombre y Fecha_Alta. Necesitás una columna en `Pedidos` que diga si el cliente es "Nuevo" (menos de 6 meses desde su alta) o "Recurrente" (6 meses o más), calculado en la fecha del pedido.

```
=SI(SIFECHA(BUSCARX(B2; Clientes!A:A; Clientes!C:C); A2; "M") < 6; "Nuevo"; "Recurrente")
```

Capas de la fórmula de adentro hacia afuera:
1. `BUSCARX(...)` trae la Fecha_Alta del cliente desde la tabla Clientes.
2. `SIFECHA(...; "M")` calcula cuántos meses pasaron entre el alta y la fecha del pedido.
3. `SI(... < 6; ... ; ...)` clasifica en Nuevo o Recurrente.

En una sola fórmula combinaste búsqueda, fecha y lógica. Así es como un analista exprime Excel de verdad.

---

## 🔧 Verificación

Para confirmar que internalizaste esta sección, resolvé estos ejercicios con el dataset de ejemplo:

1. Usá `BUSCARX` para traer el costo unitario de cada producto desde una tabla `Productos` en otra hoja.
2. Calculá una columna "Margen $" como `Importe - (Cantidad * Costo unitario)` usando el costo que trajiste.
3. Clasificá cada venta con `SI` anidado: ≥$5000 = "Grande", ≥$1000 = "Mediana", <$1000 = "Chica".
4. Usá `SUMAR.SI.CONJUNTO` para obtener el total de ventas de Electrónica de Laura en enero, sin necesidad de tabla dinámica.
5. Calculá la antigüedad exacta en años y meses de cada cliente usando `SIFECHA`.

Si alguna fórmula te devuelve `#N/A` o `#DIV/0!`, envolvémela en `SI.ERROR` para limpiar la salida y preguntate por qué se produjo el error — entender la causa es más importante que ocultarla.

---

⬅ [Anterior: 13.1 Tablas dinámicas](01-tablas-dinamicas.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.3 Limpieza de datos en Excel](03-limpieza-de-datos-en-excel.md)

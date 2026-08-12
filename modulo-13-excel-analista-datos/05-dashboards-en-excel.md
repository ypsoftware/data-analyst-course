# 13.5: Dashboards en Excel

Un dashboard es un panel visual que concentra la información más importante sobre un negocio en un solo lugar. No es una colección de gráficos bonitos; es una herramienta de decisión. Un buen dashboard te dice en 10 segundos si las cosas van bien, dónde está el problema y qué requiere tu atención.

En los módulos 11 y 12 aprendiste a elegir el gráfico correcto y a diseñarlo para que comunique con claridad. Ahora vas a aplicar todo eso dentro de Excel, combinando tablas dinámicas, gráficos dinámicos, segmentadores y principios de diseño para construir dashboards que tu gerente quiera mirar — y no solo mirar, sino usar para decidir.

> ⬅ [Anterior: 13.4 Análisis estadístico en Excel](04-analisis-estadistico-en-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.6 Práctica: proyecto integral en Excel](06-practica-proyecto-integral-excel.md)

---

## Los 6 principios del dashboard efectivo

Antes de tocar Excel, definamos qué hace que un dashboard funcione. Estos principios vienen de Knaflic y Tufte, aplicados al contexto concreto de una planilla:

| Principio | Qué significa en Excel |
|---|---|
| **1. Una sola página.** | El dashboard cabe en una pantalla, sin scroll. Si necesitás hacer scroll, dividilo en dos dashboards. |
| **2. Jerarquía visual clara.** | Los números más importantes son los más grandes y están arriba a la izquierda. |
| **3. Menos de 10 elementos visuales.** | KPI principales + 2 o 3 gráficos de apoyo. Si metés 20 gráficos, no se ve nada. |
| **4. Sin clutter.** | Sin bordes de gráfico, sin líneas de cuadrícula innecesarias, sin colores de fondo estridentes. |
| **5. Un solo foco de color.** | Gris para todo lo que es contexto; un solo color (azul, naranja) para lo que requiere atención. |
| **6. Interactividad para explorar.** | Segmentadores y filtros que permitan cambiar la vista sin salir del dashboard. |

Si tu dashboard no cumple estos seis principios, no es un dashboard: es un collage.

---

## Componentes de un dashboard en Excel

Un dashboard ejecutivo se construye con cuatro piezas que ya conocés:

| Componente | Rol en el dashboard |
|---|---|
| **Tablas dinámicas** | Motor de cálculo. Procesan los datos fuente y generan los resúmenes que alimentan los gráficos. El usuario nunca las ve directamente. |
| **Gráficos dinámicos** | Visualización de los datos resumidos. Se actualizan automáticamente al cambiar los filtros. |
| **Segmentadores de datos (Slicers)** | Botones interactivos que filtran todo el dashboard. Un clic en "Electrónica" y todos los gráficos se actualizan. |
| **Línea de tiempo (Timeline)** | Un slicer especializado para fechas. Permite filtrar por mes, trimestre o año con un control visual. |

La arquitectura típica es: **datos fuente (ocultos) → tablas dinámicas (ocultas o en hoja separada) → gráficos dinámicos (en el dashboard) → segmentadores (en el dashboard)**. El usuario interactúa solo con los gráficos y los segmentadores.

---

## Construcción paso a paso

Vamos a construir juntos un dashboard de ventas para una cadena de tiendas. Dataset: 20,000 filas con Fecha, Tienda, Región, Categoría, Producto, Vendedor, Cantidad, Importe y Costo.

### Paso 1: Preparar las tablas dinámicas

El dashboard muestra cuatro cosas: (a) ingresos totales del mes, (b) top 5 productos, (c) ventas por región y (d) evolución mensual.

Creás **tres tablas dinámicas**, cada una en una hoja separada que después ocultás. Las llamás `data_KPI`, `data_ranking` y `data_tendencia`.

**Tabla 1 (`data_KPI`): Ingresos del mes**
- Filtros: Fecha (este mes), Región, Categoría
- Valores: Suma de Importe

Esta tabla es un solo número. Sirve para mostrar el KPI principal en grande.

**Tabla 2 (`data_ranking`): Top productos**
- Filas: Producto
- Valores: Suma de Importe
- Ordenás por Importe descendente y mostrás solo los primeros 5

**Tabla 3 (`data_tendencia`): Ventas mensuales**
- Filas: Fecha (agrupada por Mes)
- Valores: Suma de Importe

### Paso 2: Insertar gráficos dinámicos

Seleccionás cada tabla dinámica y creás su gráfico asociado:

- `data_ranking` → **Gráfico de barras horizontal.** Las barras horizontales son mejores que las verticales cuando las etiquetas (nombres de productos) son largas.
- `data_tendencia` → **Gráfico de líneas.** La línea es el gráfico natural para evolución temporal.

Para los KPI principales (ingresos del mes), no uses gráfico: usá texto directo. Una celda grande con el número formateado en negrita, cuerpo 24pt, con un pequeño texto arriba que diga "Ingresos este mes". Recordá el principio de Knaflic: si solo tenés un número que comunicar, usá texto. No encierres un solo número en un gráfico de torta o en una barra solitaria.

**Crear un gráfico dinámico:**
1. Clic en la tabla dinámica.
2. *Insertar → Gráfico dinámico* (o `Alt + F1` para el gráfico por defecto).
3. Elegí el tipo adecuado según los datos y la pregunta.

**Personalizar el gráfico:**
- **Eliminá** el borde del gráfico, las líneas de cuadrícula y la leyenda si el gráfico tiene una sola serie (es obvio qué representa).
- **Etiquetas de eje:** aumentá el tamaño a por lo menos 9pt. Si el texto no entra, rotalo 0° y acortalo ("Ene", "Feb", "Mar").
- **Color de serie:** gris medio para las barras del ranking. La barra del producto #1, en azul.

### Paso 3: Conectar los segmentadores

Acá está la magia del dashboard interactivo. Insertás **tres segmentadores** para filtrar Región, Categoría y Tienda. Pero en vez de asociarlos a una sola tabla dinámica, los conectás a **todas las tablas dinámicas del dashboard**. Así, un clic en "Electrónica" actualiza el KPI, el ranking y la tendencia al mismo tiempo.

**Procedimiento:**
1. Seleccionás la tabla dinámica `data_KPI`.
2. *Análisis de tabla dinámica → Insertar segmentación de datos*.
3. Elegís Región y Categoría. Aceptar.
4. Repetís para Tienda (si querés granularidad fina).
5. Ahora, clic derecho en cada segmentador → *Conexiones de informe*.
6. Marcás las tres tablas dinámicas (`data_KPI`, `data_ranking`, `data_tendencia`).
7. Aceptar.

Probá: hacé clic en "Norte" en el segmentador de Región. El KPI cambia a las ventas del Norte, el ranking se reordena con los productos más vendidos en el Norte, y la línea de tendencia muestra solo la evolución del Norte.

### Paso 4: Insertar la línea de tiempo

Para filtrar por fecha de forma visual:

1. Seleccioná cualquier tabla dinámica que use Fecha.
2. *Análisis de tabla dinámica → Insertar línea de tiempo*.
3. Elegí el campo Fecha.
4. Conectala a las tres tablas dinámicas igual que los segmentadores.

Ahora podés seleccionar meses individuales o arrastrar para abarcar un rango. Si querés ver solo el primer trimestre, arrastrás de enero a marzo.

### Paso 5: Organizar el dashboard en una hoja

Ahora viene el diseño. Creás una hoja nueva llamada `Dashboard` y traés todo:

- **Arriba a la izquierda:** el KPI principal (Ingresos del mes), en texto grande.
- **A la derecha del KPI:** dos o tres KPIs secundarios (Cantidad de pedidos, Ticket promedio, Margen %), en texto mediano.
- **Mitad izquierda:** gráfico de tendencia mensual (línea). Es el que más espacio ocupa porque muestra evolución, que es lo más informativo.
- **Mitad derecha:** gráfico de ranking de productos (barras horizontales).
- **Arriba o a la derecha de todo:** los segmentadores, en una fila horizontal prolija.

**Ajustes de diseño:**
- Desactivá las líneas de cuadrícula de la hoja: *Vista → desmarcar Líneas de cuadrícula*.
- Ocultá las cintas de encabezado de fila y columna si no son necesarias.
- El fondo de toda la hoja: blanco o gris muy claro (#F2F2F2).
- No uses bordes de celda visibles. Agrupá visualmente con espacio en blanco.
- La paleta de colores del dashboard: un solo color de acento (elegí el azul corporativo de la empresa, o azul medio #4472C4 si no hay branding definido).

**Tip para segmentadores prolijos:**
- Ajustá el tamaño para que muestren 6 botones por columna.
- En *Opciones de segmentador*, desmarcá *Mostrar encabezado* si ya es obvio qué filtran.
- Ponelos todos en la misma fila horizontal, en la parte superior del dashboard.

### Paso 6: Blindar el dashboard

El dashboard está terminado. Pero si alguien selecciona un gráfico y lo arrastra sin querer, o borra un segmentador, se rompe todo. Protegé la hoja:

1. *Revisar → Proteger hoja*.
2. Marcá todas las opciones de "permitir": *Seleccionar celdas bloqueadas*, *Seleccionar celdas desbloqueadas*, *Usar segmentadores de datos*, *Editar objetos*.
3. Poné una contraseña (o no, si la cultura de la empresa no lo requiere).
4. Aceptar.

Ahora los usuarios pueden hacer clic en los segmentadores y ver los gráficos, pero no pueden modificar el diseño ni borrar nada accidentalmente. Si necesitás hacer cambios, desprotegé, editá y volvé a proteger.

---

## Más allá del dashboard básico: técnicas avanzadas

### KPI dinámico con comparación período anterior

Que el dashboard diga "Ingresos: $245,000" está bien. Pero que diga "Ingresos: $245,000 ↑ 8.3% vs mes anterior" es mucho mejor. El contexto temporal le da significado al número.

**Cómo hacerlo:**

1. Agregá una segunda tabla dinámica oculta (`data_KPI_prev`) que esté filtrada por el mes anterior en lugar del actual.
2. En el dashboard, usá una fórmula que divida el KPI actual por el anterior:

```
=SI.ERROR(data_KPI!B3 / data_KPI_prev!B3 - 1; "")
```

3. Formateá como porcentaje con flecha de tendencia usando formato condicional.

**Formato condicional con íconos de tendencia:**
- Seleccioná la celda del porcentaje.
- *Inicio → Formato condicional → Conjuntos de íconos → 3 flechas (de color)*.
- Por defecto, los umbrales están en 67% y 33%. Eso sirve para algunos casos, pero para variaciones intermensuales ajustalos a, digamos, 5% y 0%: verde arriba si >5%, amarillo si entre 0 y 5%, rojo abajo si <0%.

### Sparklines para micro-tendencias

Los minigráficos (sparklines) son gráficos del tamaño de una celda que muestran la tendencia en miniatura. Son perfectos para tablas donde querés que cada fila tenga su propia mini-evolución.

**Ejemplo.** Tenés una tabla de ventas por producto por mes (12 columnas, una por mes). En la última columna insertás un sparkline que muestre la tendencia de cada producto:

1. Seleccioná la celda donde va el sparkline.
2. *Insertar → Minigráfico de línea*.
3. Rango de datos: los 12 meses de ese producto.
4. Arrastrá hacia abajo para todos los productos.

Ahora, de un vistazo, ves qué productos están subiendo y cuáles bajando, sin necesidad de abrir un gráfico aparte.

### Gráfico de velocímetro (gauge chart) — con precaución

El velocímetro es popular en dashboards ejecutivos porque imita el tablero de un auto: una aguja que va del rojo al verde, con el valor actual en el centro. Es visualmente atractivo, pero **viola el principio de tinta proporcional**: un velocímetro ocupa 10 veces más espacio que un número para comunicar la misma información, y la aguja no es proporcional al dato.

Si tu gerencia insiste en velocímetros (porque "así se ven profesionales"), usalos con moderación: uno solo para el KPI principal, nunca para todos. Construirlo en Excel requiere combinar un gráfico de anillo con un gráfico de dispersión — hay plantillas para esto, pero es más trabajo del que parece. Mi recomendación: un número grande con una flecha de tendencia al lado comunica más rápido, ocupa menos y no miente.

---

## El diseño es el mensaje

Volvé a leer esta frase de Knaflic: **"Si parece complicado, la gente asume que va a ser difícil de entender y directamente no lo intenta."** Esto aplica perfectamente a los dashboards.

Un dashboard de Excel con fondo gris corporativo, bordes de gráfico visibles, leyendas por todas partes, colores brillantes en cada serie y números hasta el último decimal no informa: intimida. En cambio, un dashboard limpio, con espacio en blanco, una sola idea por gráfico y un color de acento que señala lo importante invita a explorar.

**Checklist de autocrítica antes de dar por terminado un dashboard:**

- [ ] Si entrecierro los ojos, ¿sé dónde mirar primero?
- [ ] ¿Cada gráfico cuenta una sola historia, o intenta contar tres a la vez?
- [ ] ¿Podría eliminar el 50% de los elementos (bordes, leyendas, líneas de cuadrícula) sin perder información?
- [ ] ¿Los títulos de los gráficos son descriptivos o declarativos? "Ventas por mes" es descriptivo. "Las ventas vienen cayendo desde marzo" es declarativo y más útil.
- [ ] ¿Los segmentadores son fáciles de encontrar y usar?
- [ ] ¿El dashboard se entiende sin que yo esté presente para explicarlo?
- [ ] ¿Hay un llamado a la acción implícito? Si el KPI está en rojo, ¿es obvio para el gerente que debe actuar?

**Contraejemplo — el dashboard que parece bueno pero no lo es.** Un analista construye un dashboard con 8 gráficos: ventas por región, por categoría, por vendedor, por método de pago, por hora del día, un mapa, una torta de participación y una tabla de 15 filas con el detalle de cada pedido del mes. Cada gráfico individualmente está bien diseñado — sin bordes, colores consistentes, títulos declarativos. El problema no está en el diseño de cada pieza, está en la cantidad: viola el principio de "menos de 10 elementos visuales" apenas por el límite, y sobre todo no tiene **un solo punto focal**. Un gerente que lo abre no sabe si mirar primero el mapa o la torta. El test de los 30 segundos falla: nadie puede decir "cómo le está yendo al negocio" mirando ocho historias distintas a la vez. La corrección no es rediseñar los gráficos — ya están bien — es **elegir cuáles sobran**. De los 8, quedate con los 3 que responden la pregunta que más le importa a quien va a mirar el dashboard esta semana, y mové el resto a una segunda hoja de "detalle" que solo se consulta si hace falta profundizar.

---

## 🔧 Verificación

Construí un dashboard completo con el dataset de ventas de 20,000 filas:

1. Creá tres tablas dinámicas ocultas que alimenten el dashboard.
2. Insertá al menos dos gráficos dinámicos: uno de tendencia (línea) y uno de ranking (barras).
3. Agregá tres segmentadores conectados a todas las tablas dinámicas.
4. Mostrá al menos dos KPIs en texto grande con comparación vs. período anterior.
5. Aplicá los seis principios del dashboard efectivo.
6. Blindá el dashboard protegiendo la hoja.

El criterio de calidad es este: mostrale tu dashboard a alguien que no conozca el dataset. Si en 30 segundos puede decirte (a) cómo le está yendo al negocio este mes y (b) qué producto o región merece más atención, tu dashboard funciona. Si necesita más de 30 segundos o te hace más de dos preguntas de aclaración, iterá sobre el diseño.

---

En la próxima sección ponés todo junto: un proyecto integral donde recibís datos sucios, los limpiás, los analizás, armás visualizaciones y un dashboard, y escribís recomendaciones de negocio. Es lo más cercano a un día real de trabajo como analista.

---

⬅ [Anterior: 13.4 Análisis estadístico en Excel](04-analisis-estadistico-en-excel.md) &nbsp; | &nbsp; ▶ [Siguiente: 13.6 Práctica: proyecto integral en Excel](06-practica-proyecto-integral-excel.md)

# 13.6: 🔧 Práctica: proyecto integral en Excel

Esta es la práctica que integra todo el Módulo 13 y, de paso, buena parte de los módulos 2, 4, 5, 7, 8, 11 y 12. Vas a recibir datos sucios, los vas a limpiar, analizar, visualizar y vas a presentar conclusiones — todo dentro de Excel, sin escribir una línea de código. Es lo más parecido a un día real de trabajo como analista en una empresa que no usa Python (que son la mayoría).

> ⬅ [Anterior: 13.5 Dashboards en Excel](05-dashboards-en-excel.md)

---

## El caso: GreenGrocery

**Contexto.** GreenGrocery es una cadena de supermercados con 8 sucursales en 3 regiones del país. Venden productos organizados en 5 categorías: Lácteos, Carnes, Panadería, Bebidas y Productos de Limpieza. La cadena está evaluando su desempeño en el último año (enero a diciembre de 2025) para decidir dónde concentrar la inversión en 2026.

Tu gerente, la Directora Comercial, te pide que analices los datos de ventas y le entregues:

1. Un diagnóstico de la situación actual: ¿cómo le fue a la cadena en 2025?
2. Un análisis de rentabilidad por categoría y por sucursal: ¿dónde se gana y dónde se pierde?
3. Tres recomendaciones concretas y accionables, respaldadas por los datos.

Te entregan un archivo `ventas_greengrocery_2025.xlsx` con 18,250 filas de datos. Pero los datos están sucios — es tu trabajo ponerlos en orden antes de tocarlos para análisis.

---

## El dataset (resumen)

El archivo contiene estas columnas:

| Columna | Descripción | Tipo esperado |
|---|---|---|
| ID_Pedido | Identificador único de venta | Texto (ej: "PED-00001") |
| Fecha | Fecha de la venta | Fecha |
| Sucursal | Nombre de la sucursal | Texto |
| Región | Región de la sucursal | Texto (Norte, Centro, Sur) |
| Categoría | Categoría del producto | Texto |
| Producto | Nombre del producto | Texto |
| Cantidad | Unidades vendidas | Número entero positivo |
| Precio_Unitario | Precio por unidad | Número decimal positivo |
| Costo_Unitario | Costo por unidad | Número decimal positivo |
| Importe | Precio × Cantidad | Número decimal positivo (debería ser redundante) |

Pero **los datos vienen con problemas**. Tu primer trabajo es encontrarlos y corregirlos.

---

## Fase 1: Inspección y diagnóstico (30 minutos)

No toques nada todavía. Solo mirá.

1. **Abrí el archivo.** Ojeá las primeras 20 filas, las últimas 20, y una muestra del medio. Usá `Ctrl + Flecha abajo` para saltar al final de cada columna.

2. **Respondé estas preguntas por escrito** (en una hoja `Diagnóstico`):

- ¿Todas las columnas tienen el tipo de dato correcto? ¿Cuáles no?
- ¿Hay valores faltantes? ¿En qué columnas? ¿Son muchos o pocos?
- ¿Hay valores fuera de rango? (cantidades negativas, fechas en 2026, precios de $0, etc.)
- ¿Hay inconsistencias de texto? (misma sucursal escrita de dos formas distintas)
- ¿Hay duplicados? ¿Son duplicados reales o aparentes?
- ¿La columna Importe coincide con Precio_Unitario × Cantidad para todas las filas?

3. **Describí cada problema** en una tabla de diagnóstico como esta:

| # | Columna | Tipo de Problema | Descripción | Filas afectadas (aprox.) | Acción propuesta |
|---|---|---|---|---|---|
| 1 | Fecha | Formato inconsistente | Algunas fechas están en formato DD/MM/YYYY y otras en MM/DD/YYYY | ~200 | Texto en columnas para reinterpretar |
| 2 | Región | Inconsistencia de texto | "norte", "Norte", "Nte" | ~50 | Reemplazo masivo |
| ... | ... | ... | ... | ... | ... |

No estoy exagerando: **el diagnóstico bien hecho es el 40% del trabajo.** Si identificás mal los problemas, todo el análisis posterior va a estar viciado.

---

## Fase 2: Limpieza (60–90 minutos)

Ahora sí, manos a los datos. Trabajá sobre una copia del archivo original (nunca sobre el original). Aplicá todo lo que aprendiste en la sección 13.3:

1. **Corregí tipos de datos:**
   - Fechas: `Texto en columnas` para forzar interpretación como fecha.
   - Números: detectá los que están como texto con `=ES TEXTO(celda)` y convertilos.
   - Códigos: asegurate de que no pierdan ceros a la izquierda.

2. **Rellená o tratá valores faltantes:**
   - Si una columna tiene menos del 1% de faltantes en un dataset de 18,000 filas, podés eliminar esas filas.
   - Si tiene más del 5%, necesitás entender por qué faltan antes de decidir.
   - Para este caso, asumí que los faltantes en Precio o Cantidad son errores de carga irrecuperables.

3. **Unificá textos:**
   - `Buscar y reemplazar` para inconsistencias (CENTRO → Centro, Nte → Norte, etc.).
   - `ESPACIOS()` para eliminar espacios al principio y al final.

4. **Verificá la integridad referencial:**
   - ¿Todas las sucursales pertenecen a la región correcta? Hacé una tabla dinámica de Sucursal vs. Región. Si una sucursal aparece en dos regiones distintas, hay un error.
   - ¿Importe = Cantidad × Precio_Unitario? Creá una columna `Verif_Importe` con `=SI(ABS(F2 - D2*E2) > 0.01; "ERROR"; "OK")` y mirá cuántos errores hay. Si hay errores, confiá en `Cantidad × Precio_Unitario` y descartá la columna Importe original.

5. **Eliminá duplicados:**
   - Por ID_Pedido. Dos filas con el mismo ID_Pedido son un error (a menos que sea un pedido con múltiples productos, en cuyo caso la clave debería ser ID_Pedido + Producto).
   - Por las demás columnas relevantes. Dos pedidos del mismo producto, misma sucursal, misma fecha e idéntico importe: probablemente un error de carga.

6. **Documentá todo en la hoja `Limpieza`:**
   - Cada acción, la columna afectada y cuántas filas se modificaron o eliminaron.

---

## Fase 3: Análisis exploratorio (45–60 minutos)

Con los datos limpios, armá tablas dinámicas para responder las preguntas clave del negocio. No te limites a las que yo enumero — sé curioso.

**3.1 Desempeño general de la cadena**

- Tabla dinámica de Importe y Cantidad por Mes. Agrupá Fecha por Mes y Año.
- Calculá el crecimiento intermensual: `=(Mes_Actual - Mes_Anterior) / Mes_Anterior`.
- ¿Hay estacionalidad? ¿Qué meses fueron los mejores y los peores?

**3.2 Rentabilidad por categoría**

- Tabla dinámica con Categoría en Filas, y dos valores: Suma de Importe y Suma de `(Cantidad * Costo_Unitario)` (creá esta columna calculada en los datos fuente si no existe).
- Calculá el Margen Bruto por categoría: `(Importe − Costo_Total) / Importe`.
- ¿Hay categorías con margen negativo? ¿Cuáles tienen el mejor margen? ¿Qué volumen representan?

**3.3 Desempeño por sucursal y región**

- Tabla dinámica de Importe por Sucursal y Región.
- Calculá el porcentaje del total que representa cada sucursal.
- Identificá las 2 mejores y las 2 peores sucursales por ingresos.

**3.4 Análisis estadístico con el ToolPak**

- **Estadística descriptiva** de Importe por Región. ¿Hay diferencias en la dispersión entre regiones?
- **Prueba t** comparando el ticket promedio (Importe / Cantidad) entre las sucursales top y las peores. ¿La diferencia es significativa o puede deberse al azar?
- **Correlación** entre Cantidad y Precio_Unitario por categoría. ¿Se vende más cuando el precio es más bajo?

**3.5 Anomalías y outliers**

- Usá formato condicional con barras de datos en la columna Importe. ¿Hay valores que se destaquen?
- Calculá el rango intercuartílico (IQR) de Importe. Definí como outlier todo valor > Q3 + 1.5×IQR. ¿Son errores o son ventas legítimamente grandes?

---

## Fase 4: Dashboard ejecutivo (45–60 minutos)

Construí un dashboard de una sola página aplicando todo lo de la sección 13.5:

**KPIs principales** (arriba, texto grande):

| KPI | Cálculo |
|---|---|
| Ingresos totales 2025 | Suma de Importe |
| Ticket promedio | Importe total / Cantidad de pedidos |
| Margen bruto % | (Importe − Costo Total) / Importe |
| Variación vs. semestre anterior | (H2 − H1) / H1 |

**Gráfico 1: Evolución mensual de ingresos** (línea, ocupa la mitad izquierda).
- Con línea de tendencia.
- Eje Y formateado en miles (ej: $200K, no $200,000).

**Gráfico 2: Top 5 categorías por margen bruto** (barras horizontales, ocupa la mitad derecha superior).
- Ordenadas de mayor a menor margen.

**Gráfico 3: Ingresos por sucursal** (barras verticales agrupadas por región, ocupa la mitad derecha inferior).
- Dos colores: gris para sucursales con ingresos bajo el promedio, azul para las que están sobre el promedio.

**Segmentadores:**
- Región
- Categoría
- Línea de tiempo por Trimestre

**Formato:**
- Fondo blanco. Sin líneas de cuadrícula de hoja.
- Color de acento único: verde corporativo (#2E7D32) para GreenGrocery.
- Títulos declarativos: "Los ingresos caen en el segundo semestre" en vez de "Ingresos por mes".
- Cada gráfico sin borde ni líneas de cuadrícula.

---

## Fase 5: Conclusiones y recomendaciones (30–45 minutos)

Escribí un documento en una hoja `Conclusiones` con esta estructura:

### Párrafo 1: Diagnóstico general

Resumí la situación de la cadena en 2025. ¿Fue un buen año? ¿Los ingresos crecieron o cayeron? ¿Hay estacionalidad? ¿La rentabilidad es saludable? Basate exclusivamente en los datos que analizaste, no en suposiciones.

Ejemplo (no copies esto, escribí el tuyo):

> "GreenGrocery generó $4.2M en ingresos durante 2025, un 3.8% más que el objetivo propuesto de $4.05M. Sin embargo, el crecimiento no fue uniforme: el primer semestre creció a un ritmo del 5.2% intermensual, mientras que el segundo semestre se desaceleró a 1.1%. La rentabilidad general es del 32.4%, dentro del rango esperado para el sector, pero con una dispersión importante entre categorías que merece atención."

### Párrafo 2: Hallazgos clave

Describí los dos o tres hallazgos más relevantes. Conectá los KPIs, los gráficos y el análisis estadístico en una narrativa coherente. No digas "las ventas de Carnes son $X" — eso es un dato, no un hallazgo. Un hallazgo es: "Carnes es la categoría de mayor ingreso pero también la de menor margen, lo cual genera una dependencia de volumen que hace vulnerable a la cadena ante cualquier aumento en el costo de la materia prima."

Ejemplo:

> "El análisis revela una concentración preocupante: las dos sucursales del Norte representan el 48% de los ingresos totales, mientras que las tres del Sur apenas alcanzan el 18%. Adicionalmente, la categoría Bebidas tiene el margen más alto (41.2%) pero el volumen más bajo de todas las categorías principales, lo cual sugiere una oportunidad de crecimiento si se ajusta la estrategia de exhibición y promoción."

### Párrafo 3: Recomendaciones accionables

Tres recomendaciones concretas. Cada una debe ser:
- **Específica:** no "mejorar las ventas", sino "aumentar en un 10% el espacio de góndola de Bebidas en las sucursales del Sur durante el primer trimestre de 2026".
- **Respaldada por datos:** mencioná el número que justifica la recomendación.
- **Con un dueño implícito o explícito:** ¿a quién le corresponde ejecutarla?

Ejemplo:

> "1. **Redirigir la inversión en marketing hacia las sucursales del Sur.** Actualmente generan $180K/mes en promedio contra $420K/mes del Norte. Una campaña localizada con un presupuesto de $15K mensuales durante tres meses, midiendo el增量 en ticket promedio como indicador de éxito, permitiría evaluar el potencial de la región sin comprometer recursos excesivos.
>
> 2. **Renegociar los contratos de provisión de Carnes o ajustar el precio de venta.** Con un margen bruto del 18.5% — el más bajo de todas las categorías — y representando el 31% del volumen total, un aumento de costo del 5% eliminaría por completo la rentabilidad de la categoría. Se recomienda abrir licitación con al menos dos proveedores alternativos antes de marzo de 2026.
>
> 3. **Lanzar una prueba piloto de exhibición premium para Bebidas en las dos sucursales de mayor tráfico.** Con un margen del 41.2% y solo un 8% del volumen, Bebidas es la categoría con mayor potencial de rentabilidad incremental. Un piloto de 60 días con medición de ventas pre/post permitiría validar la hipótesis antes de expandir a toda la cadena."

---

## Entregables

Al terminar, tu archivo `ventas_greengrocery_2025_ANALISIS.xlsx` debe contener estas hojas:

| Hoja | Contenido |
|---|---|
| `Datos (original)` | Los datos fuente sin modificar (copia del archivo recibido) |
| `Datos (limpios)` | Los datos después de la limpieza |
| `Diagnóstico` | Tabla de problemas identificados con acciones propuestas |
| `Limpieza` | Registro de cada acción de limpieza realizada |
| `data_KPI` | Tabla dinámica de KPIs (oculta) |
| `data_ranking` | Tabla dinámica de ranking (oculta) |
| `data_tendencia` | Tabla dinámica de evolución mensual (oculta) |
| `Dashboard` | Dashboard ejecutivo de una página con gráficos, KPIs y segmentadores |
| `Conclusiones` | Tres párrafos de diagnóstico, hallazgos y recomendaciones |

---

## Criterios de evaluación

Usá esta checklist para autoevaluarte antes de dar el proyecto por terminado:

**Limpieza y preparación (25%)**
- [ ] Todos los problemas de tipos de datos fueron corregidos.
- [ ] Los valores faltantes fueron tratados con criterio (no simplemente borrados a ciegas).
- [ ] Las inconsistencias de texto fueron unificadas.
- [ ] Se verificó la columna Importe contra Cantidad × Precio_Unitario.
- [ ] Cada acción de limpieza está documentada.

**Análisis (30%)**
- [ ] Se usaron tablas dinámicas para el análisis exploratorio, no fórmulas manuales.
- [ ] Se identificó correctamente la estacionalidad (o su ausencia).
- [ ] Se analizó la rentabilidad por categoría, no solo los ingresos.
- [ ] Se aplicó al menos una prueba estadística del ToolPak con interpretación correcta.
- [ ] Los hallazgos están respaldados por números concretos, no por impresiones.

**Dashboard (25%)**
- [ ] Cumple los seis principios del dashboard efectivo (sección 13.5).
- [ ] Los segmentadores están conectados a todos los gráficos.
- [ ] Los títulos son declarativos, no descriptivos.
- [ ] El diseño es limpio, sin clutter, con un solo color de acento.
- [ ] La hoja está protegida contra modificaciones accidentales.

**Conclusiones y recomendaciones (20%)**
- [ ] El diagnóstico general es preciso y refleja los datos.
- [ ] Los hallazgos clave conectan múltiples variables (no son obviedades).
- [ ] Las tres recomendaciones son específicas, respaldadas por datos y accionables.
- [ ] El tono es ejecutivo: claro, directo, sin tecnicismos innecesarios.

---

Este proyecto te va a tomar entre 4 y 6 horas. No es un ejercicio rápido: es una simulación de un pedido real de gerencia. Si lográs completarlo con calidad, podés estar seguro de que estás listo para enfrentar un dataset de negocio real en Excel sin ayuda. Y si algo no te sale, volvé a la sección correspondiente de este módulo o de los módulos anteriores — todo lo que necesitás ya lo viste.

---

En el test de autoevaluación que sigue vas a medir cuánto aprendiste de este módulo. Son preguntas que verifican comprensión, no memorización: no te preguntan la sintaxis de `BUSCARX` sino cuándo elegirla sobre `BUSCARV` y por qué.

---

⬅ [Anterior: 13.5 Dashboards en Excel](05-dashboards-en-excel.md) &nbsp; | &nbsp; ▶ [Test de autoevaluación](TEST-PREGUNTAS.md)

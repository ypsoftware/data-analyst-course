# 15.1: El caso de negocio

**Concepto:** recibir una base de datos SQL de negocio con datos realistas, entender el dominio y traducir preguntas abiertas de la gerencia en un plan de análisis concreto.

> ▶ [Siguiente: 15.2 Extracción con SQL](02-extraccion-con-sql.md)

---

## Bienvenido al capstone

Llegaste al módulo final. Todo lo que estudiaste hasta acá — estadística descriptiva, SQL, probabilidad, pruebas de hipótesis, regresión, visualización, diseño, métricas de negocio, escepticismo, Excel — se va a poner a prueba en un solo flujo de trabajo continuo. No hay teoría nueva. No hay conceptos por aprender. Solo hay datos crudos, preguntas de negocio, y tu capacidad para convertirlos en respuestas.

Este módulo simula exactamente lo que un empleador te pediría en una prueba técnica: una base de datos que no viste nunca, preguntas abiertas de la gerencia, y la expectativa de que entregues un análisis completo con recomendaciones claras. La diferencia con una prueba técnica real es que acá tenés el tiempo que necesites y las secciones te guían paso a paso.

Al terminar este módulo vas a tener un proyecto de portafolio que demuestra que podés hacer el trabajo de un analista de datos de principio a fin. Es el equivalente a decir en una entrevista: "esto es lo que sé hacer, y acá está la prueba."

---

## La empresa: Lumina Store

**Lumina Store** es un e-commerce minorista que vende productos de tecnología, hogar y moda. Opera exclusivamente online desde 2019, con envíos a todo el país. Tiene tres categorías principales de productos:

| Categoría | Ejemplos | Ticket promedio |
|---|---|---|
| Tecnología | Auriculares, teclados, parlantes, cargadores | $85 |
| Hogar | Lámparas, organizadores, utensilios de cocina, decoración | $42 |
| Moda | Remeras, mochilas, gorras, accesorios | $35 |

La empresa invierte en marketing digital (Google Ads, redes sociales, email) para atraer clientes a su sitio web. Las ventas se procesan a través de una plataforma de e-commerce que registra cada transacción en una base de datos SQL.

**Lumina Store tiene tres años y medio de operación** (enero 2022 a junio 2025) y un equipo de 20 personas. La gerencia siente que el crecimiento se estancó en los últimos meses y quiere entender qué está pasando antes de decidir los próximos pasos.

---

## La reunión con la gerencia

Te acaban de contratar como analista de datos. En tu segunda semana, la CEO y el gerente de marketing te llaman a una reunión. Esto es lo que te dicen:

> **CEO:** "Los ingresos crecieron fuerte en 2023 y 2024, pero este año la curva se aplanó. No sé si es un problema de mercado, de producto, de estacionalidad o de algo que estamos haciendo mal internamente. Necesito entender el 'por qué' antes de pedir más presupuesto."
>
> **Gerente de Marketing:** "Estamos gastando cada vez más en Google Ads y en campañas de email, pero no veo que las ventas acompañen. Capaz estamos trayendo clientes que compran una vez y no vuelven. O capaz el problema es que los clientes buenos se nos van. No tengo los números para responder eso."
>
> **CEO:** "También me preocupan las devoluciones. Veo que crecieron. Si el problema es que ciertos productos o categorías tienen mucha devolución, podemos revisar proveedores. Pero necesito datos para decidir, no corazonadas."

Después de la reunión, la CEO te manda un email con las cinco preguntas que quiere que respondas:

1. **¿Cómo evolucionaron los ingresos y las ventas mes a mes? ¿Hay estacionalidad o es una tendencia de desaceleración real?**
2. **¿Qué categorías de producto están creciendo y cuáles están cayendo? ¿El margen por categoría justifica la inversión de marketing?**
3. **¿Cuál es la tasa de retención de clientes? ¿Los clientes nuevos vuelven a comprar o se van después de la primera compra?**
4. **¿Hay diferencias significativas en ingresos, frecuencia de compra o tasa de devolución entre clientes que llegaron por distintos canales de marketing?**
5. **¿Qué factores están asociados con devoluciones altas? ¿Hay productos problemáticos, categorías con patrones de devolución anormales o clientes que devuelven sistemáticamente?**

Tu trabajo en este módulo es responder esas cinco preguntas con datos. No con opiniones. No con "me parece". Con números, gráficos y evidencia estadística.

---

## La base de datos

Lumina Store usa PostgreSQL. Te dieron acceso de solo lectura a la base `lumina_store`. La base contiene seis tablas:

### Tabla `clientes`

Cada fila es un cliente registrado.

| Columna | Tipo | Descripción |
|---|---|---|
| cliente_id | INTEGER | Identificador único |
| fecha_registro | DATE | Fecha en que se registró |
| ciudad | VARCHAR(100) | Ciudad de residencia |
| provincia | VARCHAR(100) | Provincia/estado |
| canal_adquisicion | VARCHAR(50) | Canal por el que llegó: `google_ads`, `facebook_ads`, `email`, `organico`, `referido` |
| fecha_nacimiento | DATE | Fecha de nacimiento (puede ser NULL) |

### Tabla `productos`

Cada fila es un producto del catálogo.

| Columna | Tipo | Descripción |
|---|---|---|
| producto_id | INTEGER | Identificador único |
| nombre | VARCHAR(200) | Nombre del producto |
| categoria | VARCHAR(50) | `tecnologia`, `hogar`, `moda` |
| subcategoria | VARCHAR(100) | Ej: `auriculares`, `lamparas`, `remeras` |
| precio_costo | DECIMAL(10,2) | Costo unitario del producto |
| precio_venta | DECIMAL(10,2) | Precio de venta al público |
| proveedor_id | INTEGER | FK a la tabla `proveedores` |
| activo | BOOLEAN | Si el producto está disponible actualmente |

### Tabla `ordenes`

Cada fila es una orden de compra.

| Columna | Tipo | Descripción |
|---|---|---|
| orden_id | INTEGER | Identificador único |
| cliente_id | INTEGER | FK a `clientes` |
| fecha_orden | TIMESTAMP | Fecha y hora de la compra |
| estado | VARCHAR(30) | `completada`, `cancelada`, `reembolsada` |
| monto_total | DECIMAL(10,2) | Monto total de la orden |
| metodo_pago | VARCHAR(30) | `tarjeta_credito`, `tarjeta_debito`, `transferencia`, `billetera` |
| envio_costo | DECIMAL(10,2) | Costo de envío cobrado al cliente |

### Tabla `detalle_ordenes`

Cada fila es un producto dentro de una orden. Una orden puede tener múltiples filas acá.

| Columna | Tipo | Descripción |
|---|---|---|
| detalle_id | INTEGER | Identificador único |
| orden_id | INTEGER | FK a `ordenes` |
| producto_id | INTEGER | FK a `productos` |
| cantidad | INTEGER | Unidades compradas |
| precio_unitario | DECIMAL(10,2) | Precio al que se vendió (puede diferir de `precio_venta` por descuentos) |
| descuento | DECIMAL(5,2) | Porcentaje de descuento aplicado (0 a 100) |

### Tabla `devoluciones`

Cada fila es una devolución registrada.

| Columna | Tipo | Descripción |
|---|---|---|
| devolucion_id | INTEGER | Identificador único |
| orden_id | INTEGER | FK a `ordenes` |
| producto_id | INTEGER | FK a `productos` |
| fecha_devolucion | DATE | Fecha en que se recibió la devolución |
| cantidad | INTEGER | Unidades devueltas |
| motivo | VARCHAR(100) | `defectuoso`, `no_era_lo_esperado`, `talle_erroneo`, `llego_tarde`, `otro` |
| monto_reembolsado | DECIMAL(10,2) | Monto devuelto al cliente |

### Tabla `gastos_marketing`

Cada fila es un gasto mensual de marketing por canal.

| Columna | Tipo | Descripción |
|---|---|---|
| gasto_id | INTEGER | Identificador único |
| canal | VARCHAR(50) | `google_ads`, `facebook_ads`, `email`, `influencers` |
| mes | DATE | Primer día del mes al que corresponde el gasto |
| monto | DECIMAL(10,2) | Gasto total del canal en ese mes |
| impresiones | INTEGER | Cantidad de impresiones/publicaciones |
| clicks | INTEGER | Cantidad de clicks (0 para influencers y algunos canales) |

> **Nota sobre la base:** en las próximas secciones vas a encontrar instrucciones para generar los datos sintéticos con Python. Esto te permite trabajar sin depender de una base de datos remota ni de datos reales. Los datos generados serán realistas: tendrán estacionalidad, tendencias, outliers, valores nulos y algunos problemas de calidad que vas a tener que detectar y resolver, tal como en un dataset real.

---

## Diagrama de la base de datos

```
┌──────────────┐       ┌──────────────┐       ┌──────────────────┐
│   clientes   │       │   ordenes    │       │ detalle_ordenes  │
├──────────────┤       ├──────────────┤       ├──────────────────┤
│ cliente_id   │──┐    │ orden_id     │──┐    │ detalle_id       │
│ fecha_registro│  │   │ cliente_id   │◄─┘    │ orden_id         │
│ ciudad       │  └──►│ fecha_orden  │       │ producto_id      │──┐
│ provincia    │       │ estado       │       │ cantidad         │  │
│ canal_adq.   │       │ monto_total  │       │ precio_unitario  │  │
│ fecha_nac.   │       │ metodo_pago  │       │ descuento        │  │
└──────────────┘       │ envio_costo  │       └──────────────────┘  │
                       └──────────────┘                             │
                             │                                       │
                             ▼                                       ▼
                    ┌──────────────┐                        ┌──────────────┐
                    │ devoluciones │                        │  productos   │
                    ├──────────────┤                        ├──────────────┤
                    │ devolucion_id│                        │ producto_id  │◄─┘
                    │ orden_id     │                        │ nombre       │
                    │ producto_id  │                        │ categoria    │
                    │ fecha_dev.   │                        │ subcategoria │
                    │ cantidad     │                        │ precio_costo │
                    │ motivo       │                        │ precio_venta │
                    │ monto_reemb. │                        │ proveedor_id │
                    └──────────────┘                        │ activo       │
                                                           └──────────────┘

                    ┌─────────────────┐
                    │ gastos_marketing│
                    ├─────────────────┤
                    │ gasto_id        │
                    │ canal           │
                    │ mes             │
                    │ monto           │
                    │ impresiones     │
                    │ clicks          │
                    └─────────────────┘
```

---

## El flujo de trabajo del capstone

A lo largo de las próximas cinco secciones, vas a seguir este flujo, que es exactamente el que usarías en un trabajo real:

```mermaid
flowchart LR
    SQL["🗄️ SQL<br/>extraer datos<br/>de LuminaStore"] --> PY["🐍 Python<br/>limpiar y<br/>transformar"]
    PY --> STAT["📐 Estadística<br/>analizar,<br/>modelar"]
    STAT --> VIZ["📊 Visualización<br/>gráficos<br/>explicativos"]
    VIZ --> PRES["📢 Presentación<br/>recomendaciones<br/>accionables"]
```

1. **Sección 15.2 — Extracción con SQL:** escribís las consultas para obtener los datos que necesitás de cada pregunta. Acá definís qué columnas, qué filtros, qué agregaciones y qué joins. El output es un conjunto de CSVs limpios (o un script que los genera).
2. **Sección 15.3 — Limpieza y transformación en Python:** cargás los CSVs en pandas, detectás nulos, duplicados y outliers. Transformás tipos, creás variables derivadas (como mes-año, margen, tasa de devolución). El output es un dataset analítico listo para trabajar.
3. **Sección 15.4 — Análisis estadístico aplicado:** para cada pregunta de negocio, elegís la técnica correcta. Aplicás estadística descriptiva, pruebas de hipótesis, regresión o lo que corresponda. Justificás cada elección. El output son los hallazgos numéricos con su interpretación.
4. **Sección 15.5 — Visualización y comunicación:** construís los gráficos que comunican los hallazgos a la gerencia y preparás una presentación ejecutiva de 5 diapositivas y un breve documento metodológico. El output es la presentación final y el informe.
5. **Sección 15.6 — Evaluación por rúbrica:** vos mismo (o un mentor) evaluás el trabajo contra una rúbrica de cinco criterios. No hay test de selección múltiple acá; el proyecto se evalúa por la calidad del proceso y del resultado, como en el mundo real.

---

## Qué necesitás tener instalado

Para este módulo vas a usar:

- **Python 3.10 o superior** con las librerías: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `statsmodels`, `sqlite3` (viene con Python)
- **SQLite** (viene con Python vía el módulo `sqlite3`, no necesitás instalar nada extra)
- **Opcional pero recomendado:** PostgreSQL instalado localmente, o alternativamente usar `sqlite3` que es más simple y no requiere instalación. Las consultas son SQL estándar y corren en ambos motores casi sin modificación.
- **VS Code** con soporte para notebooks `.ipynb`, o JupyterLab, o cualquier editor donde puedas correr Python.

> **Elección del motor de base de datos:** para simplificar, el script de generación de datos crea una base SQLite local (`lumina_store.db`) que vas a consultar desde Python. Las consultas están escritas en SQL estándar y aplican a cualquier motor relacional. Si ya tenés PostgreSQL y querés practicar con él, al final de la sección 15.2 hay instrucciones para adaptar los datos.

---

## Cómo abordar este módulo

Unas recomendaciones antes de arrancar:

1. **No saltees secciones.** Cada sección depende de la anterior. Si pasás directo a la visualización sin haber hecho la extracción y limpieza, los gráficos van a estar construidos sobre datos incorrectos y las conclusiones no van a valer.
2. **Documentá tus decisiones.** Cuando elijas descartar una columna, imputar un nulo con la media en vez de la mediana, o usar una prueba t en vez de una prueba de Mann-Whitney, anotá por qué. La sección 15.6 evalúa la justificación, no solo el resultado.
3. **Iterá.** Es normal que al llegar a la visualización descubras algo raro y tengas que volver a la limpieza. El análisis de datos es iterativo. No te frustres si tenés que dar marcha atrás.
4. **Pensá en la audiencia.** La CEO y el gerente de marketing no quieren ver un p-valor de 0,032. Quieren saber si vale la pena invertir más en Google Ads o si hay que cambiar de proveedor. Traducí la estadística a recomendaciones de negocio.
5. **Usá los módulos anteriores.** Cada vez que no te acuerdes de cómo hacer algo — una prueba t, un boxplot, una window function — volvé al módulo correspondiente. Los conceptos ya los aprendiste; este módulo es para integrarlos.

---

## Antes de avanzar

Asegurate de tener el entorno listo:

```bash
pip install pandas numpy matplotlib seaborn scipy statsmodels
```

Verificá que podés importar todo sin errores:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import statsmodels.api as sm
import sqlite3

print("Entorno listo.")
```

Si todo anda, estás listo para la [Sección 15.2: Extracción con SQL](02-extraccion-con-sql.md), donde vas a generar los datos y escribir las consultas para responder cada pregunta de la gerencia.

---

> ▶ [Siguiente: 15.2 Extracción con SQL](02-extraccion-con-sql.md)

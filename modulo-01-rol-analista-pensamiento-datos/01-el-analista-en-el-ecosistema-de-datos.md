# 1.1: El analista en el ecosistema de datos

**Concepto:** entender qué hace un analista de datos, cómo se diferencia de otros roles técnicos y qué lugar ocupa en la cadena de valor que va del dato crudo a la decisión de negocio.

> ▶ [Siguiente: 1.2 Decisiones basadas en datos](02-decisiones-basadas-en-datos.md)

---

## ¿Por qué existe este rol?

Hace veinte años, una empresa tenía datos, pero no tantos. Las ventas se registraban en un ERP, las campañas de marketing se medían con encuestas telefónicas, y "analizar datos" significaba que alguien de finanzas armara una tabla en Excel una vez por mes. Hoy eso cambió radicalmente. Cada clic en un sitio web, cada entrega de un pedido, cada llamado a soporte, cada sensor en una fábrica y cada transacción con tarjeta genera datos. La infraestructura para recolectarlos — sistemas ERP, puntos de venta, aplicaciones móviles, sitios de e-commerce, redes sociales — se volvió ubicua. Como consecuencia, la cantidad de datos disponibles creció más rápido que la capacidad de las empresas para entenderlos.

Ahí aparece el analista de datos.

No es un estadístico académico que publica papers. No es un programador que escribe pipelines de datos. No es un científico que entrena redes neuronales. Es la persona que toma ese océano de datos crudos, lo filtra, lo ordena, lo resume y lo traduce en respuestas que un gerente puede usar para tomar una decisión. Es el eslabón humano entre la base de datos y la reunión de directorio.

Este curso está diseñado exactamente para formar ese perfil.

---

## Los tres roles del mundo de datos

Cuando una empresa dice "trabajamos con datos", no todos hacen lo mismo. Hay tres perfiles bien distintos, y confundirlos es uno de los errores más comunes — y más caros — al armar un equipo. Provost & Fawcett dedican buena parte del capítulo 1 de *Data Science for Business* a marcar estas diferencias. Veamos cada uno.

### Ingeniero de datos

El ingeniero de datos construye y mantiene la tubería por donde fluyen los datos. Su preocupación central es que los datos lleguen del punto A al punto B de forma confiable, rápida y limpia. Si la tubería se rompe, nadie puede analizar nada.

Sus tareas típicas incluyen:
- Diseñar bases de datos, data warehouses y data lakes.
- Construir pipelines de extracción, transformación y carga (ETL: *extract, transform, load*).
- Asegurar que los datos estén disponibles 24/7, con backups y tolerancia a fallos.
- Optimizar consultas para que un `SELECT` que tarda 3 horas pase a tardar 30 segundos.

Las herramientas que usa son técnicas y de infraestructura: Apache Airflow, dbt, Spark, Kafka, sistemas de bases de datos como PostgreSQL o BigQuery. Su lenguaje es SQL avanzado, Python para scripting y YAML para configuraciones.

El ingeniero de datos responde preguntas como:
- *"¿Cómo guardamos 5 millones de eventos por hora sin que el sistema colapse?"*
- *"¿Cómo garantizo que la tabla de ventas esté actualizada todos los días a las 6 AM?"*
- *"¿Qué arquitectura de base de datos permite que marketing y finanzas consulten los mismos datos sin pisarse?"*

El ingeniero no analiza *por qué* bajaron las ventas en marzo. Se asegura de que la tabla de ventas esté disponible, correcta y actualizada para que otro la analice.

### Científico de datos

El científico de datos construye modelos predictivos y experimenta con algoritmos. Su foco está en lo que *va a pasar*, no en lo que *ya pasó*. Provost & Fawcett lo definen como el profesional que aplica principios de data science para extraer patrones de datos a gran escala, frecuentemente usando técnicas de machine learning.

Sus tareas incluyen:
- Entrenar modelos de clasificación, regresión avanzada, clustering, NLP.
- Diseñar experimentos controlados y validar hipótesis con rigor matemático.
- Escribir código que corre en producción, no solo en una notebook.
- Colaborar con ingenieros para que sus modelos no se queden en un script que solo funciona en su laptop.

Las herramientas del científico son Python (scikit-learn, TensorFlow, PyTorch), R, estadística avanzada, y cada vez más plataformas de ML en la nube.

El científico de datos responde preguntas como:
- *"¿Qué clientes tienen mayor probabilidad de cancelar el servicio el próximo mes?"*
- *"¿Podemos predecir la demanda de cada producto con 90 días de anticipación?"*
- *"¿Qué segmentos de clientes existen en nuestra base que todavía no identificamos?"*

> **Importante:** El científico de datos necesita saber mucha estadística y machine learning. El analista de datos también usa estadística, pero con un propósito distinto: describir y explicar, no predecir con algoritmos complejos. Este curso **no cubre machine learning** a propósito. Eso es terreno del data scientist, no del analista de negocio.

### Analista de datos

El analista convierte datos en información, y la información en respuestas para la gerencia. Su foco está en lo que *ya pasó* y *por qué pasó*. Es el rol más cercano al negocio de los tres.

Sus tareas incluyen:
- Extraer datos con SQL desde bases de datos relacionales.
- Limpiar, transformar y validar datos con Python (pandas) o Excel.
- Resumir datos con estadística descriptiva: medias, medianas, distribuciones, tendencias.
- Construir dashboards, reportes y presentaciones.
- Comunicar hallazgos a gerentes, directores y equipos de negocio en lenguaje claro.

El analista de datos responde preguntas como:
- *"¿Por qué cayó la retención de clientes en el segundo trimestre?"*
- *"¿Qué productos generan más margen y en qué regiones?"*
- *"¿La nueva campaña de email tuvo mejor tasa de apertura que la anterior? ¿Por qué?"*

| Rol | Se pregunta... | Herramienta principal | Producto final típico |
|---|---|---|---|
| Ingeniero de datos | ¿Cómo movemos y guardamos los datos? | Python, Spark, Airflow, SQL, dbt | Pipelines, bases de datos, data warehouses |
| Analista de datos | ¿Qué pasó y por qué? | SQL, Excel, Python (pandas), Tableau/Power BI | Reportes, dashboards, presentaciones, recomendaciones |
| Científico de datos | ¿Qué va a pasar y cómo lo optimizamos? | Python (scikit-learn), R, estadística avanzada | Modelos predictivos, sistemas de recomendación, scores |

> En empresas chicas o startups, una misma persona puede hacer las tres cosas — y es común que el puesto se llame "data scientist" aunque el 80% del trabajo sea analítica descriptiva. En equipos maduros, estos roles están separados. Este curso te prepara para el rol del **analista de datos de negocio**.

---

## La cadena de valor: del dato a la decisión

Los datos no valen nada por sí solos. Una tabla con 100.000 filas de transacciones no le sirve a nadie si nadie la interpreta. El valor aparece cuando los datos se transforman en algo que cambia una decisión. Esta idea es uno de los fundamentos del pensamiento data-analítico que Provost & Fawcett desarrollan a lo largo de su libro.

La cadena tiene cuatro eslabones:

```
DATO → INFORMACIÓN → CONOCIMIENTO → DECISIÓN
```

Cada eslabón agrega valor. Veamos uno por uno con un ejemplo concreto.

### Dato

Es el hecho crudo, sin procesar. Una fecha, un número, un texto. Es la materia prima.

```
2025-03-15, "Cliente 4821", 150.00, "devolución"
```

Esa línea por sí sola no te dice nada. Es solo un registro. Millones de estos registros viven en bases de datos, logs de servidores, planillas de Excel y APIs. El dato es necesario pero no suficiente — como la harina para hacer pan. Sin harina no hay pan, pero un montón de harina no es un pan.

### Información

El dato procesado, contextualizado y organizado. Ya responde a *qué pasó*.

```
En marzo de 2025, el 8% de las órdenes fueron devueltas. En febrero fue el 5%.
```

Acá ya hay una comparación, un período, un porcentaje. El dato se volvió información porque ahora significa algo: hubo un cambio, una tendencia, un número que llama la atención.

### Conocimiento

La información analizada que responde a *por qué pasó*. Acá entra el criterio del analista, su capacidad de segmentar, cruzar variables y formular hipótesis respaldadas por evidencia.

```
El aumento de devoluciones en marzo coincide con el lanzamiento de la nueva línea de zapatillas.
El 70% de las devoluciones de ese mes son de ese producto, y el motivo principal es "talle incorrecto".
Los clientes que compraron la línea nueva y consultaron la guía de talles devuelven un 40% menos.
```

Esto ya no es solo un número. Es una explicación con causa probable, segmentación y una pista de solución. El conocimiento surge de hacerse preguntas sobre la información: ¿esto pasa en todos los productos o en uno solo? ¿en todas las regiones? ¿desde cuándo? ¿hay algo distinto en los clientes que devuelven?

### Decisión

La acción que se toma a partir del conocimiento. Es el único eslabón que genera valor de negocio concreto. Todo lo anterior fue inversión; la decisión es el retorno.

```
1. Agregamos una guía de talles interactiva con fotos y medidas reales en la página del producto.
2. Enviamos un mail automático a compradores de ese modelo ofreciendo cambio sin costo si el talle no es el correcto.
3. Medimos la tasa de devolución de esa línea en 60 días para evaluar si las acciones funcionaron.
```

> **Principio fundamental:** Un dato que no cambia una decisión es un gasto, no una inversión. El trabajo del analista no termina en el gráfico: termina cuando alguien actúa distinto gracias a ese gráfico.

### Otro ejemplo completo: cadena de cafeterías

Imaginá que trabajás en una cadena de cafeterías con 50 sucursales. Así se ve la cadena en acción:

| Eslabón | Qué es | Ejemplo concreto |
|---|---|---|
| **Dato** | Registro individual sin procesar | Ticket #84721: 2025-06-10 08:14, sucursal Centro, latte grande, $4.50 |
| **Información** | Datos agregados y contextualizados | Las ventas de lattes grandes bajaron 12% en junio vs. mayo. La baja no es pareja: en sucursales del centro cayó 22%, en barrios solo 3%. |
| **Conocimiento** | Explicación con causas y segmentación | La baja en el centro se concentra en el horario de 8 a 9 AM. En junio subió 3°C la temperatura promedio matinal vs. mayo. Los clientes migraron a bebidas frías: el cold brew subió 18% en el mismo horario y sucursales. Los clientes no dejaron de ir a la cafetería — cambiaron lo que piden. |
| **Decisión** | Acción concreta basada en el conocimiento | Adelantar el lanzamiento del menú de verano dos semanas. Mover el cold brew a la cartelera principal a las 8 AM en sucursales del centro. Promocionar el latte helado como alternativa con un descuento de lanzamiento por 15 días. Medir el mix de bebidas calientes vs. frías semanalmente durante un mes. |

Notá algo importante: el analista no decidió la promoción — eso lo hace el gerente de marketing. Pero sin el análisis que conectó la baja del latte con la temperatura, la estacionalidad y el cold brew, la decisión más probable habría sido "bajar el precio del latte", que no resolvía el problema real (la gente no quería bebida caliente, sin importar el precio).

El analista no decide. Pero hace posible que otros decidan bien.

---

## El analista como traductor

El analista vive entre dos mundos que hablan idiomas completamente distintos.

De un lado, el mundo técnico: bases de datos con sintaxis SQL, scripts de Python, tablas con millones de filas, APIs, schemas, pipelines. Del otro, el mundo del negocio: gerentes, directores, equipos de ventas, marketing, operaciones. Personas que toman decisiones que afectan a cientos de empleados y millones de dólares.

El gerente no quiere saber qué es un `GROUP BY` ni cómo funciona `pandas.merge()`. Quiere saber si abre una sucursal nueva o no, si contrata más vendedores o no, si cambia el precio del plan premium o no. El ingeniero de datos, por otro lado, no quiere una presentación de PowerPoint con iconos y frases motivacionales. Quiere una especificación clara de qué columnas necesita el análisis, con qué granularidad, para qué rango de fechas.

El analista traduce en ambas direcciones:

**Del negocio al dato (traducción hacia lo técnico):**

La gerenta de marketing dice: *"Queremos entender por qué los clientes se van."*

El analista traduce:
- *"Necesito una consulta SQL que cruce la tabla de cancelaciones con los tickets de soporte de los últimos 90 días."*
- *"Voy a segmentar por tipo de plan, antigüedad del cliente, cantidad de llamadas a soporte y motivo de baja."*
- *"Si no tenemos el motivo de baja registrado, voy a proponer agregar ese campo al formulario de cancelación."*

**Del dato al negocio (traducción hacia lo ejecutivo):**

El análisis técnico dice: *"El p-valor de la prueba t entre los grupos A y B es 0.003, con un tamaño de efecto d de Cohen de 0.8."*

El analista traduce:
- *"Hay evidencia fuerte de que los clientes que recibieron el nuevo onboarding retienen 25% más que los que no."*
- *"Si implementamos este onboarding para todos los clientes nuevos, proyectamos una reducción de 8 puntos en la tasa de cancelación del primer mes."*

> **Máxima del oficio:** Si un análisis es impecable en lo técnico pero nadie lo entiende, es como si no existiera. Si un gráfico es perfecto pero el gerente no sabe qué hacer con él, el proyecto fracasó. La comunicación no es un extra ni un adorno: es parte central del trabajo del analista.

### Ejemplo de mala y buena traducción

**Mala traducción (del analista al gerente):**

> *"Aplicé una segmentación RFM con cuartiles y encontré que el clúster 3 — alta recencia, baja frecuencia, alto valor monetario — presenta una tasa de churn 2.3 desviaciones estándar por encima de la media poblacional."*

El gerente parpadea. No entendió nada. No va a tomar ninguna decisión.

**Buena traducción (mismo hallazgo, distinto lenguaje):**

> *"Hay un grupo de clientes que gasta mucho cuando compra, pero compra muy de vez en cuando. Son el 15% de la base y representan el 22% de la facturación. En los últimos tres meses, este grupo se está yendo al doble de velocidad que el resto. Mi recomendación es crear una campaña específica para ellos: un descuento por frecuencia, no por monto. Si logramos que compren una vez más por trimestre, recuperamos el equivalente a 18 meses de pérdida por cancelaciones."*

Mismos datos. Distinta comunicación. Distinto resultado.

---

## Las cinco habilidades del analista

No necesitás ser experto en todas desde el día uno. Pero cuanto más desarrolles cada una, más valor generás — y más difícil de reemplazar te volvés.

### 1. Estadística aplicada al negocio

No es la estadística de los papers académicos con demostraciones de teoremas. Es la estadística que te permite mirar un conjunto de datos y responder: ¿esto es normal o es raro? ¿esta diferencia es relevante o es ruido? ¿esta métrica subió por algo real o por azar?

Incluye medias y medianas, percentiles, desviaciones estándar, correlaciones, pruebas de hipótesis simples. Los módulos 2, 3, 6 y 7 de este curso van a fondo con este tema.

**Ejemplo:** Un gerente te dice "las ventas subieron". Vos mirás los datos y ves que la media subió, pero la mediana bajó. ¿Qué significa? Que unos pocos pedidos muy grandes empujaron la media hacia arriba, pero la mayoría de los clientes compró menos. Sin estadística, reportás una mejora que no existe para la mayoría. Con estadística, reportás una concentración de ventas en pocos clientes grandes que merece atención.

### 2. SQL

El 90% del tiempo de un analista es extraer datos. Y los datos, en empresas de verdad, viven en bases de datos relacionales. SQL es el lenguaje universal para pedirle a esa base lo que necesitás. No importa si usás Python, R, Tableau o Excel: en algún momento vas a escribir `SELECT ... FROM ... WHERE ...`.

Los módulos 5 y 10 cubren SQL de cero a avanzado: window functions, joins complejos, optimización de consultas, modelado dimensional.

### 3. Visualización

Un gráfico bien diseñado comunica en segundos lo que una tabla comunica en minutos. Un gráfico mal diseñado miente, confunde o — peor aún — aburre y es ignorado.

Visualizar no es "elegir un tipo de gráfico en Excel y ponerle colores". Es decidir qué variable va en cada eje, qué escala usar, qué atributos visuales (color, tamaño, forma) comunican mejor el mensaje, y qué elementos eliminar porque no suman.

Los módulos 11 y 12 cubren qué gráfico usar según el tipo de dato y la pregunta, cómo diseñar para que la gerencia entienda, y cómo contar una historia con datos.

### 4. Curiosidad

Esta no se enseña con código. Se cultiva con práctica. El buen analista no se conforma con el "bajaron las ventas". Pregunta: ¿bajaron en todos los productos o en uno? ¿en todas las regiones? ¿desde cuándo exactamente? ¿quiénes compraron menos: clientes nuevos o recurrentes? ¿el ticket promedio también bajó o solo bajó la cantidad de transacciones? ¿hubo algún cambio externo — un feriado, un competidor, un problema de stock?

La curiosidad es lo que transforma un número en un hallazgo. Es lo que separa al analista que entrega lo que le pidieron del analista que entrega lo que el negocio necesitaba saber pero no sabía preguntar.

**Ejemplo de curiosidad en acción:** Te piden "un reporte de ventas mensuales". Hacés el reporte y notás que en abril hubo un pico atípico. Un analista sin curiosidad entrega el reporte con el pico y pasa a otra cosa. Un analista curioso investiga: ¿fue en una región? ¿fue un cliente específico? ¿fue un error de carga? Descubre que un cliente corporativo hizo un pedido 10 veces mayor a su compra habitual. Ahora el reporte incluye esa nota, y el gerente puede decidir si ese cliente merece una visita comercial o un descuento por volumen.

### 5. Comunicación

Escribir, presentar, recomendar. El analista que solo entrega tablas es reemplazable. El que entrega una tabla y además explica qué significa, por qué importa y qué sugiere hacer al respecto, es indispensable.

Comunicación no es "hablar lindo". Es estructurar: empezar por lo importante, ir al grano, usar palabras que tu audiencia entienda, anticipar las preguntas que van a hacer, cerrar con una recomendación clara.

**Ejemplo:** Dos analistas entregan el mismo hallazgo.

*Analista 1:* "Acá está el Excel con los números de retención por cohorte."
*Analista 2:* "Miré la retención de los clientes que entraron en los últimos 12 meses, agrupados por mes de ingreso. Las cohortes de enero a marzo retienen 70% al tercer mes. Las de abril a junio, 55%. La diferencia coincide con el cambio que hicimos en el proceso de onboarding en marzo. Mi recomendación es volver al onboarding anterior para las próximas dos cohortes y medir si la retención se recupera. Si se confirma, implementamos el cambio permanente."

¿A cuál de los dos le van a pedir el próximo análisis?

---

## ¿Por qué importa el pensamiento data-analítico?

Provost & Fawcett dedican su libro entero a responder esta pregunta. La tesis central es que **el pensamiento data-analítico es una habilidad fundamental incluso para quienes nunca van a escribir una línea de código.** Las razones:

1. **Evaluar propuestas.** Si un consultor o un empleado propone "minar los datos para mejorar X", podés evaluar si la propuesta tiene sentido o si hay suposiciones falsas, faltantes o poco realistas. No necesitás saber implementarla; necesitás saber juzgarla.

2. **Detectar amenazas.** Si un competidor anuncia una nueva "alianza de datos" o adquiere una empresa con activos de datos importantes, podés reconocer cuándo eso te pone en desventaja estratégica.

3. **Colaborar con equipos técnicos.** En prácticamente todas las industrias, los equipos de negocio interactúan con equipos de datos. Si los primeros no entienden los fundamentos del pensamiento analítico, los proyectos fracasan — no por mala técnica, sino por mala comunicación y expectativas desalineadas.

4. **Tomar mejores decisiones.** McKinsey estimó que para 2018, Estados Unidos enfrentaría una escasez de 140.000 a 190.000 personas con habilidades analíticas profundas... y de **1.5 millones de gerentes y analistas** con el conocimiento para usar análisis de datos en decisiones efectivas. La proporción es reveladora: por cada científico de datos, se necesitan diez gerentes que entiendan lo suficiente de datos para consumir sus análisis correctamente.

Este curso existe para formar parte de esos 1.5 millones.

---

## Resumen

- **Tres roles distintos:** el ingeniero de datos construye la tubería y asegura que los datos estén disponibles. El científico de datos construye modelos predictivos y experimenta con algoritmos. El analista de datos describe, explica y comunica — su foco es lo que ya pasó y por qué pasó.
- **La cadena de valor dato → información → conocimiento → decisión** es el mapa conceptual de cómo los datos generan valor. Cada eslabón agrega significado y contexto. El dato sin decisión es un costo; la decisión sin dato es una apuesta.
- **El analista como traductor** es la metáfora central del oficio: convierte preguntas de negocio en consultas técnicas, y resultados técnicos en recomendaciones de negocio. Si falla esa traducción, el análisis no sirve.
- **Las cinco habilidades clave** son estadística aplicada, SQL, visualización, curiosidad y comunicación. Este curso las desarrolla en ese orden, con foco en la aplicación práctica al negocio.
- **El pensamiento data-analítico** no es solo para técnicos: gerentes, consultores, inversores y estrategas necesitan entender los fundamentos para tomar decisiones informadas en un mundo donde los datos son el nuevo petróleo.

En la próxima sección entramos a fondo en qué significa tomar decisiones basadas en datos — y por qué "basada en datos" no es lo mismo que "los datos mandan".

---

▶ [Siguiente: 1.2 Decisiones basadas en datos](02-decisiones-basadas-en-datos.md)

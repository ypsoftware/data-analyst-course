# 14.4: Arquitectura de datos y big data (panorama)

En módulos anteriores aprendiste a consultar bases de datos con SQL (módulos 5 y 10) y a trabajar con datos en Python y Excel. Pero esos módulos asumen que los datos *ya existen* en un formato consultable. En el mundo real, los datos no aparecen mágicamente ordenados en una tabla limpia. Alguien —usualmente el área de IT o ingeniería de datos— tuvo que diseñar la arquitectura para que eso sea posible.

Esta sección te da el panorama: los componentes de una plataforma analítica, los tipos de repositorios, la diferencia entre sistemas transaccionales y analíticos, y cómo encaja big data en todo esto. No vas a implementar un data warehouse (para eso hay roles especializados), pero necesitás entender el mapa para saber qué pedir y qué esperar.

> ⬅ [Anterior: 14.3 Trabajar con datos y con la gerencia](03-trabajar-con-datos-y-con-la-gerencia.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.5 Sostenibilidad de la ventaja competitiva](05-sostenibilidad-de-la-ventaja-competitiva.md)

---

## ¿Por qué necesitás saber de arquitectura?

Por tres razones prácticas:

1. **Para diagnosticar por qué un análisis falla.** Si tu consulta SQL tarda 45 minutos en correr, el problema puede estar en el índice, en la estructura de la tabla, o en que estás consultando un sistema transaccional que no fue diseñado para analítica.
2. **Para hablar con IT.** Si sabés la diferencia entre un data warehouse y un data lake, podés pedir lo que necesitás sin que te den cualquier cosa.
3. **Para entender los límites.** Si tu empresa tiene los datos en 17 sistemas que no se hablan entre sí, sabés que antes de pedir "un modelo predictivo", alguien tiene que hacer integración de datos. Y eso lleva tiempo.

## OLTP vs. OLAP: dos mundos distintos

Esta es la distinción más fundamental. Los sistemas de información empresarial se dividen en dos grandes categorías:

| Característica | OLTP (procesamiento transaccional) | OLAP (procesamiento analítico) |
|---|---|---|
| **Propósito** | Registrar operaciones del día a día | Analizar datos para tomar decisiones |
| **Operaciones típicas** | Insertar, actualizar, eliminar registros | Leer, agregar, filtrar grandes volúmenes |
| **Usuarios** | Miles de empleados operativos | Decenas de analistas y gerentes |
| **Volumen de datos** | Gigabytes a terabytes | Terabytes a petabytes |
| **Diseño** | Normalizado (sin redundancia) | Desnormalizado (optimizado para consulta) |
| **Ejemplos** | Sistema de facturación, caja registradora, CRM | Data warehouse, cubos OLAP, data mart |
| **Frase típica** | "Registrar la venta del cliente #45821" | "¿Cuánto vendimos por región en los últimos 12 meses?" |

> **Ejemplo concreto:** Cuando comprás algo en un supermercado, el sistema de punto de venta (POS) registra la transacción en una base OLTP: qué productos, qué cantidades, a qué precio, en qué sucursal, a qué hora. Esto ocurre millones de veces por día. Si intentaras correr una consulta como "ventas mensuales por categoría de producto en los últimos 3 años" directamente sobre ese sistema, lo más probable es que (a) tarde una eternidad, (b) afecte el rendimiento de las cajas, o (c) directamente te bloqueen el acceso. Para eso existe OLAP: periódicamente, los datos se extraen del sistema OLTP, se transforman, se cargan en un repositorio diseñado para consultas analíticas, y ahí sí podés consultar sin miedo.

## Los seis componentes de una arquitectura analítica

Davenport desglosa la arquitectura de analítica y big data en seis elementos:

```mermaid
flowchart LR
    D["📦 Datos<br/>ERP, CRM, IoT,<br/>redes sociales"] --> T["🔄 Transformación<br/>ETL: limpiar,<br/>estandarizar, integrar"]
    T --> R["🗄️ Repositorios<br/>Warehouse, Lake,<br/>Data Mart"]
    R --> H["⚙️ Herramientas<br/>SQL, Python, R,<br/>Tableau, Power BI"]
    H --> V["📊 Visualización<br/>dashboards,<br/>reportes"]
    H --> DP["🔒 Despliegue<br/>seguridad, auditoría,<br/>privacidad"]
```

### 1. Gestión de datos (*Data Management*)

Define qué datos se necesitan, de dónde se obtienen, cuántos y con qué calidad. Las cinco preguntas clave:

- **Relevancia:** ¿Qué datos necesitamos para competir con analítica? La respuesta depende de la capacidad distintiva. Si sos Walmart, necesitás datos de inventario, logística y punto de venta en tiempo casi real. Si sos Netflix, necesitás datos de visualización, búsquedas, pausas y calificaciones.
- **Origen:** ¿De dónde salen? Fuentes internas (sistemas ERP, CRM, POS), externas (datos sindicados como Nielsen, datos de redes sociales, datos abiertos de gobierno), sensores IoT (máquinas industriales, vehículos, dispositivos personales).
- **Cantidad:** ¿Cuántos datos necesitamos? Walmart empezó con 600 terabytes en su data warehouse en 2007; en 2017 tenía 60 petabytes. Yahoo! maneja 600 petabytes en 40,000 servidores Hadoop. Pero ojo: más datos no siempre es mejor. Si recolectás datos "por las dudas" sin saber para qué, generás ruido y gasto innecesario.
- **Calidad:** ¿Qué tan limpios son? Se estima que entre el 25% y 30% del esfuerzo de un proyecto analítico se va en limpieza de datos. Los datos sucios son el enemigo número uno del analista.
- **Gobierno:** ¿Qué reglas y procesos rigen los datos desde que se crean hasta que se archivan? Incluye definiciones estándar, políticas de acceso, privacidad y auditoría.

> **Ejemplo concreto:** GE tenía cientos de sistemas de transacciones con datos de proveedores. Los mismos proveedores aparecían repetidos con nombres ligeramente distintos, y ninguna área sabía cuánto negocio total hacía la empresa con cada uno. Usando herramientas de machine learning para curar e integrar datos, GE consolidó todo en meses (en lugar de años con métodos manuales). El resultado: pudieron negociar descuentos por volumen con los proveedores más activos. Beneficio estimado en el primer año: $80 millones.

### 2. Herramientas y procesos de transformación (*ETL*)

ETL son las siglas de **Extract, Transform, Load** (extraer, transformar, cargar). Es el proceso de tomar datos crudos de distintas fuentes y dejarlos listos para análisis:

- **Extraer:** Conectarse a los sistemas fuente y copiar los datos relevantes.
- **Transformar:** Limpiar (corregir errores, eliminar duplicados), estandarizar (definiciones consistentes: ¿qué es un "cliente"?), integrar (juntar datos de fuentes distintas que refieren a la misma entidad), y crear variables derivadas.
- **Cargar:** Insertar los datos transformados en el repositorio destino (data warehouse, data mart, data lake).

> **Ejemplo concreto:** Un regla de negocio típica en transformación podría ser: "toda dirección en Estados Unidos debe tener un código postal de 5 dígitos". Si los datos vienen con códigos de 4 dígitos o con letras, el proceso de transformación los marca como erróneos para revisión o los corrige automáticamente.

Las herramientas ETL tradicionales (Informatica, Talend, Ab Initio) requieren mucho trabajo manual. Herramientas más nuevas usan machine learning para automatizar parte de la integración y estandarización. Empresas como Tamr y Trifacta ayudaron a GE a consolidar datos de proveedores en meses, no años.

Para datos no estructurados (texto, imágenes, logs), la transformación suele hacerse con herramientas open-source como Pig, Hive y Python, y requiere habilidades de programación más avanzadas.

### 3. Repositorios

Es donde los datos "viven" para ser analizados. Hay varias opciones, cada una con sus ventajas y desventajas:

| Repositorio | Qué es | Para qué sirve | Limitación |
|---|---|---|---|
| **Data warehouse** | Base de datos con datos integrados de múltiples fuentes, actualizada periódicamente | Análisis histórico, reporting corporativo, "una sola versión de la verdad" | Caro, requiere modelado previo, poco flexible para datos no estructurados |
| **Data mart** | Subconjunto del warehouse para un área específica (marketing, finanzas) | Análisis departamental rápido, sin necesidad de consultar todo el warehouse | Puede generar silos y múltiples versiones de la verdad si no se coordinan |
| **Repositorio de metadatos** | Información sobre los datos: qué significan, de dónde vienen, cómo se calculan | Documentación, gobierno de datos, trazabilidad | No contiene los datos en sí; es información *sobre* los datos |
| **Hadoop / Spark** | Frameworks open-source para almacenar y procesar datos en múltiples servidores | Big data: volúmenes masivos, datos no estructurados, bajo costo | Requiere expertise técnico alto, menos controles de seguridad que un warehouse tradicional |
| **Data lake** | Repositorio que almacena datos en su formato original, sin estructurar de antemano | Guardar datos antes de saber qué hacer con ellos; exploración flexible | Riesgo de convertirse en un "pantano de datos" (*data swamp*) sin gobierno |

> **Ejemplo concreto de costo:** TrueCar, una empresa de datos de vehículos, comparó el costo de almacenar datos en un data warehouse tradicional vs. Hadoop. Resultado: $19 por gigabyte por mes en el warehouse, versus **23 centavos por gigabyte por mes** en Hadoop. Dos órdenes de magnitud de diferencia. Para empresas que manejan petabytes, esto es la diferencia entre viable e inviable.

Pero ojo: Hadoop y data lakes no son mágicos. Un data lake sin gobierno —sin catálogo de datos, sin estándares de calidad, sin documentación de qué contiene cada archivo— se convierte en un pantano de datos: petabytes de información que nadie sabe cómo usar.

### 4. Herramientas y aplicaciones analíticas

Es lo que usamos los analistas para trabajar. Ya conocés varias: SQL, Python (pandas, statsmodels, scikit-learn), R, Excel. A nivel empresarial, el espectro va desde herramientas de "slice and dice" para gerentes (Tableau, Power BI, Qlik) hasta plataformas de modelado estadístico (SAS, SPSS) y entornos de machine learning.

La decisión clave es **make or buy**: ¿desarrollamos nuestro propio modelo o compramos una solución empaquetada? Las soluciones empaquetadas suelen tener mejor ROI (140% vs. 104% según IDC), pero pueden no ajustarse a la capacidad distintiva de la empresa. Las más analíticas tienden a construir sus propios modelos para aquello que las diferencia, y compran soluciones estándar para lo demás.

### 5. Visualización

Herramientas para mostrar datos de forma comprensible. Cubierto en profundidad en los módulos 11 y 12 de este curso. A nivel arquitectura, lo importante es que la capa de visualización se integre con los repositorios: si tu dashboard tarda 30 segundos en cargar, el gerente deja de usarlo.

### 6. Procesos de despliegue

Seguridad, manejo de errores, auditabilidad, privacidad, respaldos. La parte menos glamorosa pero indispensable: si los datos que alimentan un modelo de riesgo crediticio no son auditables, el regulador te puede cerrar el negocio.

## Data warehouse, data lake y data lakehouse

Ya que estos términos aparecen todo el tiempo, vale la pena aclararlos con una analogía:

- **Data warehouse** = una biblioteca. Los libros (datos) están catalogados, organizados por tema, y solo entran después de pasar por un proceso de selección y clasificación. Es excelente para búsquedas predecibles, pero agregar un nuevo tipo de contenido requiere trabajo de catalogación.

- **Data lake** = un depósito de documentos. Todo entra como viene: cajas de facturas, grabaciones de audio, hojas sueltas, discos duros. Es barato y flexible, pero encontrar algo específico sin un sistema de índices es imposible.

- **Data lakehouse** = concepto más reciente que intenta combinar lo mejor de ambos: la flexibilidad del lake con el gobierno y la capacidad de consulta SQL del warehouse. Tecnologías como Delta Lake (Databricks), Iceberg y Hudi van en esta dirección.

## El ciclo de vida del dato

Para cerrar, los datos no son estáticos. Pasan por etapas, y cada una tiene sus desafíos:

1. **Adquisición:** Crear o capturar el dato en la fuente. Si el formulario de captura permite que el usuario ingrese "N/A" en el campo de edad, el dato nació mal y ningún análisis posterior lo va a arreglar del todo.
2. **Limpieza:** Detectar y eliminar datos incorrectos, incompletos o redundantes. El 25-30% del esfuerzo de un proyecto analítico.
3. **Organización y almacenamiento:** Extraer, integrar y colocar en el repositorio correcto.
4. **Mantenimiento:** Actualizar, asegurar privacidad e integridad, decidir cuándo archivar o eliminar. Como regla general, mantener sistemas analíticos cuesta $500,000 al año por cada $1,000,000 de inversión inicial (aunque con tecnologías cloud este ratio está mejorando).

## El futuro ya está acá (pero mal distribuido)

Davenport cierra su libro con tendencias que ya están entre nosotros:

- **Datos omnipresentes:** IoT, smartphones, redes sociales generando datos constantemente. Para 2017 ya había 8.4 mil millones de dispositivos IoT.
- **Analítica en el borde (*edge analytics*):** En lugar de enviar todos los datos a un centro, procesarlos donde se generan. Una plataforma petrolera analiza datos de perforación en tiempo real y ajusta la estrategia sin esperar instrucciones de tierra firme.
- **Analítica autónoma:** Sistemas que no solo analizan, sino que deciden y actúan sin intervención humana. Detectan fraude, aprueban préstamos, ajustan precios, recomiendan productos.
- **Analítica en tiempo real (o "en el momento justo"):** UPS pasó de rutas fijas a rutas optimizadas cada mañana, y pronto a rutas que cambian durante el día según tráfico y nuevos pedidos.
- **Democratización del software analítico:** Lo que antes costaba millones hoy es open-source (R, Python, RapidMiner). Pero ojo: el software bajó de precio; el talento para usarlo, no.
- **De reportes a predicción y prescripción:** Cada vez menos "¿qué pasó?" y más "¿qué va a pasar?" y "¿qué debería hacer?".
- **Minería de texto, voz e imágenes:** El análisis de datos no estructurados está en su infancia pero avanza rápido con deep learning.

## En resumen

No necesitás ser arquitecto de datos. Pero entender este mapa te convierte en un mejor analista, porque:

1. Sabés diagnosticar si un problema es de datos (no hay), de integración (están en 7 sistemas distintos), de calidad (están sucios) o de herramienta (la consulta SQL es lenta porque estás pegándole al sistema equivocado).
2. Podés pedir lo que necesitás con precisión: "Necesito acceso al data mart de ventas, no al sistema OLTP de facturación."
3. Entendés los tiempos: sabés que integrar datos de 5 fuentes lleva semanas, y no prometés el análisis para mañana.

---

⬅ [Anterior: 14.3 Trabajar con datos y con la gerencia](03-trabajar-con-datos-y-con-la-gerencia.md) &nbsp; | &nbsp; ▶ [Siguiente: 14.5 Sostenibilidad de la ventaja competitiva](05-sostenibilidad-de-la-ventaja-competitiva.md)

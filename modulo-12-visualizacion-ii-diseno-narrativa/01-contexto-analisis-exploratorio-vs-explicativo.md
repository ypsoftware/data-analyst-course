# 12.1: Contexto: análisis exploratorio vs. explicativo

**Concepto:** distinguir entre analizar datos para entenderlos vos mismo y comunicar un mensaje para que lo entienda otra persona. Son dos modos de trabajo opuestos, con reglas distintas. Confundirlos es el error número uno al presentar datos a gerencia.

> ▶ [Siguiente: 12.2 Eliminar el desorden](02-eliminar-el-desorden.md)

---

## Las cien ostras y las dos perlas

Cole Nussbaumer Knaflic abre *Storytelling with Data* con una metáfora que resume el problema en una imagen. Imaginá que sos un chef que necesita perlas para un plato. Vas al mar, abrís cien ostras, y encontrás dos perlas. El resto son conchas vacías, arena y agua turbia.

El análisis exploratorio de datos — lo que en inglés se llama EDA, *Exploratory Data Analysis* — es abrir las cien ostras. Es tu trabajo como analista: cargar el dataset, mirar distribuciones, detectar outliers, probar hipótesis, hacer gráficos de prueba, descartar caminos que no llevan a nada. Todo ese proceso es para vos. Es desordenado, iterativo, lleno de callejones sin salida. Y está perfecto que así sea.

El análisis explicativo — la comunicación — es mostrar solo las dos perlas.

El error clásico, y Knaflic lo documenta con decenas de ejemplos de la vida real, es que el analista se enamora del proceso y presenta las cien ostras. Llega a la reunión con veinte diapositivas de gráficos exploratorios, tablas de correlación, histogramas de todas las variables, y espera que el gerente "descubra" algo. Eso no va a pasar. El gerente tiene quince minutos, tres problemas urgentes en la cabeza, y cero paciencia para navegar tus callejones sin salida.

**Ejemplo concreto.** Imaginate que sos analista en una cadena de cafeterías. El gerente de operaciones te pide: "¿por qué bajó la rentabilidad el último trimestre?". Vos pasás tres días explorando: abrís el CSV de ventas por sucursal, el de costos de insumos, el de horas de personal. Hacés 47 gráficos de prueba. Descubrís que:

- Tres sucursales en el centro tuvieron una caída de ventas del 12%.
- El precio del café en grano subió un 8%, pero eso afecta a todas las sucursales por igual.
- Las sucursales del centro contrataron personal nuevo en enero, y el costo de entrenamiento fue alto.
- Las sucursales de barrio mantuvieron su margen estable.

Tu EDA te llevó a una conclusión clara: el problema no es general, son las tres sucursales del centro, y la causa principal es el costo de entrenamiento de personal nuevo combinado con menor tráfico. Esas son tus dos perlas.

El error sería llegar a la reunión y mostrar:

- Diapositiva 1: "Datos generales" — una tabla con 200 filas.
- Diapositiva 2: "Ventas por sucursal" — un gráfico de barras con 30 sucursales donde se ve una baja general.
- Diapositiva 3: "Costo de insumos" — un gráfico de línea del precio del café.
- Diapositiva 4: Análisis de correlación entre costo y margen.
- Diapositiva 5: "Horas de personal por mes".
- Diapositiva 6: Una nube de puntos que no muestra nada claro.
- Diapositiva 7: "Conclusión: hay que revisar costos".

El gerente se va sin saber qué hacer.

Lo correcto sería mostrar solo las dos perlas: "Tres sucursales del centro perdieron margen por costo de entrenamiento + menor tráfico. Propongo postergar nuevas contrataciones en el centro hasta marzo." Una diapositiva. Un mensaje.

---

## Las tres preguntas antes de tocar la herramienta

Knaflic propone que, antes de abrir Excel, Python o PowerPoint, respondas tres preguntas. No las respondas mentalmente; escribilas. Obligate a ser específico.

### ¿Quién es tu audiencia? (Who)

"No es cualquiera. Es alguien concreto."

Cuanto más específica sea tu respuesta, mejor será tu comunicación. "El equipo de marketing" es demasiado vago. "Jimena, la directora de marketing digital, que lleva tres meses en el puesto, no conoce la herramienta de email anterior, y necesita decidir si renovamos el contrato con el proveedor de email marketing en dos semanas." Esa persona existe, tiene contexto, tiene poder de decisión, y tiene un plazo.

| Genérico (débil) | Específico (fuerte) |
|---|---|
| "Los gerentes" | "El gerente de ventas regional, que reporta a la directora comercial cada viernes, y compite con otras dos regiones por presupuesto trimestral" |
| "El cliente" | "El CEO de una startup de logística que nos contrató, tiene formación financiera pero no técnica, y decide en 48 horas si renueva nuestro servicio" |
| "Todo el equipo" | "Tres analistas junior y un líder técnico, todos con al menos un año de experiencia en SQL, que necesitan replicar el análisis que hiciste" |

**Ejemplo.** Estás en una empresa de e-commerce. Preparás un análisis de abandono de carrito. Si tu audiencia es el *equipo de producto*, tu foco será: "¿en qué paso del checkout se van los usuarios? ¿Hay fricción técnica?" Si tu audiencia es *finanzas*, tu foco será: "¿cuánto dinero dejamos de ganar por abandono de carrito? ¿Qué proyectos de mejora tienen mejor ROI?" El mismo dataset, dos historias completamente distintas.

### ¿Qué necesitan saber o hacer? (What)

No es "entender los datos". Es una acción concreta que deberían tomar al terminar tu presentación. Knaflic insiste: si tu audiencia no sabe qué hacer después de verte, perdiste el tiempo de todos.

Preguntate: ¿al terminar esta presentación, mi audiencia debería...?

- ¿Aprobar un presupuesto?
- ¿Cancelar una campaña?
- ¿Contratar dos personas más para el equipo de soporte?
- ¿Cambiar el precio de un producto?
- ¿Investigar más a fondo un problema que detecté?

Si no podés responder con una acción, tu análisis todavía no está listo para comunicarse. Volvé a los datos.

**Ejemplo.** Analizaste la satisfacción de clientes y descubriste que los clientes que llaman a soporte más de dos veces por mes tienen un NPS 40 puntos más bajo. ¿Qué necesita hacer tu audiencia? "Necesito que el director de operaciones apruebe un piloto de tres meses para asignar un agente dedicado a clientes con más de dos llamadas por mes." Eso es una acción. No es "concientizar sobre la importancia del soporte".

### ¿Cómo usarás los datos para respaldar tu punto? (How)

Acá definís qué evidencia vas a mostrar y cómo. No enumeres todos los datos que recolectaste; elegí los que prueban tu punto de forma más directa.

Knaflic recomienda anotar literalmente: "Voy a mostrar [este dato específico] para probar que [esta afirmación concreta]."

| Afirmación que quiero probar | Dato que lo respalda | Cómo lo muestro |
|---|---|---|
| "El abandono de carrito se concentra en el paso de pago" | 62% de abandonos ocurren entre "ingresar tarjeta" y "confirmar compra" | Gráfico de barras horizontales con los pasos del checkout, destacando el paso de pago en naranja |
| "Los clientes premium generan 4x más ingreso pero son solo el 8% de la base" | Ingreso promedio premium: $1,200/año; estándar: $300/año | Barras lado a lado: % de clientes vs. % de ingreso, por segmento |
| "La campaña de email redujo la tasa de cancelación en 2.3 puntos" | Churn rate del grupo que recibió email: 4.1%; grupo control: 6.4% | Gráfico de línea con dos series: grupo tratamiento vs. grupo control, con sombreado del período de campaña |

---

## La historia de 3 minutos

Ejercicio que Knaflic propone en el capítulo 1: si solo tuvieras tres minutos para contar tu análisis antes de que la audiencia se vaya, ¿qué dirías? Obligate a escribirlo. En tres minutos entran aproximadamente 300 palabras, o media página. Si no podés resumir tu análisis en ese espacio, es porque no lo entendiste lo suficiente.

No es una habilidad blanda; es una prueba de claridad mental. Cuando podés explicar algo en tres minutos, lo dominás. Cuando necesitás treinta diapositivas y una hora, probablemente ni vos mismo tenés claro el mensaje.

**Plantilla para la historia de 3 minutos:**

1. **Contexto (30 segundos):** "En el último trimestre, notamos que [problema/observación]."
2. **Hallazgo principal (60 segundos):** "Analizando [datos que usaste], encontramos que [tu conclusión principal]. Específicamente, [dato más impactante]."
3. **Implicancia (60 segundos):** "Esto significa que [qué implica para el negocio]. Si no actuamos, [consecuencia]. Si actuamos, [beneficio]."
4. **Pedido (30 segundos):** "Por eso recomiendo [acción concreta]. Necesito [recurso/aprobación] para [siguiente paso]."

**Ejemplo concreto con datos de marketing.** Sos analista de una app de delivery.

> **Contexto:** En los últimos dos meses, la tasa de activación de usuarios nuevos bajó del 34% al 27%. Son 2,800 usuarios por mes que instalan la app pero nunca hacen un primer pedido.
>
> **Hallazgo principal:** El problema no está en el registro ni en la interfaz. El 71% de los usuarios que no activan abandonan entre "elegir restaurante" y "agregar ítem al carrito". Cuando miramos los datos por ciudad, en las tres ciudades donde lanzamos el nuevo catálogo visual hace dos meses, la tasa de abandono en ese paso subió 19 puntos. En el resto, se mantuvo igual.
>
> **Implicancia:** El nuevo catálogo visual — que pensábamos que mejoraría la experiencia — está generando confusión. Cada mes que lo mantenemos, perdemos aproximadamente $42,000 en valor de vida de cliente que no se activa.
>
> **Pedido:** Propongo revertir al catálogo anterior en esas tres ciudades durante dos semanas como prueba A/B. Si la tasa de activación vuelve al 34%, implementamos el catálogo anterior en todas las ciudades y rediseñamos el nuevo con tests de usabilidad antes de relanzar. Necesito que el equipo de producto asigne un diseñador UX y un desarrollador por una semana."

En tres minutos contaste todo. La audiencia entendió el problema, la causa, la urgencia y la solución.

---

## La "Big Idea"

Nancy Duarte, una de las referentes mundiales en comunicación ejecutiva que Knaflic cita extensamente, define la *Big Idea* como una sola oración que transmite tu punto de vista único, lo que está en juego, y está escrita como una oración completa con sujeto y predicado.

No es un título. No es un eslogan. No es "Análisis de ventas Q3". Es una afirmación con la que alguien puede estar de acuerdo o en desacuerdo. Eso es lo que la hace poderosa: obliga a tomar posición.

**Características de una Big Idea bien formulada:**

1. Es una sola oración (no un párrafo).
2. Expresa un punto de vista único (no dice lo obvio).
3. Comunica lo que está en juego (el "y qué").
4. Está escrita como oración completa (sujeto + predicado).

**Ejemplos de Big Ideas malas vs. buenas:**

| Mala (descripción genérica) | Buena (Big Idea) |
|---|---|
| "Análisis de retención de clientes 2024" | "Estamos perdiendo a nuestros clientes más antiguos por un problema de servicio que podemos resolver con dos cambios operativos en menos de un mes" |
| "Resultados del test A/B de la landing page" | "El nuevo diseño de landing page reduce el costo de adquisición en un 22%, lo que nos permite escalar la inversión en pauta sin perder rentabilidad" |
| "Métricas de satisfacción del call center" | "El 40% de las llamadas de reclamo se deben a un solo error en la facturación que podemos eliminar automatizando una validación — no necesitamos más agentes, necesitamos arreglar la raíz" |
| "Tendencias de tráfico web" | "Nuestro tráfico orgánico cayó 34% desde mayo porque Google cambió su algoritmo y tres de nuestras cinco páginas clave perdieron posiciones — recuperarlas requiere inversión en contenido fresco, no más pauta" |

**Ejemplo desarrollado.** Imaginate que sos el analista de una cadena de gimnasios. Preparás un informe sobre la tasa de cancelación. Tu primera versión del título dice: "Reporte de cancelaciones enero–junio". Aplicás el concepto de Big Idea de Duarte y lo transformás en:

> "Los miembros que no visitan el gimnasio en sus primeras tres semanas tienen un 73% de probabilidad de cancelar antes del mes seis — y representan el 41% de todas nuestras bajas; un programa de onboarding guiado en esas primeras tres semanas puede recuperar $280,000 anuales en membresías perdidas."

Esa oración tiene punto de vista (el problema es el onboarding, no el precio ni la ubicación), deja claro lo que está en juego ($280,000 al año), y es una oración completa. Un gerente puede decir "no estoy de acuerdo, el problema es otro" — y eso ya es una conversación productiva.

---

## Storyboarding: planificar antes de construir

Storyboarding es una técnica que Knaflic describe en el capítulo 1: planificar la estructura de tu comunicación con notas adhesivas antes de tocar ninguna herramienta. Viene del mundo del cine y la animación, donde los directores dibujan cada escena en un tablero antes de filmar.

La razón por la que esto funciona va más allá de lo organizativo. Tiene que ver con el apego emocional. Cuando pasás tres horas diseñando una diapositiva en PowerPoint — eligiendo la fuente, alineando los cuadros de texto, ajustando la paleta de colores — te enamorás de esa diapositiva. Aunque un día después te des cuenta de que no aporta al mensaje, te va a costar borrarla. Ya invertiste tiempo, ya quedó "linda". Es el equivalente visual del *sunk cost fallacy*.

Con post-its, no hay apego. Cada nota es una idea, no un diseño. Si una idea no funciona, la movés de lugar, la cambiás, la tirás a la basura. Cero drama.

**El proceso paso a paso de Knaflic:**

1. **Volcado de ideas (5 minutos).** Agarrá un post-it y escribí una idea por nota. No filtres, no juzgues. Solo sacá todo lo que tenés en la cabeza. Si estás analizando la caída de ventas, podés tener notas como: "ventas totales bajaron 8%", "el problema es solo en la región sur", "el competidor lanzó promoción agresiva en abril", "nuestros precios están 12% arriba", "recomendación: igualar precio en 3 productos clave".

2. **Agrupar (5 minutos).** Mové los post-its sobre una mesa o pared y agrupalos por tema. Vas a ver que muchas ideas son variaciones de lo mismo. Tres post-its que hablan del precio se juntan naturalmente. Dos que hablan de la competencia forman otro grupo. Esto ya es el esqueleto de tu estructura.

3. **Ordenar (5 minutos).** Dentro de cada grupo, poné las ideas en el orden en que las vas a contar. ¿Cuál introduce el tema? ¿Cuál es el remate? ¿Hay una curva de tensión — planteás un problema y después lo resolvés con datos?

4. **Podar (2 minutos).** Revisá cada grupo y preguntate: ¿si saco este post-it, se entiende igual mi mensaje? Si la respuesta es sí, afuera. Sé despiadado. Recordá las cien ostras y las dos perlas.

5. **Escribir el flujo narrativo (5 minutos).** Poné los grupos en secuencia y debajo de cada uno escribí una oración que resuma lo que la audiencia debe recordar de esa sección. Si no podés escribirlo en una oración, el grupo todavía no está claro.

**Ejemplo concreto.** Volvamos al caso de la cadena de cafeterías que perdió rentabilidad en el centro.

Volcado de ideas (post-its iniciales):
- "Margen neto bajó 3.2 puntos en Q2"
- "Solo 3 de 30 sucursales muestran el problema"
- "Las 3 están en el centro"
- "Costo del café en grano subió 8%"
- "Pero eso afecta a todas las sucursales por igual, no explica la diferencia"
- "Las 3 sucursales contrataron 5 personas nuevas en enero"
- "Costo de entrenamiento: $4,200 por empleado nuevo"
- "Tráfico peatonal en el centro bajó 11% por obras municipales desde marzo"
- "Las sucursales de barrio mantuvieron margen estable"
- "Recomendación: postergar contrataciones en centro hasta que terminen las obras"
- "Proyección: recuperar 2.1 puntos de margen sin afectar servicio al cliente"

Agrupación natural:
- **Grupo A (el qué):** baja de margen, magnitud, localización geográfica.
- **Grupo B (el por qué):** entrenamiento + obras municipales como causas.
- **Grupo C (lo que no es):** descartar el precio del café como causa, porque afecta a todos.
- **Grupo D (la recomendación):** postergar contrataciones, impacto proyectado.

Secuencia narrativa final: A → C (descartamos explicaciones fáciles pero falsas) → B (mostramos la causa real) → D (recomendación concreta).

Esa estructura, armada en menos de 20 minutos con post-its, te ahorra tres horas de PowerPoint en la dirección equivocada. Ahora sí podés abrir la herramienta y diseñar: sabés exactamente qué va en cada diapositiva.

---

## Presentación en vivo vs. documento escrito

Un error común, que Knaflic llama el problema del *slideument*, es intentar que el mismo archivo sirva como presentación en vivo y como documento de lectura. No funciona. Son dos formatos con necesidades opuestas.

| | Presentación en vivo | Documento escrito |
|---|---|---|
| **Quién controla el ritmo** | Vos (el presentador) | La audiencia (el lector) |
| **Densidad de información** | Baja. Una idea por diapositiva. La audiencia no puede "releer" si se pierde. | Alta. El lector puede volver atrás, revisar, tomar notas. |
| **Texto en pantalla** | Mínimo. Frases cortas. El texto largo compite con tu voz. | Permitido. El lector no tiene tu explicación oral, necesita contexto escrito. |
| **Nivel de detalle** | Lo esencial. El detalle fino va en la conversación posterior o en materiales complementarios. | Completo. El documento viaja solo, sin vos, y debe ser autosuficiente. |
| **Extensión típica** | 10–20 diapositivas para 20 minutos | 5–30 páginas, según la profundidad |
| **Gráficos** | Muy limpios, una sola idea cada uno | Pueden tener más capas, anotaciones, notas al pie |

El *slideument* ocurre cuando el analista sabe que va a presentar oralmente pero, "por las dudas", llena cada diapositiva con párrafos de texto, tablas con 20 columnas y notas al pie en tamaño 8. El resultado: en la presentación, la audiencia lee el texto y no te escucha. Como documento, faltan transiciones, explicaciones y contexto narrativo. Falla en ambos formatos.

**Regla práctica de Knaflic:** si vas a presentar en vivo, prepará primero la presentación. Después, si alguien pide el documento, escribí un documento aparte. Sí, es más trabajo. Pero funciona. El documento puede tener tus gráficos principales más texto explicativo, metodología, datos crudos y apéndices. La presentación solo tiene lo que la audiencia necesita recordar cuando salga de la sala.

**Ejemplo.** Sos analista en una empresa de seguros y presentás a la gerencia comercial los resultados de un análisis de renovación de pólizas.

*Versión slideument (mala):* una sola presentación de 18 diapositivas. Cada diapositiva tiene tres gráficos chiquitos, viñetas con texto en tamaño 10, y una tabla de datos al pie. En la reunión, la gerente entrecierra los ojos para leer la letra chica y te pregunta "¿a qué conclusión querés llegar?". Le enviás el PDF por email; dos semanas después nadie lo abrió.

*Versión separada (correcta):*
- **Presentación en vivo (8 diapositivas):** Diapositiva 1: "El 62% de las pólizas que no se renuevan se pierden en la primera llamada de seguimiento" (Big Idea). Diapositiva 2: un gráfico de barras simple con tasa de renovación por cantidad de llamadas. Diapositiva 3: una tabla de 3 filas con las tres razones principales de no renovación. Diapositivas 4–5: dos recomendaciones concretas (cambiar el guion de la primera llamada, asignar agente senior a clientes con póliza > $5,000). Diapositiva 6: proyección de impacto ($430,000 adicionales por año). Diapositiva 7: próximos pasos. Diapositiva 8: una sola pregunta: "¿Autorizan el piloto de 60 días?".
- **Documento escrito (6 páginas):** Incluye los mismos gráficos pero con contexto narrativo, una sección de metodología (tamaño de muestra, período analizado, exclusiones), las tablas completas con datos de respaldo, limitaciones del análisis, y un apéndice con consultas SQL usadas.

La presentación en vivo convence en 15 minutos. El documento escrito responde preguntas dos semanas después, cuando la gerente lo relee para preparar su propia presentación al directorio.

---

## Dónde estamos y hacia dónde vamos

Este módulo 12 asume que ya sabés elegir el gráfico correcto para cada tipo de dato — eso lo viste en el Módulo 11. Acá nos enfocamos en lo que viene después: contás la historia, eliminar lo que sobra, y guiar la atención de tu audiencia exactamente adonde querés que mire.

Las próximas secciones van a entrar en el detalle del diseño visual: cómo despejar un gráfico pieza por pieza (sección 12.2), cómo usar color, tamaño y posición para que el ojo vaya directo a lo importante sin que la audiencia se dé cuenta (sección 12.3), y más adelante, cómo construir una narrativa completa alrededor de tus datos (sección 12.7).

Pero todo empieza acá: sabiendo para quién estás hablando y qué querés que hagan cuando termines. Sin ese contexto, el gráfico más lindo del mundo es solo decoración.

---

▶ [Siguiente: 12.2 Eliminar el desorden](02-eliminar-el-desorden.md)

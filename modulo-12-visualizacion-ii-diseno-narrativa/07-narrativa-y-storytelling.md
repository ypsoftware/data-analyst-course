# 12.7: Narrativa y storytelling

Los datos no hablan solos. Por más impecable que sea tu análisis, si lo presentás como una lista de números y gráficos sueltos, la audiencia se va a olvidar — o peor, va a sacar conclusiones equivocadas. La diferencia entre un reporte que se ignora y uno que motiva una decisión no está en los datos: está en la historia que los envuelve.

Este capítulo une dos fuentes: Cole Nussbaumer Knaflic (*Storytelling with Data*, capítulo 7) y Claus Wilke (*Fundamentals of Data Visualization*, capítulo 29). De Knaflic tomamos la estructura narrativa y las técnicas de presentación; de Wilke, la filosofía de construir figuras que comuniquen sin fricción.

> ⬅ [Anterior: 12.6 Multipanel, títulos y tablas](06-multipanel-titulos-y-tablas.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.8 Diseño integral](08-diseno-integral.md)

---

## El poder de la historia

Knaflic abre el capítulo con un experimento mental simple: imaginate a Caperucita Roja. En una habitación de 100 personas, entre 80 y 90 recuerdan la historia con detalle — los personajes, el conflicto, el desenlace. Ahora imaginate la última presentación de PowerPoint con gráficos de barras que viste. ¿Cuántos la recuerdan?

La razón es biológica: **las historias unen una idea con una emoción**. Cuando escuchamos una historia, nuestro cerebro libera oxitocina y dopamina, lo que aumenta la empatía y la retención. Los datos sin historia activan solo las áreas de procesamiento del lenguaje — mucho menos eficientes para fijar memoria.

> **Regla de oro:** sin historia, mostrás datos. Con historia, persuadís.

En el contexto de un analista de datos, "contar una historia" no significa inventar ficción. Significa estructurar la presentación de los resultados de modo que:
- La audiencia entienda **qué problema existía**.
- Vea **cómo los datos iluminan ese problema**.
- Termine con una **idea clara de qué hacer**.

**Ejemplo concreto.** Imaginá que sos analista en una cadena de cafeterías y tu jefe te pide analizar la caída de ventas del último trimestre. Podrías llegar a la reunión y mostrar esta tabla:

| Mes | Ventas | Variación |
|-----|--------|-----------|
| Julio | $142,000 | — |
| Agosto | $138,500 | -2.5% |
| Septiembre | $127,300 | -8.1% |

Eso son datos. Pero también podrías llegar y decir:

> *"En julio éramos la cafetería favorita del centro. En septiembre, perdimos 40 clientes por día. No por el café — por la fila. Los datos de nuestra encuesta muestran que el tiempo de espera subió de 3 a 9 minutos cuando se rompió la segunda máquina de espresso. Si reemplazamos esa máquina, recuperamos $12,000 por mes."*

Eso es una historia con datos. Mismo análisis, distinto impacto.

---

## Estructura aristotélica: principio, desarrollo y final

Aristóteles identificó que toda historia efectiva tiene tres actos: **principio** (*setup*), **desarrollo** (*conflicto*) y **final** (*resolución*). Esta estructura, con más de dos mil años, es la columna vertebral de toda narrativa — incluyendo la narrativa con datos.

| Acto | Función | En una presentación de datos |
|------|---------|------------------------------|
| **Principio** | Establecer contexto, presentar personajes, crear intriga | Quién es la audiencia, qué problema enfrenta, por qué importa ahora |
| **Desarrollo** | Conflicto, tensión, obstáculos | Qué muestran los datos, qué sorpresas aparecen, qué opciones hay |
| **Final** | Resolución, clímax, cierre | Qué recomiendan los datos, llamado a la acción |

```mermaid
flowchart LR
    A1["🎬 PRINCIPIO<br/>Setup / Contexto"] --> A2["⚡ DESARROLLO<br/>Conflicto / Tensión"] --> A3["🏁 FINAL<br/>Resolución / Acción"]
    A1 -.- D1["En datos:<br/>'Las ventas cayeron 8%<br/>en el último trimestre'"]
    A2 -.- D2["En datos:<br/>'La causa principal fue<br/>la pérdida de 2 clientes<br/>corporativos grandes'"]
    A3 -.- D3["En datos:<br/>'Recomiendo diversificar<br/>la cartera con 5 clientes<br/>medianos en 6 meses'"]
```

El principio **no es** "bueno, hoy les voy a mostrar el reporte de ventas del Q3". Eso es un anuncio. El principio es plantar la semilla de una pregunta que el resto de la presentación va a responder.

**Ejemplo concreto — presentación a gerencia de marketing.** Estás presentando los resultados de una campaña de email marketing:

- **Principio:** "El mes pasado enviamos 50,000 correos. La tasa de apertura fue de 22%, la más baja en dos años. Si no cambiamos algo, estamos dejando $30,000 sobre la mesa cada mes."
- **Desarrollo:** "Analizamos los datos por día y hora de envío, por línea de asunto y por segmento de cliente. Hay una variable que explica el 70% de la caída." [Mostrás gráficos, comparás segmentos, revelás que los correos enviados los viernes a las 6 PM tienen tasa de apertura de 9% vs. 31% los martes a las 10 AM.]
- **Final:** "La recomendación es mover todos los envíos a martes, miércoles o jueves entre 9 y 11 AM. Con ese solo cambio, proyectamos recuperar 15 puntos de apertura y $25,000 de ingresos mensuales."

---

## Dos formas de persuadir: retórica convencional vs. historia

Robert McKee, guionista y teórico de la narrativa (citado por Knaflic), distingue dos formas de persuadir a una audiencia:

### Retórica convencional

Presentás datos, hechos, estadísticas y bullets. La audiencia escucha, pero **internamente debate**: busca contraargumentos, cuestiona fuentes, se distrae. Es un proceso intelectual, no emocional. El engagement es bajo.

### Historia

Unís una idea con una emoción. La audiencia baja la guardia y se involucra con el problema. No discute mentalmente porque está viviendo la historia con vos. El engagement es alto.

La diferencia práctica es brutal. Imaginá estas dos aperturas para la misma presentación:

| Retórica convencional | Historia |
|---|---|
| "Las ventas del Q3 cayeron 12% respecto al Q2. Los segmentos A y B son los más afectados. A continuación, el detalle." | "Hace tres meses nuestro producto estrella era imbatible. Hoy está perdiendo contra un competidor que ni existía en enero." |

La primera genera escepticismo. La segunda genera curiosidad. La curiosidad es el motor de la atención.

> **No se trata de elegir una u otra para siempre.** La retórica convencional funciona cuando la audiencia ya confía en vos y solo necesita los datos. La historia es necesaria cuando tenés que **cambiar una creencia, convencer para una inversión, o hacer que alguien actúe.**

---

## Conflicto y tensión narrativa

Nancy Duarte, experta en presentaciones (citada por Knaflic), describe la estructura de una gran presentación como un péndulo que oscila entre dos polos:

- **Lo que es** (la realidad actual, el problema).
- **Lo que podría ser** (la visión, la solución).

La tensión narrativa nace de esa brecha. Cuanto más grande y más clara sea la distancia entre "lo que es" y "lo que podría ser", más poderosa es la historia.

**Ejemplo concreto — reporte de operaciones.** Sos analista en una empresa de logística:

- **Lo que es:** "Nuestro tiempo promedio de entrega es de 4.7 días. El estándar de la industria es 2.1. Eso nos cuesta 18% de cancelaciones de pedido, unos $340,000 por trimestre."
- **Lo que podría ser:** "Si reducimos el tiempo de entrega a 2.5 días — algo que dos de nuestros tres centros ya lograron en pruebas piloto — las cancelaciones bajarían a 6%, recuperando $270,000 por trimestre."
- **Tensión:** la brecha entre 4.7 y 2.5 días. Los datos muestran que el centro oeste opera a 2.3 días; el centro este, a 6.1. La historia está en esa diferencia.

Plantear un problema y mostrar cómo los datos lo resuelven es el corazón de la narrativa analítica. Los datos no son el héroe — son la **herramienta** que el héroe (tu audiencia) usa para pasar de "lo que es" a "lo que podría ser".

---

## El comienzo: construir contexto

El principio de tu presentación tiene que responder estas preguntas, aunque no las digas explícitamente:

| Pregunta | Qué responde |
|----------|-------------|
| ¿Cuál es el *setting*? | Dónde y cuándo ocurre la situación |
| ¿Quién es el personaje principal? | **Tu audiencia.** No sos vos, no son los datos |
| ¿Cuál es el desequilibrio? | El problema que rompe la normalidad |
| ¿Cuál es el equilibrio deseado? | El estado al que queremos llegar |
| ¿Cómo se llega? | La solución que los datos sugieren |

**El conflicto es esencial.** Sin conflicto no hay historia. Si todo está bien y los números son planos, no necesitás presentar — alcanza con un email.

**Ejemplo concreto — presentación a gerencia de producto.** Estás analizando el *churn rate* (tasa de cancelación) de un SaaS:

> *"En enero, 94 de cada 100 clientes renovaban. Hoy renuevan 81. El problema no es el precio — es que los clientes nuevos no logran configurar la herramienta en la primera semana. Los datos de uso muestran que si un cliente crea su primer proyecto en menos de 3 días, la probabilidad de renovación es del 96%. Si tarda más de 7 días, baja al 44%."*

Fijate cómo cada elemento está ahí: setting (el SaaS, de enero a hoy), personaje principal (gerencia de producto, que puede cambiar el onboarding), desequilibrio (de 94 a 81 renovaciones), equilibrio deseado (volver a 94), solución tentativa (mejorar el onboarding en la primera semana).

---

## El medio: desarrollar "lo que podría ser"

Una vez planteado el problema, el desarrollo tiene que llevarnos hacia la solución. Knaflic sugiere incluir:

1. **Antecedentes:** ¿qué datos o eventos nos trajeron hasta acá?
2. **Contexto externo:** ¿qué pasa en el mercado o la industria?
3. **Ejemplos concretos:** casos específicos que ilustren el problema.
4. **Datos del problema:** la evidencia cuantitativa.
5. **Consecuencias de no actuar:** qué pasa si ignoramos esto.
6. **Opciones disponibles:** qué caminos hay.
7. **Beneficios de la solución recomendada:** por qué esta y no otra.

No hace falta cubrir los siete en cada presentación, pero mientras más completo esté el desarrollo, más sólida es la recomendación final.

**Ejemplo concreto.** Volviendo al caso del churn en SaaS:

1. **Antecedentes:** métricas históricas de onboarding, evolución de la tasa de renovación.
2. **Contexto externo:** tres competidores lanzaron onboarding guiado este año.
3. **Ejemplos:** el caso de "Cliente XYZ", que abandonó después de 11 días sin crear su primer proyecto.
4. **Datos:** gráfico de barras mostrando tasa de renovación por días hasta primer proyecto. Tabla con NPS segmentado por tiempo de onboarding.
5. **Consecuencias:** si no actuamos, proyectamos perder 200 clientes este año = $480,000 de ARR.
6. **Opciones:** (a) video tutorial, (b) onboarding guiado con tooltips, (c) llamada de bienvenida de 15 minutos.
7. **Beneficios de (c):** los clientes que recibieron llamada tienen 91% de retención vs. 81% del promedio. Costo: $8 por cliente. Retorno: $180 por cliente retenido.

---

## El final: llamado a la acción

El final no es "gracias por su atención" ni "¿alguna pregunta?". El final es un **llamado a la acción claro y específico**. Knaflic es contundente: si al terminar tu presentación la audiencia no sabe exactamente qué hacer, tu presentación fracasó — sin importar qué tan buenos eran los gráficos.

Un buen final:
- **Amarrá con el comienzo.** Si abriste con un problema, cerrá con la solución a ese problema.
- **Es específico.** "Aprobar un presupuesto de $5,000 para pruebas A/B en la página de checkout" es un llamado a la acción. "Optimizar la conversión" no.
- **Deja claro quién hace qué y cuándo.**
- **El último gráfico debe provocar la decisión.** No es el gráfico más bonito — es el más convincente.

**Ejemplo concreto.** Cierre de la presentación de churn:

> *"Para marzo, necesitamos que el equipo de Customer Success implemente la llamada de bienvenida para el 100% de clientes nuevos. Si lo hacemos, la proyección muestra 91% de retención a 90 días y $380,000 de ARR recuperado para fin de año. Les dejo el gráfico que compara los dos escenarios."*

Y mostrás un gráfico de líneas con dos curvas: el escenario actual (proyectado) y el escenario con llamada de bienvenida. Sin texto extra. La decisión se toma mirando ese gráfico.

---

## Flujo narrativo: cronológico vs. "lead with ending"

¿En qué orden contás la historia? Knaflic presenta dos estrategias:

### Flujo cronológico

Seguís el camino de tu análisis en el orden en que lo hiciste: empezaste con una pregunta, exploraste los datos, encontraste patrones, llegaste a una conclusión.

**Ventaja:** genera **credibilidad**. La audiencia ve tu proceso y confía en que no estás "cherry-picking" datos.

**Desventaja:** puede ser lento. La audiencia no siempre necesita vivir todo el proceso.

**Cuándo usarlo:** cuando la audiencia es escéptica, cuando no te conoce, cuando el hallazgo es polémico o sorpresivo y necesitás que "vean para creer".

### Lead with ending (empezar por la conclusión)

Arrancás con la recomendación o el hallazgo principal, y después mostrás la evidencia que lo respalda.

**Ventaja:** eficiente, directo, respeta el tiempo de la audiencia ejecutiva.

**Desventaja:** si la audiencia no confía en vos o en los datos, puede rechazar la conclusión de entrada.

**Cuándo usarlo:** cuando hay confianza establecida, cuando la audiencia pidió específicamente la recomendación, cuando el tiempo es muy limitado (5 minutos con el CEO).

| Situación | Flujo recomendado |
|-----------|-------------------|
| Presentación a tu jefe directo (confianza alta) | Lead with ending |
| Presentación a un comité que no conocés | Cronológico |
| Resultado sorpresivo que contradice la intuición | Cronológico |
| Reunión de 5 minutos con el VP | Lead with ending |
| Defensa de presupuesto | Cronológico con lead with ending en los primeros 30 segundos |

**Ejemplo concreto.** Mismo análisis, dos aperturas distintas:

*Lead with ending:* "Recomiendo cancelar la campaña de Instagram y mover el 100% del presupuesto a Google Ads. El ROAS de Google es 4.7x; el de Instagram es 0.8x. A continuación, los datos."

*Cronológico:* "Hace tres meses lanzamos campañas simultáneas en Instagram y Google Ads con presupuestos iguales. Fuimos midiendo el ROAS semana a semana. En la semana 4, Google ya mostraba 3.2x; Instagram nunca superó 1.1x. Al corte de 12 semanas, Google rindió 4.7x e Instagram 0.8x. Conclusión: recomiendo mover todo a Google."

---

## Bing, Bang, Bongo: la repetición que cementa

Knaflic introduce una técnica mnemotécnica de presentaciones llamada **Bing, Bang, Bongo**:

| Momento | Qué hacés |
|---------|-----------|
| **Bing** | Decí lo que vas a decir (introducción, anticipo) |
| **Bang** | Decilo (el contenido principal) |
| **Bongo** | Decí lo que dijiste (resumen, cierre) |

No es redundancia vacía — es **repetición estratégica**. La memoria humana fija mejor la información cuando la recibe tres veces en contextos distintos.

**Aplicación a tu presentación de datos:**

- **Bing (apertura):** "Hoy les voy a mostrar que nuestro problema de retención se resuelve con una llamada de bienvenida de 15 minutos."
- **Bang (desarrollo):** Todos los gráficos, los datos, el análisis que respalda esa afirmación.
- **Bongo (cierre):** "Como vieron, una llamada de bienvenida de 15 minutos aumenta la retención de 81% a 91%, con un retorno de $180 por cada $8 invertidos."

---

## Horizontal logic: la historia completa en los títulos

**Horizontal logic** es una técnica de verificación narrativa: si leés **solo los títulos** de cada diapositiva (o cada sección de tu reporte), uno tras otro, ¿entendés la historia completa?

Si la respuesta es no, tus títulos son descriptivos en vez de declarativos. Un título descriptivo dice *qué hay* en la diapositiva. Un título declarativo (o **action title**) dice *cuál es el punto*.

| Título descriptivo (débil) | Título declarativo / action title (fuerte) |
|---|---|
| Ventas por trimestre | Las ventas cayeron 12% en Q3, la baja más fuerte en 4 años |
| Resultados de la encuesta | El 68% de clientes considera que el precio es el principal obstáculo |
| Tasa de apertura por día | Los correos enviados el martes a las 10 AM duplican la tasa de apertura del viernes |
| Análisis de churn | Clientes sin onboarding en la primera semana tienen 2.6x más probabilidad de cancelar |

**Ejemplo concreto.** Imaginá un storyboard de 4 diapositivas para la presentación de churn:

1. *"La retención de clientes nuevos cayó de 94% a 81% en seis meses"*
2. *"El 73% de los clientes que cancelan nunca crearon su primer proyecto"*
3. *"Una llamada de bienvenida de 15 minutos sube la retención a 91%"*
4. *"Recomendación: implementar llamada de bienvenida obligatoria desde marzo"*

¿Se entiende la historia solo con los títulos? Sí. Horizontal logic check: aprobado.

---

## Vertical logic: contenido y título se refuerzan

**Vertical logic** es la verificación complementaria: en cada diapositiva (o sección), el contenido (gráfico, tabla, texto) refuerza el título, y el título anuncia exactamente lo que el contenido demuestra.

Si el título dice "Las ventas cayeron 12% en Q3", el gráfico debe mostrar de forma inmediata e inequívoca esa caída del 12%. Si el lector mira el gráfico y piensa "¿dónde está la caída del 12%?", falló la vertical logic.

**Checklist de vertical logic para cada diapositiva:**

1. ¿El título es una afirmación comprobable? (no una descripción vaga)
2. ¿El gráfico o tabla muestra evidencia directa de esa afirmación?
3. ¿El elemento visual más destacado del gráfico es justamente la evidencia del título?
4. ¿Hay texto o anotaciones que conecten explícitamente el dato con la afirmación?

**Ejemplo concreto.** Diapositiva con título "El 73% de cancelaciones vienen de clientes que no crearon su primer proyecto":

- El gráfico es un gráfico de barras apiladas que muestra: 73% no creó proyecto, 18% creó proyecto pero no lo terminó, 9% otras razones.
- La barra de 73% está en color naranja intenso; las otras dos, en gris claro.
- Una anotación sobre la barra naranja dice "73%".
- Debajo del gráfico, una línea de texto: *"De 840 cancelaciones analizadas, 613 corresponden a clientes sin proyecto creado."*

Si alguien mira esta diapositiva 5 segundos, sabe exactamente lo que el título afirma y ve la evidencia. Vertical logic: aprobado.

---

## Reverse storyboarding: verificar que el producto final coincida con el plan

El **reverse storyboarding** es un control de calidad narrativo que Knaflic recomienda antes de una presentación importante. El proceso es simple:

1. Tomá tu presentación o reporte final.
2. Extraé **una oración** que capture el punto principal de cada página o diapositiva.
3. Leé esas oraciones en orden.
4. Compará con tu storyboard original.

Si las oraciones extraídas cuentan la misma historia que planeaste, tu ejecución fue fiel al plan. Si se desvían, algo se perdió en el camino del storyboard al producto final.

**Ejemplo concreto.** Storyboard original:

> "Ventas cayeron en Q3 → la causa es el centro este → el centro oeste es el modelo a seguir → recomendación: replicar prácticas del centro oeste."

Reverse storyboarding del reporte final:

> "Hubo variaciones en las ventas → algunas regiones tuvieron problemas → hay oportunidades de mejora → se recomienda optimizar procesos."

¿Coinciden? No. El storyboard era específico, el producto final es genérico. Hay que reescribir.

---

## Fresh perspective: mostrárselo a alguien sin contexto

La última verificación de Knaflic: antes de una presentación importante, mostrale tu material a alguien que **no sabe nada del proyecto**. Un amigo, un colega de otro equipo, tu pareja. No le des contexto previo. Pedile que:

1. Mire cada diapositiva o página durante 10-15 segundos.
2. Te diga qué entendió.
3. Te diga qué no entendió.
4. Te diga qué le haría falta para entender mejor.

Lo que esa persona entienda en 15 segundos sin contexto es, probablemente, lo máximo que tu audiencia real va a captar en una presentación en vivo — donde también hay distracciones, cansancio y multitasking.

> **Regla:** si alguien sin contexto no entiende tu gráfico en 15 segundos, tu audiencia tampoco. Simplificá.

---

## Wilke capítulo 29: "Make figures for the generals"

Claus Wilke cierra *Fundamentals of Data Visualization* con un capítulo que complementa perfectamente a Knaflic. Su principio rector:

> **Una figura debe comunicar su punto de inmediato.**

Si un gráfico requiere 30 minutos de explicación para que la audiencia entienda qué está mirando, la visualización fracasó — sin importar cuán precisa sea. Wilke llama a esto *make figures for the generals*: los generales (la gerencia, los directores) no tienen 30 minutos para descifrar un gráfico. Necesitan entenderlo en segundos.

### Construir hacia figuras complejas

Wilke no dice que nunca uses gráficos complejos. Dice que los **construyas**: mostrá primero una versión simplificada, y después agregá capas de complejidad. Esto es análogo al flujo cronológico de Knaflic.

**Ejemplo concreto.** Querés mostrar la relación entre peso del auto, consumo y cantidad de cilindros:

1. **Paso 1 (simplificado):** scatter plot de peso vs. consumo. Punto: "A mayor peso, menor consumo."
2. **Paso 2 (intermedio):** mismo scatter, ahora con color por cantidad de cilindros. Punto: "Los autos de 8 cilindros son los más pesados y los que menos rinden."
3. **Paso 3 (completo):** mismo scatter, ahora con línea de tendencia por grupo de cilindros. Punto: "Para el mismo peso, un auto de 4 cilindros rinde ~10 mpg más que uno de 8."

Si mostrás el paso 3 de entrada, perdiste a la mitad de la audiencia.

### Hacer figuras memorables

Wilke introduce el concepto de **isotype plots**: gráficos que usan íconos o pictogramas repetidos en vez de barras o puntos. No son siempre la mejor opción para precisión, pero son **extremadamente memorables** — y en una presentación a gerencia, la memorabilidad puede pesar más que la precisión al detalle.

**Ejemplo concreto.** En vez de un gráfico de barras mostrando que 3 de cada 10 clientes renuevan:

```
Renovación: ██████████████████████████████ 30%
```

Usás un isotype plot:

```
👤 👤 👤 👤 👤 👤 👤 👤 👤 👤  (10 clientes)
✅ ✅ ❌ ❌ ✅ ❌ ❌ ❌ ❌ ❌  (3 renuevan, 7 no)
```

El dato es el mismo. El impacto visual y emocional es completamente distinto.

### Ser consistente pero no repetitivo

Wilke advierte contra dos extremos:

| Error | Qué pasa | Ejemplo |
|-------|----------|---------|
| **Inconsistencia** | Cambiás colores, escalas o formatos entre gráficos sin motivo | En el gráfico 1, Argentina es azul; en el gráfico 2, Argentina es roja |
| **Repetición monótona** | Usás el mismo tipo de gráfico para todo, aunque no sea el óptimo | Todo con barras: ventas con barras, correlación con barras, distribución con barras |

La regla: mismo concepto visual para la misma variable a lo largo de la presentación (consistencia); distinto tipo de gráfico para distinto tipo de análisis (variedad con propósito).

**Ejemplo concreto.** En una presentación de resultados de marketing:

- Variable "canal de adquisición": siempre el mismo color (Google = azul, Instagram = naranja, Email = verde) en todos los gráficos donde aparezca.
- Variedad de gráficos: gráfico de barras para comparar ROAS por canal, gráfico de líneas para la evolución temporal del ROAS, scatter para ROAS vs. inversión.
- Esto mantiene la consistencia cromática pero evita la monotonía visual.

---

## Poniendo todo junto: ejemplo completo de narrativa

Vamos a armar una mini-presentación completa usando todos los conceptos de este capítulo. El escenario: sos analista en una empresa de e-commerce y tenés que presentar los resultados de una campaña de descuentos.

### La historia de 3 minutos

> *"En octubre lanzamos una campaña de 20% de descuento en toda la tienda. El objetivo era aumentar ventas, pero algo salió mal: las ventas subieron, sí, pero la ganancia neta bajó. ¿La razón? El descuento atrajo a clientes que ya iban a comprar de todos modos. Los datos muestran que un descuento dirigido solo a clientes inactivos habría generado la misma cantidad de ventas nuevas con la mitad del costo. Mi recomendación: abandonar los descuentos generales y adoptar descuentos personalizados por segmento."*

| Título de diapositiva | Gráfico principal | Propósito narrativo |
|---|---|---|
| "Las ventas subieron 18%... pero la ganancia neta cayó 9%" | Gráfico de líneas con dos curvas: ventas y ganancia neta | Principio: crear tensión, plantear el problema |
| "El 64% de los compradores con descuento eran clientes activos que iban a comprar igual" | Gráfico de barras apiladas: compradores nuevos vs. activos vs. inactivos | Desarrollo: mostrar la causa raíz con datos |
| "Descuentos dirigidos a inactivos: mismo volumen incremental, 50% menos costo" | Gráfico comparativo lado a lado: campaña general vs. campaña dirigida | Desarrollo: presentar la alternativa con números |
| "Recomendación: reemplazar descuentos generales por descuentos personalizados desde diciembre" | Tabla con proyección de revenue y ahorro | Final: llamado a la acción |

**Horizontal logic check (solo títulos):** "Las ventas subieron pero la ganancia cayó. Los descuentos fueron a clientes que ya compraban. Descuentos dirigidos logran lo mismo a mitad de costo. Recomendación: cambiar la estrategia." → La historia se entiende.

**Vertical logic check (por diapositiva):** cada gráfico respalda directamente el título de su diapositiva.

**Bing, Bang, Bongo:**
- **Bing:** "Hoy les muestro que los descuentos generales nos están costando plata, y que hay una alternativa mejor."
- **Bang:** desarrollo con los 4 gráficos.
- **Bongo:** "Como vieron, cambiar de descuentos generales a dirigidos nos ahorra $45,000 por campaña sin perder ventas."

---

## Resumen de técnicas narrativas

| Técnica | De quién viene | Para qué sirve |
|---------|---------------|----------------|
| Estructura aristotélica (3 actos) | Aristóteles / Knaflic | Darle forma de historia a cualquier presentación |
| Conflicto "lo que es" vs. "lo que podría ser" | Nancy Duarte / Knaflic | Crear tensión narrativa que mantenga la atención |
| Retórica convencional vs. historia | Robert McKee / Knaflic | Elegir el tono según la audiencia y el objetivo |
| Bing, Bang, Bongo | Knaflic | Fijar el mensaje por repetición estratégica |
| Flujo cronológico vs. lead with ending | Knaflic | Decidir el orden de la narrativa según la confianza |
| Horizontal logic | Knaflic | Verificar que los títulos solos cuenten la historia |
| Vertical logic | Knaflic | Verificar que cada gráfico respalde su título |
| Reverse storyboarding | Knaflic | Verificar que el producto final coincida con el plan |
| Fresh perspective | Knaflic | Validar claridad con terceros sin contexto |
| Make figures for the generals | Wilke | Las figuras deben comunicar su punto en segundos |
| Construir figuras complejas por capas | Wilke | Mostrar versión simple primero, compleja después |
| Isotype plots | Wilke | Hacer gráficos más memorables |
| Consistencia sin monotonía | Wilke | Mismo color para misma variable; distinto gráfico para distinto análisis |

En el próximo capítulo vamos a ver cómo el diseño integral — desde las afordances hasta la estética — hace que toda esta narrativa sea no solo convincente, sino también fácil de procesar.

---

⬅ [Anterior: 12.6 Multipanel, títulos y tablas](06-multipanel-titulos-y-tablas.md) &nbsp; | &nbsp; ▶ [Siguiente: 12.8 Diseño integral](08-diseno-integral.md)

# 14.6: Ética, privacidad y responsabilidad

Llegamos a la última sección de contenido del curso. Y es, en muchos sentidos, la más importante. Porque podés dominar la estadística, escribir SQL impecable, diseñar visualizaciones que comuniquen y construir modelos predictivos precisos. Pero si hacés todo eso sin consideraciones éticas, tu trabajo puede hacer daño. Y el daño hecho con datos tiene una propiedad particular: **escala**. Un sesgo en un modelo que decide a quién se le otorga un crédito no afecta a una persona; afecta a millones.

Esta sección cubre tres grandes temas: privacidad de datos personales, sesgo en reportes y modelos, y la responsabilidad profesional del analista.

> ⬅ [Anterior: 14.5 Sostenibilidad de la ventaja competitiva](05-sostenibilidad-de-la-ventaja-competitiva.md)

---

## Datos de personas: no son números, son vidas

Cuando trabajás con datos de clientes, pacientes, empleados o ciudadanos, no estás manipulando números abstractos. Estás manipulando información sobre personas reales, con derechos, vulnerabilidades y expectativas de que esa información se use de forma legítima.

### El principio de consentimiento y propósito legítimo

Toda recolección de datos personales debería responder tres preguntas:

1. **¿La persona sabe que estamos recolectando este dato?** No alcanza con que esté enterrado en la cláusula 47 de los términos y condiciones que nadie lee. El consentimiento tiene que ser informado y específico.

2. **¿El dato se usa para el propósito para el cual se recolectó?** Si un paciente dio su historial clínico para recibir tratamiento, usar ese historial para venderle seguros de vida —sin su consentimiento explícito adicional— viola el principio de propósito legítimo.

3. **¿Estamos recolectando el mínimo necesario?** El principio de minimización dice: recolectá solo los datos que necesitás para el propósito declarado. No "todo por las dudas".

> **Ejemplo concreto:** Progressive Insurance ofrece descuentos a conductores que instalan un dispositivo Snapshot que registra su comportamiento al volante: velocidad, frenadas bruscas, kilometraje, hora del día en que manejan. La diferencia clave entre una implementación ética y una no ética está en la transparencia: Progressive le dice al cliente exactamente qué datos recolecta, cómo los usa (para calcular su prima de seguro) y qué NO hace con ellos (no los vende a terceros). El cliente da su consentimiento explícito a cambio de un descuento concreto.

Cuando el consentimiento falla, las consecuencias no son solo teóricas.

> **Ejemplo concreto — cuando falla el consentimiento a gran escala:** En 2018 se reveló que la consultora política Cambridge Analytica había obtenido datos de hasta 87 millones de usuarios de Facebook, la gran mayoría sin que lo supieran. El origen fue una app de encuesta "con fines académicos" que un investigador de la Universidad de Cambridge publicó en la plataforma: quienes la usaban daban su consentimiento, pero la app aprovechaba una función de la API de Facebook para recolectar también datos de toda la red de amigos de cada usuario, que nunca dieron consentimiento de nada. Esos datos se usaron para armar perfiles psicológicos con fines de segmentación política. Las consecuencias de negocio fueron concretas y verificables: Facebook pagó una multa de USD 5.000 millones a la FTC de Estados Unidos, sufrió un daño reputacional profundo y tuvo que rehacer por completo su política de acceso de terceros a los datos de usuarios. Cambridge Analytica, la consultora que explotó el hueco, terminó cerrando en medio de las investigaciones. La lección de gobernanza de datos: **el consentimiento no es transitivo**. Que una persona acepte tus términos y condiciones no te da derecho a los datos de las personas conectadas a ella.

> **Ejemplo concreto — experimentar con personas sin que lo sepan:** En 2014, dos casos separados mostraron el mismo problema desde ángulos distintos. Facebook publicó (junto con investigadores de Cornell) un estudio en la revista científica PNAS donde había manipulado, durante una semana, el feed de noticias de más de 680.000 usuarios —mostrándole a unos más publicaciones negativas y a otros más positivas— para medir si el estado de ánimo se "contagiaba" a través de la red social. Ningún usuario supo que participaba de un experimento ni tuvo la opción de excluirse. La propia PNAS emitió después una nota de preocupación editorial, señalando que la forma de recolectar los datos no fue del todo consistente con los principios de consentimiento informado.
>
> Ese mismo año, el cofundador de OkCupid, Christian Rudder, reconoció públicamente en el blog de la empresa que manipulaban a propósito el porcentaje de "compatibilidad" que le mostraban a algunas parejas de usuarios —a gente con 30% de compatibilidad real le decían que tenían 90%— para medir si la sola sugerencia de compatibilidad cambiaba su comportamiento (y efectivamente lo cambiaba). Su defensa fue: "si usás internet, sos sujeto de cientos de experimentos en todo momento, en cada sitio". Puede ser cierto en la práctica, pero no lo vuelve éticamente aceptable.
>
> La lección de gobernanza en ambos casos: la política de privacidad genérica que aceptaste al crear una cuenta no equivale a consentimiento informado para experimentar con vos. Si vas a manipular la experiencia de una persona con fines de investigación (no solo de mejora de producto), la buena práctica exige un proceso de revisión ética separado —en investigación académica se llama comité de ética o IRB— y, cuando sea posible, la opción real de no participar.

### El problema de definir "privacidad"

Daniel Solove, una autoridad mundial en derecho de privacidad, escribió un artículo titulado "Una taxonomía de la privacidad" que empieza así:

> "La privacidad es un concepto en desorden. Nadie puede articular qué significa. Como un comentarista observó, la privacidad sufre de 'una vergüenza de significados'."

El artículo sigue por 80 páginas intentando clasificar los distintos tipos de privacidad. Helen Nissenbaum, otra autoridad en el tema, escribió un libro de 300 páginas (*Privacy in Context*) sobre la relación entre privacidad y bases de datos masivas.

La lección para el analista: la privacidad no es un checkbox. Es un campo complejo, en evolución, donde lo que era aceptable ayer puede no serlo mañana. La responsabilidad mínima es **informarse**. Si trabajás con datos personales, dedicá tiempo a entender las regulaciones que aplican (GDPR en Europa, leyes locales de protección de datos en tu país, regulaciones sectoriales como HIPAA en salud de EE.UU.), y cuando tengas dudas, consultá con un experto.

### La tensión entre privacidad y efectividad

Hay una relación incómoda entre granularidad de datos y efectividad del análisis: **cuantos más datos personales usás, mejores predicciones hacés**. Un estudio de las universidades de Toronto y MIT mostró que después de que Europa implementó protecciones de privacidad más estrictas, la efectividad de la publicidad online cayó aproximadamente 65% en los países europeos, mientras que en países sin esas restricciones no hubo cambios.

Esto pone a las empresas en una situación difícil: proteger la privacidad reduce la efectividad del negocio. Pero reducirla demasiado puede dañar la confianza del consumidor y exponer a la empresa a riesgos legales y reputacionales. No hay una respuesta fácil; hay un balance que cada organización debe encontrar, idealmente con más peso del lado de la protección que de la explotación.

> **Ejemplo concreto — predecir algo cierto no significa que esté bien comunicarlo:** Alrededor de 2012, el periodista Charles Duhigg publicó en el New York Times cómo Target había construido un modelo que, a partir de cambios en los patrones de compra (por ejemplo, empezar a comprar suplementos de calcio y magnesio y jabón sin perfume), le asignaba a cada clienta un "puntaje de probabilidad de embarazo". La anécdota que hizo viral la historia: un padre furioso fue a un local de Target a reclamar porque le habían llegado cupones de ropa de bebé a su hija adolescente, sin saber él que ella efectivamente estaba embarazada. (Vale una aclaración honesta: el vínculo causal exacto entre el algoritmo de Target y ese episodio puntual nunca se confirmó de forma independiente; circuló como anécdota periodística, no como caso documentado por la propia Target.) Lo que sí está bien documentado es que, después de la repercusión, Target cambió su estrategia de comunicación: en vez de enviar cupones fácilmente identificables como "para embarazadas", empezó a mezclarlos con productos sin relación (cortadoras de pasto, copas de vino) para que el patrón fuera menos obvio para quien recibiera el correo. El dato inferido seguía siendo el mismo; lo que cambió fue cómo se lo mostraban al cliente.
>
> La lección de gobernanza: que una predicción sea estadísticamente correcta no significa que deba comunicarse de forma directa. Un dato inferido sobre la vida privada de una persona (embarazo, orientación sexual, situación de salud) puede revelar a terceros información que esa persona nunca eligió compartir con su entorno. La responsabilidad del analista no termina en construir el modelo; sigue en decidir cómo, cuándo y con qué nivel de sutileza se usa su resultado.

## Sesgo en reportes y métricas: los datos heredan la historia

Uno de los errores más peligrosos que puede cometer un analista es creer que "los datos son objetivos". No lo son. Los datos son el producto de decisiones humanas sobre qué medir, cómo medirlo, a quién incluir y a quién excluir. Esas decisiones heredan los sesgos —conscientes o inconscientes— de quienes las tomaron.

### Fuentes de sesgo en datos

1. **Sesgo histórico:** Si durante décadas un banco solo dio préstamos a hombres blancos de cierto perfil, los datos históricos reflejan ese sesgo. Un modelo entrenado con esos datos "aprenderá" que ser mujer o pertenecer a una minoría es un factor de riesgo, no porque lo sea, sino porque el banco históricamente excluyó a esos grupos.

2. **Sesgo de muestreo:** Si tu encuesta de satisfacción solo la responden clientes muy enojados o muy contentos, los datos no representan a la mayoría silenciosa. Ya viste esto en detalle en el Módulo 3 (escepticismo estadístico).

3. **Sesgo de definición:** Cómo definís una variable determina qué medís. Si definís "buen empleado" como "el que trabaja más horas", vas a favorecer a quienes no tienen responsabilidades familiares. No es que los datos mientan; es que la definición ya incorporó un sesgo.

4. **Sesgo de omisión:** Lo que decidís *no* medir es tan importante como lo que medís. Si tu dashboard de desempeño solo muestra ingresos y no satisfacción del cliente, estás sesgando las decisiones hacia maximizar ingresos a expensas de la experiencia del cliente.

> **Ejemplo concreto:** Provost y Fawcett cuentan una historia reveladora de sus días como data scientists en una empresa de telecomunicaciones. Estaban construyendo modelos para detectar fraude en llamadas de celulares. Un componente del modelo indicaba que "llamar desde la celda cero" aumentaba fuertemente el riesgo de fraude. Parecía un hallazgo sólido: pasaba todas las validaciones estadísticas. Pero cuando fueron a verificar con conocimiento de dominio, no encontraron la "celda cero" en ninguna lista de celdas reales. ¿Qué pasaba?
>
> Resulta que cuando se resolvía un caso de fraude en la cuenta de un cliente, las llamadas fraudulentas posteriores a la detección (pero anteriores a que el cliente recibiera la factura y reclamara) se movían a una base de datos distinta. Quien diseñó esa base decidió que ciertos campos "no eran importantes" —entre ellos, el identificador de la celda. El campo se llenó con ceros. El modelo "aprendió" correctamente que celda=0 predecía fraude, pero por una razón espuria: el diseño de la base de datos había creado una correlación artificial.
>
> La moraleja: **los datos no representan la verdad objetiva**. Representan las decisiones, creencias, sesgos y limitaciones de quienes diseñaron los sistemas que los generaron.

### Humans in the loop: el juicio humano debe permanecer

Una tentación peligrosa en la era de la inteligencia artificial es delegar decisiones importantes enteramente a los modelos. "El algoritmo dijo que no" no es una respuesta aceptable cuando lo que está en juego es el acceso a crédito, a un empleo, a libertad condicional o a un tratamiento médico.

Principios para mantener humanos en el circuito:

- **Decisiones de alto impacto requieren revisión humana.** Si tu modelo decide quién recibe un préstamo, siempre debe haber un oficial de crédito que pueda revisar y —con causa justificada— anular la decisión automatizada.
- **Los modelos asesoran, no deciden** (en contextos sensibles). Presentá el resultado del modelo como un insumo más para el decisor humano, no como la decisión final.
- **El derecho a explicación.** Si un modelo le niega un crédito a una persona, esa persona tiene derecho a saber por qué. No en términos de "el coeficiente de la variable X17 fue 0.34", sino en términos entendibles: "su solicitud fue rechazada principalmente porque su historial de pagos muestra tres atrasos en los últimos 12 meses, y porque su nivel de endeudamiento actual supera el 40% de sus ingresos."

## Transparencia: poder explicar de dónde sale cada número

Como analista, una de tus responsabilidades más concretas es la **trazabilidad**. Cada número que presentás en un reporte, dashboard o presentación debería poder rastrearse hasta su origen.

Si un gerente te pregunta "¿este número de dónde salió?", deberías poder responder:
1. De qué sistema se extrajo el dato.
2. Qué transformaciones se aplicaron (filtros, agregaciones, joins).
3. Qué definiciones se usaron (¿"cliente activo" significa que compró en los últimos 30, 60 o 90 días?).
4. Qué limitaciones tiene (¿hay datos faltantes? ¿la fuente tiene problemas de calidad conocidos?).

La transparencia no es solo una virtud ética; es **defensa propia**. Si tus números se usan para tomar una decisión que sale mal, y no podés explicar cómo los calculaste, la responsabilidad cae sobre vos.

> **Ejemplo concreto:** En el banco de Nueva York que mencionamos en la sección 14.3, los analistas produjeron un estudio de rentabilidad de sucursales impecable en lo técnico... pero no anticiparon que el ejecutivo que lo pidió no lo usaría para decidir. Si además los analistas no hubieran documentado sus supuestos (¿qué costos fijos se asignaron a cada sucursal? ¿con qué criterio?), y el estudio se filtraba a la prensa, el banco no habría podido defender sus números.

## El código de ética del analista (no oficial, pero sensato)

Para cerrar, una lista de principios que ningún curso ni empresa te va a dar por escrito, pero que separan al analista profesional del que solo sabe correr `pd.describe()`:

1. **No mientas con datos.** Parece obvio, pero la tentación de "ajustar" una visualización para que apoye tu argumento es real. Si el eje Y arranca en 50 en lugar de 0 para que una diferencia de 2% parezca enorme, estás mintiendo (Módulo 3, sección 3.5).

2. **Presentá lo que los datos dicen, no lo que querés que digan.** Si hiciste un análisis esperando encontrar que la campaña de marketing fue un éxito, y los datos muestran que no tuvo efecto... publicá eso. Tu credibilidad vale más que la incomodidad de una reunión.

3. **Documentá tus decisiones.** ¿Eliminaste outliers? ¿Con qué criterio? ¿Imputaste valores faltantes? ¿Cómo? Cada decisión metodológica es una rama en el camino; si no documentás cuál tomaste, nadie puede reproducir tu análisis (ni siquiera vos dentro de seis meses).

4. **Conocé las limitaciones de tus datos.** Antes de presentar un hallazgo, preguntate: ¿qué podría hacer que este número esté mal? Si no se te ocurre nada, probablemente no pensaste lo suficiente.

5. **Protegé los datos que se te confían.** No compartas datasets con información personal por email. No dejes una laptop con datos de clientes desbloqueada en un café. No publiques datos "anónimos" sin verificar que realmente no se pueda reidentificar a las personas (cruzar fecha de nacimiento, código postal y género reidentifica al 87% de la población de EE.UU., según un estudio clásico de Latanya Sweeney).

6. **Cuando veas algo éticamente incorrecto, hablá.** Si tu jefe te pide que "mejores un poquito los números para que el gráfico se vea mejor", o que excluyas ciertos datos que no favorecen la conclusión deseada, tu obligación profesional es negarte. Y si la presión persiste, escalar. La reputación profesional arruinada por complicidad en manipulación de datos no se recupera.

7. **Recordá que detrás de cada fila de datos hay una persona.** Cuando trabajás con datos de clientes, pacientes, empleados o ciudadanos, cada registro representa una vida real. Tratá esos datos con el mismo cuidado con el que tratarías información sobre tu familia.

## En resumen

El analista de datos tiene poder. Poder para revelar patrones que nadie ve. Poder para influir en decisiones que afectan a miles o millones de personas. Poder para contar historias con datos que cambian la dirección de una empresa.

Y como todo poder, viene con responsabilidad. La estadística, SQL y Python son las herramientas. La ética es lo que te dice cuándo y cómo usarlas.

Con esta sección cerramos el contenido del Módulo 14. Lo que sigue es el test de autoevaluación, para que midas cuánto incorporaste de estos conceptos estratégicos. Y después, el Módulo 15: tu proyecto integrador, donde vas a demostrar todo lo que aprendiste en el curso.

---
**Lecturas principales de este módulo:** Davenport capítulos 6 a 9 · Provost capítulos 13 y 14.

---

⬅ [Anterior: 14.5 Sostenibilidad de la ventaja competitiva](05-sostenibilidad-de-la-ventaja-competitiva.md) &nbsp; | &nbsp; ▶ [Test de autoevaluación](TEST-PREGUNTAS.md)

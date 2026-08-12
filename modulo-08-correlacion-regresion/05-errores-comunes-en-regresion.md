# 8.5: Errores comunes en regresión

En 2002, médicos en todo el mundo dejaron de recetar terapia de reemplazo hormonal con estrógeno a millones de mujeres menopáusicas. ¿El motivo? Durante años, estudios basados en regresión habían sugerido que el estrógeno protegía contra enfermedades cardíacas. Un estudio longitudinal de 122,000 enfermeras (Nurses' Health Study, de Harvard) encontró que las mujeres que tomaban estrógeno tenían **un tercio** de los ataques cardíacos de las que no lo tomaban. La recomendación médica era clara: tomá estrógeno, protegé tu corazón.

Y después vinieron los ensayos clínicos controlados. Resultado: el estrógeno **aumentaba** el riesgo de enfermedades cardíacas, accidentes cerebrovasculares, coágulos y cáncer de mama. La pregunta que hizo el New York Times Magazine fue brutal: *"¿Cuántas mujeres murieron prematuramente o sufrieron infartos porque tomaban una pastilla que sus médicos les recetaron para mantenerlas sanas?"* La respuesta estimada: **decenas de miles**.

¿Qué falló? No fue un error de cálculo. Los datos eran reales. La correlación era real. El problema fue interpretar una asociación estadística como una relación causal. Las mujeres que tomaban estrógeno eran sistemáticamente diferentes de las que no: tenían mejor acceso a la salud, mejores dietas, hacían más ejercicio. La regresión no logró controlar adecuadamente por esas diferencias. El estrógeno no las protegía; simplemente las mujeres más sanas eran las que tomaban estrógeno.

Este capítulo recorre los siete errores más comunes — y más peligrosos — al usar regresión, con ejemplos concretos de cada uno.

> ⬅ [Anterior: 8.4 Diagnóstico de la regresión](04-diagnostico-de-la-regresion.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.6 Práctica — correlación y regresión en Python](06-practica-correlacion-regresion-python.md)

---

```mermaid
mindmap
  root((Errores en<br/>regresión))
    No linealidad
      Antídoto: scatterplot
    Correlación ≠ causalidad
      Antídoto: experimento
    Variable omitida
      Antídoto: teoría + control
    Multicolinealidad
      Antídoto: VIF
    Extrapolación
      Antídoto: no predecir fuera de rango
    Data mining / p-hacking
      Antídoto: train/test split
    Causalidad inversa
      Antídoto: variable instrumental
```

## Error 1: Usar regresión lineal con relaciones no lineales

La regresión lineal supone que la relación entre X e Y es... bueno, lineal. Si la relación verdadera es curva, una recta va a describir mal los datos y tus conclusiones serán incorrectas.

**Ejemplo: clases de golf y puntuación.**

Imaginá la relación entre el dinero gastado en clases de golf por mes (X) y tu puntuación promedio (Y, donde menos es mejor):

- Primeras clases ($0−$200): mejora rápida, la puntuación baja.
- Clases intermedias ($200−$300): la mejora se estanca.
- Muchas clases (>$300): empeorás. Demasiadas instrucciones contradictorias te confunden.

La forma real es una curva (parecida a una U sonriente). Si metés estos datos en una regresión lineal, la computadora te va a dar una recta horizontal con pendiente ≈ 0 y concluir que las clases no afectan la puntuación. Falso. La relación existe; simplemente no es una línea recta.

**Solución:** Antes de correr la regresión, **siempre** mirá los scatterplots de Y contra cada X. Si ves curvatura, considerá transformar variables o agregar términos polinómicos (X², X³).

---

## Error 2: Confundir correlación con causalidad

Este es el rey de los errores estadísticos. Ya lo cubrimos en la sección 8.1, pero en el contexto de regresión es aún más peligroso porque la regresión te tienta con coeficientes y p-valores que "suenan" científicos.

**La regla:** una regresión, por más sofisticada que sea, solo mide asociación. Para afirmar causalidad necesitás un experimento controlado aleatorizado, o al menos métodos cuasi-experimentales muy rigurosos.

**Causalidad inversa.** Encontrás que a más clases de golf, peor puntuación. ¿Las clases son malas? No: es al revés. Cuando jugás mal, tomás más clases. La mala puntuación causa las clases, no al revés.

**Ejemplo de negocio.** Una regresión muestra que los clientes que llaman más al centro de atención tienen mayor probabilidad de cancelar el servicio. ¿Las llamadas causan la cancelación? No necesariamente: los clientes que ya están pensando en cancelar llaman para quejarse o pedir información. La intención de cancelar causa las llamadas.

**Solución para causalidad inversa:** usar variables rezagadas. En vez de predecir cancelación este mes con llamadas este mes, predecí cancelación este mes con llamadas **el mes pasado**.

---

## Error 3: Sesgo por variable omitida (omitted variable bias)

Este fue el error del estrógeno. Si omitís una variable que afecta tanto a X como a Y, el coeficiente de X va a estar **sesgado**: va a capturar el efecto de X más (parte de) el efecto de la variable omitida.

**Ejemplo: golf y salud.** Una regresión ingenua podría encontrar que los golfistas tienen más enfermedades cardíacas, cáncer y artritis que los no golfistas. ¿El golf es malo para la salud? No. La variable omitida es la **edad**. Los golfistas son en promedio mayores (la gente juega más golf al jubilarse). La edad causa tanto jugar golf como tener enfermedades. Si no incluís "edad" en el modelo, el coeficiente de "golfista" carga con el efecto de la edad y parece que el golf mata.

**Ejemplo de negocio.** Una regresión muestra que los empleados que trabajan desde casa tienen peores evaluaciones de desempeño. ¿Trabajar desde casa te hace menos productivo? Cuidado. La variable omitida puede ser "tipo de puesto": los puestos operativos (con menos autonomía, peores evaluaciones en general) pueden tener políticas de trabajo remoto más flexibles que los puestos directivos.

**Antídoto:** Pensá **antes de correr la regresión**: ¿qué variables podrían afectar tanto a X como a Y? Incluilas como controles. Si no las tenés, al menos mencioná la limitación en tus conclusiones.

---

## Error 4: Multicolinealidad ignorada

Ya cubrimos la multicolinealidad en detalle en la sección 8.3, pero vale la pena repetir el error: incluir dos predictores altamente correlacionados no sesga los coeficientes pero **infla los errores estándar** y hace que nada parezca significativo.

**Ejemplo.** Intentás explicar el rendimiento académico con "ingreso familiar" y "valor de la vivienda" como predictores separados. Tienen r ≈ 0.75. Ambas apuntan al mismo concepto subyacente (nivel socioeconómico). La regresión no sabe a cuál atribuir el efecto, los errores estándar se disparan, y podés concluir erróneamente que ninguna de las dos importa.

**Ejemplo extremo.** Incluís "temperatura en Celsius" y "temperatura en Fahrenheit" en el mismo modelo. Son la misma variable transformada. La regresión directamente no converge o arroja errores numéricos.

---

## Error 5: Extrapolación más allá de los datos

La regresión describe la relación observada **dentro del rango de tus datos**. Fuera de ese rango, no tenés idea de si la relación se mantiene.

**Ejemplo del peso de un recién nacido.** En el estudio Changing Lives, Wheelan construye una regresión para predecir peso con altura, edad, sexo, educación y otras variables. El modelo se entrenó con adultos (edad 25−90). ¿Qué predice para una recién nacida?

- Edad: 0 años. Altura: 21 pulgadas. Educación: 0 años. Ejercicio: ninguno.
- Predicción del modelo: **−19.6 libras** (la bebé real pesó 8.5 libras).

Resultado absurdo. Pero la regresión no es "tonta"; simplemente estás usando el modelo fuera de la población para la que fue construido. El modelo no vio nunca un bebé. Los coeficientes capturan relaciones entre adultos; extrapolarlos a recién nacidos no tiene sentido.

**Ejemplo de negocio.** Tu modelo de ventas se basa en datos con gasto publicitario entre $5,000 y $50,000 mensuales. El gerente pregunta: "¿qué pasaría si invirtiéramos $500,000?". **No lo sabés.** A ese nivel, la relación probablemente no es lineal (rendimientos decrecientes, saturación del mercado). Tu predicción lineal va a ser absurdamente optimista.

**Regla:** Si vas a extrapolar, hacelo con humildad, por márgenes pequeños, y advertí la limitación. Idealmente, recolectá datos en el nuevo rango.

---

## Error 6: Demasiadas variables (data mining / sobreajuste)

Si el error 3 es poner pocas variables, el error 6 es el opuesto: meter **todas las variables que tengas**, sin criterio, y quedarte con las que salen significativas. Esto se llama **data mining**, **dragado de datos** o **p-hacking**.

**El problema de las pruebas múltiples.** Cada coeficiente en tu regresión tiene una probabilidad α de salir significativo por puro azar (aunque la variable sea basura). Si α = 0.05 y tenés 20 variables predictoras completamente aleatorias, **en promedio una va a salir significativa**. Si después de ver los resultados construís una historia para justificar por qué esa variable "tiene sentido", estás haciendo mala ciencia.

**Ejemplo de Wheelan en el aula.** Un profesor pide a 40 alumnos que tiren una moneda. Los que sacan cruz se eliminan; los que sacan cara siguen. Después de 5−6 rondas, **alguien sacó 5 o 6 caras seguidas**. La probabilidad de eso es 1/32 ≈ 0.03, debajo del umbral de 0.05. ¿Ese alumno tiene "talento especial para tirar caras"? ¿Es su muñeca? ¿Su camiseta de Harvard? Obviamente no — es pura suerte. Pero si esto fuera un estudio con 32 variables basura, una saldría "significativa" y podrías escribir un paper sobre ella.

**En la vida real:** El epidemiólogo John Ioannidis examinó 49 estudios publicados en las tres revistas médicas más prestigiosas, cada uno citado más de 1000 veces. Resultado: aproximadamente **un tercio fue refutado** por investigaciones posteriores. Ioannidis estima que **la mitad de los papers científicos publicados eventualmente resultan ser incorrectos**. La combinación de muestras chicas, sesgo de publicación (solo se publican resultados positivos) y data mining produce una epidemia de hallazgos falsos.

**Solución:**
- Especificá tu modelo **antes** de ver los datos, basándote en teoría y conocimiento del dominio.
- Si explorás muchas variables, usá corrección por pruebas múltiples (Bonferroni, FDR) como viste en la [sección 7.4 (Pruebas múltiples)](../modulo-07-pruebas-hipotesis-experimentacion/04-pruebas-multiples.md).
- Validá en datos separados (train/test split).
- Reportá todas las variables que probaste, no solo las significativas.

---

## Error 7: Ignorar la regresión a la media

La **regresión a la media** es un fenómeno estadístico inevitable: si medís algo dos veces, los valores extremos en la primera medición tienden a estar más cerca del promedio en la segunda. No es una fuerza misteriosa; es simplemente que el rendimiento excepcional suele ser una combinación de habilidad + suerte, y la suerte no se repite.

**Ejemplo.** Un empleado tiene el mejor trimestre de ventas de la historia de la empresa. El gerente lo felicita efusivamente. El siguiente trimestre, sus ventas bajan (regresión a la media). El gerente concluye que "el elogio lo relajó" y decide no felicitar más a nadie. Error: la baja no fue causada por el elogio; era estadísticamente esperable.

**El peligro en regresión.** Si seleccionás un subconjunto de datos basado en valores extremos de Y y después corrés una regresión, los coeficientes van a estar sesgados por la regresión a la media.

**Ejemplo clásico: pilotos en entrenamiento.** Un instructor de vuelo observa que cuando felicita a un alumno por un aterrizaje excelente, el siguiente aterrizaje es peor. Y cuando reta a un alumno por un aterrizaje pésimo, el siguiente es mejor. Conclusión tentadora: *"el refuerzo negativo funciona; el positivo no"*. Falso. Es pura regresión a la media. Un aterrizaje excelente es en parte habilidad y en parte condiciones favorables (viento, aproximación); esas condiciones favorables probablemente no se repiten. El rendimiento "rebota" hacia el promedio sin importar lo que diga el instructor.

---

## Bonus: Las cifras semiadjuntas y la falacia post hoc

Huff dedica dos capítulos enteros a estas trampas, y se aplican directamente a cómo se reportan (y malinterpretan) resultados de regresión.

### La cifra semiadjunta (capítulo 7 de Huff)

Consiste en usar un dato **real** pero que **no prueba lo que se afirma**. El dato está adjuntado a la conclusión con alfileres: parece que prueban lo mismo, pero no.

**Ejemplo médico.** "El 27% de una gran muestra de médicos eminentes fuman Throaties, más que cualquier otra marca." El dato puede ser cierto, pero ¿los médicos saben más de tabaco que vos? No. La cifra es real pero irrelevante para decidir qué cigarrillo fumar.

**Ejemplo en regresión.** "Nuestro modelo encuentra que cada año adicional de educación aumenta el salario en $3,500 con p < 0.001." El dato es real, pero si estás discutiendo si **tu empresa** debería pagar un MBA a sus empleados, ese coeficiente general no te dice nada sobre el retorno específico de un MBA en tu industria y en tu país. La cifra es real pero semiadjunta: no contesta tu pregunta.

**Ejemplo de porcentajes sin base.** "Nuestras ventas subieron un 50% después de la campaña." ¿50% de qué? Si pasaste de 2 a 3 clientes, es 50% pero insignificante. Siempre preguntá: ¿de cuánto a cuánto?

### La falacia post hoc (capítulo 8 de Huff)

**Post hoc ergo propter hoc:** "después de esto, por lo tanto a causa de esto". Que B ocurra después de A no prueba que A causó B.

**Ejemplo clásico: fumadores y notas universitarias.** Un estudio encontró que los estudiantes que fuman tienen peores notas. Correlación real, muestra grande, todo correcto. ¿Fumar te vuelve menos inteligente? Hay al menos tres explicaciones:
1. Fumar → malas notas (¿ansiedad, distracción?)
2. Malas notas → fumar (el estrés académico lleva a fumar)
3. Una tercera variable → ambas: los estudiantes más sociables y menos estudiosos tienden tanto a fumar como a sacar peores notas.

**Ejemplo de negocio.** Una empresa envía una encuesta de clima laboral. Los empleados más insatisfechos renuncian en los siguientes 6 meses. Conclusión del gerente: "la encuesta los hizo renunciar". Post hoc. Quizás los insatisfechos ya estaban buscando trabajo antes de la encuesta. La encuesta no causó la renuncia; simplemente la midió.

**Ejemplo de Huff: solteronas y universidad.**
Un estudio de Cornell con 1,500 graduados universitarios de mediana edad encontró:
- Hombres graduados: 93% casados (vs. 83% en la población general).
- Mujeres graduadas: 65% casadas (vs. población general).

Titular tentador: "Ir a la universidad reduce las chances de casarse de las mujeres". Post hoc. Explicaciones alternativas:
- Las mujeres que van a la universidad se casan más tarde (el estudio miró a los 40−50 años; quizás a los 60 la brecha desaparece).
- Las mujeres con alta educación eligen no casarse (la universidad no "causa" soltería; la personalidad o preferencias que llevan a estudiar también llevan a no casarse).
- Las mujeres que en los años 50 iban a la universidad eran un grupo muy selecto, diferente en múltiples dimensiones.

---

## Las siete preguntas que deberías hacer ante cualquier resultado de regresión

Tomando prestada la actitud escéptica de Huff, cada vez que leas (o produzcas) un resultado de regresión, hacete:

1. **¿Falta alguna variable importante?** (sesgo por variable omitida)
2. **¿Podría la causalidad ser al revés?** (causalidad inversa)
3. **¿Las variables predictoras están muy correlacionadas entre sí?** (multicolinealidad)
4. **¿La relación es realmente lineal?** (no linealidad)
5. **¿Están extrapolando fuera del rango de los datos?** (extrapolación)
6. **¿Probaron tantas variables que alguna salió significativa de casualidad?** (data mining)
7. **¿Podría ser simplemente regresión a la media?** (valores extremos que vuelven al promedio)

Si podés responder estas siete preguntas con confianza, tu modelo de regresión es sólido. Si alguna te hace dudar, volvé a los datos y ajustá.

---
⬅ [Anterior: 8.4 Diagnóstico de la regresión](04-diagnostico-de-la-regresion.md) &nbsp; | &nbsp; ▶ [Siguiente: 8.6 Práctica — correlación y regresión en Python](06-practica-correlacion-regresion-python.md)


# 3.9: Práctica — cazadores de malas estadísticas

Ya viste las trampas. Ahora es momento de salir a cazar. Esta sección práctica te pone en el rol de detective estadístico: tu misión es encontrar estadísticas engañosas en el mundo real y desenmascararlas usando todo lo aprendido en el módulo.

> ⬅ [Anterior: 3.8 Cómo defenderse de una estadística — las 5 preguntas](08-como-defenderse-de-una-estadistica-las-5-preguntas.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

---

## Objetivos

Al terminar esta práctica, vas a poder:
- Detectar malas estadísticas en medios, publicidad y redes sociales
- Aplicar las 5 preguntas de Huff sistemáticamente
- Rediseñar un gráfico engañoso de manera honesta
- Producir un documento breve que contraste el "antes" y el "después"

---

## Ejercicio 1: Cacería individual (3 ejemplos)

**Consigna:** buscá 3 ejemplos reales de estadísticas engañosas en alguno de estos lugares:
- Noticias en diarios o portales online
- Publicidades (TV, gráfica, banners, redes sociales)
- Posts en redes sociales (Twitter/X, LinkedIn, Instagram)
- Informes corporativos o gubernamentales
- Gráficos en noticieros o videos de YouTube

Para cada ejemplo, completá la siguiente ficha:

```markdown
### Ejemplo #N

**Fuente:** [link o descripción de dónde lo encontraste]

**La estadística o gráfico original:**
[Describí o insertá una captura]

**¿Qué técnica de engaño usa?**
[Elegí de la lista: muestra sesgada, promedio mal elegido, cifras que faltan,
ruido vs. señal, gráfico engañoso (especificá: eje truncado, 3D, pictograma, etc.),
cifra semiadjunta, post hoc, cherry-picking, extrapolación, no ajusta por inflación]

**Las 5 preguntas aplicadas:**

1. ¿Quién lo dice? → [tu respuesta]
2. ¿Cómo lo sabe? → [tu respuesta]
3. ¿Qué falta? → [tu respuesta]
4. ¿Cambiaron de tema? → [tu respuesta]
5. ¿Tiene sentido? → [tu respuesta]

**¿Qué conclusión busca instalar la estadística?**

**¿Cuál sería una presentación honesta de los mismos datos?**
[Reescribí la afirmación o rediseñá el gráfico de manera que no engañe]
```

### Dónde buscar

Algunos lugares donde casi siempre encontrás ejemplos:

| Fuente | Qué buscar |
|---|---|
| **Portales de noticias** | Titulares con porcentajes sin base, comparaciones antes/después con períodos elegidos a dedo |
| **Publicidad de productos** | "9 de cada 10 recomiendan..." (sin decir cuántos encuestaron ni cómo) |
| **Redes sociales** | Gráficos sin fuentes, mapas de calor con escalas no especificadas |
| **Informes anuales de empresas** | "Crecimiento récord" en gráficos con eje Y truncado o que usan media para ingresos |
| **Debates políticos** | Cifras de empleo, inflación o pobreza con definiciones cambiantes o puntos de corte arbitrarios |
| **Infografías virales** | Pictogramas con objetos 3D, mapas con áreas que no son proporcionales al dato |

---

## Ejercicio 2: Rediseño completo de un gráfico

**Consigna:** elegí **un** gráfico engañoso de los que encontraste (o buscá uno nuevo si preferís) y rediseñalo completamente.

**Pasos:**

1. **Identificá el problema:** ¿eje truncado? ¿3D? ¿pictograma con áreas que no respetan la proporción? ¿escala no lineal? ¿datos sin ajuste por inflación o población?

2. **Extraé los datos reales:** si el gráfico tiene números, usalos. Si no, estimá a ojo. Lo importante es el rediseño, no la precisión milimétrica.

3. **Creá la versión honesta** usando la herramienta que prefieras:
   - **Python** (matplotlib, seaborn): ideal para practicar lo que viste en el Módulo 0
   - **Excel / Google Sheets**: más rápido, perfectamente válido
   - **Papel y lápiz + foto**: si no tenés acceso a una computadora, dibujalo y sacale una foto

4. **Documentá tus decisiones:** escribí 2 o 3 párrafos explicando:
   - Qué estaba mal en el gráfico original
   - Qué cambiaste y por qué
   - Qué historia cuentan los datos ahora

### Lista de verificación para un gráfico honesto

| Elemento | Bien | Mal |
|---|---|---|
| Eje Y | Empieza en cero (o tiene marca visible de truncado y motivo justificado) | Empieza en un valor arbitrario para exagerar diferencias |
| Tipo de gráfico | Elegido según el tipo de dato (barra para categorías, línea para tiempo, scatter para relación) | 3D, pictogramas con objetos que distorsionan áreas |
| Escalas | Lineales salvo que log sea necesario (y está explicitado) | Sin escalas visibles, o escalas no lineales sin aclarar |
| Color | Secuencial para valores, cualitativo para categorías, un solo punto focal | Colores flúor sin sentido, arcoíris para valores secuenciales |
| Etiquetas | Ejes con títulos claros, unidades especificadas | "Ventas" sin decir si son miles, millones, dólares o pesos |
| Título | Declarativo, cuenta el hallazgo principal | Genérico ("Ventas Q1") o sensacionalista |
| Fuente | Visible, con fecha | Ausente o vaga ("según estudios") |

---

## Ejercicio 3: De detective a autor (autoevaluación)

Tomá una estadística que hayas producido vos mismo en un trabajo, estudio o proyecto personal. Aplicale las 5 preguntas de Huff como si fueras un tercero escéptico:

1. ¿Quién lo dice? ¿Está clara tu fuente y tu posible sesgo?
2. ¿Cómo lo sabe? ¿Documentaste tu método? ¿Es replicable?
3. ¿Qué falta? ¿Incluiste dispersión, tamaño de muestra, base de porcentajes, ajuste por inflación?
4. ¿Cambiaron de tema? ¿Tus conclusiones se desprenden de los datos o diste un salto lógico?
5. ¿Tiene sentido? ¿Los resultados son plausibles? ¿Pasaron la prueba de realidad?

Si encontrás alguna debilidad, corregila. El objetivo es que internalices las 5 preguntas como un **control de calidad automático** antes de entregar cualquier análisis.

---

## Ejemplo resuelto (para que veas el formato)

### Ejemplo de referencia: "La Copa del Mundo de gráficos engañosos"

**Fuente:** captura de un noticiero deportivo

**La estadística o gráfico original:**
Gráfico de barras 3D comparando goles de dos jugadores. Jugador A: 15 goles, barra roja. Jugador B: 12 goles, barra azul. La barra roja parece 4 veces más grande que la azul porque está en primer plano y la barra azul está en segundo plano. Eje Y empieza en 10.

**Técnica de engaño:** gráfico 3D con distorsión de perspectiva + eje Y truncado.

**Las 5 preguntas:**
1. ¿Quién lo dice? → Un programa deportivo. Interés: generar debate y polémica para rating.
2. ¿Cómo lo sabe? → Los datos son reales (estadísticas oficiales de la liga).
3. ¿Qué falta? → El eje Y está truncado en 10. Desde cero, las barras serían mucho más parecidas.
4. ¿Cambiaron de tema? → No exactamente, pero la narrativa del conductor era "A le pasa el trapo a B", cuando la diferencia real es de 3 goles en 30 partidos.
5. ¿Tiene sentido? → Una diferencia de 3 goles es mínima. Un gráfico honesto mostraría dos barras casi iguales.

**Conclusión buscada:** el Jugador A es muy superior al B.

**Presentación honesta:** barras 2D con eje Y desde 0. Diferencia visible pero modesta. Título: "A (15) supera por 3 goles a B (12) en 30 partidos — diferencia de 0.1 goles por partido."

---

## Entrega y verificación

Al terminar los tres ejercicios deberías tener:

- [ ] 3 fichas completas de cacería (Ejercicio 1)
- [ ] 1 gráfico rediseñado con su documentación (Ejercicio 2)
- [ ] 1 autoevaluación de un análisis propio (Ejercicio 3)

### Criterios de verificación

| Criterio | ¿Cómo sé que lo hice bien? |
|---|---|
| Identificaste correctamente la trampa | Podés nombrar la técnica específica (no solo "es engañoso") |
| Las 5 preguntas están bien respondidas | Cada pregunta tiene una respuesta concreta, no genérica |
| El rediseño es genuinamente más honesto | Si alguien mira tu versión y la original lado a lado, la tuya da una impresión más fiel de los datos |
| La documentación es clara | Un compañero que no vio el original puede entender qué cambiaste y por qué |
| Tu autoevaluación encontró algo para mejorar | Si respondiste "perfecto" a las 5, probablemente no fuiste lo suficientemente crítico |

Si podés marcar todos los criterios como cumplidos, esta sección está completa. Si algo no cierra, volvé a la sección correspondiente del módulo antes de seguir.

---

> **En criollo:** la mejor forma de blindarte contra las malas estadísticas es producirlas vos — en un entorno controlado, con intención de aprender. Esta práctica te entrena el ojo y el criterio. Después de esto, cada vez que veas un gráfico con barras 3D o un porcentaje sin base, vas a sentir una punzada. Esa punzada es tu nuevo instinto de analista. No la ignores.

---
⬅ [Anterior: 3.8 Cómo defenderse de una estadística — las 5 preguntas](08-como-defenderse-de-una-estadistica-las-5-preguntas.md) &nbsp; | &nbsp; ▶ [Siguiente: Test de autoevaluación](TEST-PREGUNTAS.md)

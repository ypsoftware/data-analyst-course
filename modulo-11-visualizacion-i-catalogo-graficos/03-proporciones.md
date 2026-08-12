# 11.3: Proporciones

Cuando queremos mostrar cómo un todo se descompone en partes —cuota de mercado, composición del parlamento, distribución del presupuesto—, estamos visualizando **proporciones**. El gráfico arquetípico es el de torta (*pie chart*), omnipresente en presentaciones de negocio y muy cuestionado entre analistas de datos. Como veremos, no hay un único gráfico ideal para proporciones: la elección depende del mensaje y los datos.

> ⬅ [Anterior: 11.2 Cantidades y distribuciones](02-cantidades-y-distribuciones.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.4 Relaciones entre variables](04-relaciones-entre-variables.md)

---

## El gráfico de torta: ¿villano o herramienta?

El gráfico de torta divide un círculo en porciones cuya área es proporcional a la fracción del total. Es simple, familiar... y tiene mala fama. Pero **no siempre es una mala elección**.

### Cuándo un gráfico de torta funciona bien

**Ejemplo.** Composición del parlamento alemán (Bundestag) entre 1976 y 1980: CDU/CSU 243 bancas, SPD 214, FDP 39. El gráfico de torta muestra de inmediato que la coalición gobernante SPD+FDP tenía una pequeña mayoría sobre la oposición CDU/CSU. Esa relación (dos porciones adyacentes que juntas superan a la tercera) **no es obvia** en un gráfico de barras.

El gráfico de torta funciona cuando:
- Hay **pocas categorías** (3, máximo 5).
- Querés enfatizar **fracciones simples**: mitad, un tercio, un cuarto.
- La suma de algunas porciones adyacentes tiene significado político o de negocio (coaliciones, segmentos que compiten juntos).

### Cuándo un gráfico de torta falla

**Ejemplo.** Cuota de mercado de cinco empresas (A-E) durante tres años consecutivos, cada una con ~20%. Con tres tortas lado a lado, es casi imposible ver:
- Cómo cambió cada empresa año a año.
- Cómo se comparan entre sí dentro de un mismo año.
- Si la Empresa A creció más que la E, o si fue al revés.

Para series temporales de proporciones, las tortas simplemente no sirven.

### Tabla comparativa: torta vs. barras apiladas vs. barras lado a lado

| Criterio | Torta | Barras apiladas | Barras lado a lado |
|---|---|---|---|
| Muestra los datos como partes de un todo | ✔ | ✔ | ✖ |
| Permite comparar fácilmente las proporciones entre sí | ✖ | ✖ | ✔ |
| Enfatiza fracciones simples (1/2, 1/3, 1/4) | ✔ | ✖ | ✖ |
| Se ve bien con pocos datos | ✔ | ✖ | ✔ |
| Funciona con muchas porciones | ✖ | ✖ | ✔ |
| Funciona para series temporales | ✖ | ✔ | ✖ |

![Torta vs. torta desbalanceada vs. barras — tres formas de mostrar los mismos datos de proporción](files/11-03-torta-vs-barras.png)

---

## Barras lado a lado: comparar partes directamente

Cuando el foco está en **comparar las partes entre sí** y no en su relación con el todo, las barras lado a lado son la mejor opción.

**Ejemplo.** Las cinco empresas con ~20% de mercado cada una, durante tres años. En barras lado a lado:
- Vemos claramente que A y B crecieron, D y E se achicaron.
- Vemos la progresión A < B < C < D < E en 2015 y la progresión inversa en 2017.

Lo que perdemos es la noción de "esto suma 100%". En muchos casos de negocio, ese contexto es importante. Si lo es, agregá una nota o un indicador visual de que el total es 100%.

---

## Barras apiladas: lo mejor para dos partes

Las barras apiladas tienen un problema: las barras "del medio" (las que no tocan ni la base ni el techo) cambian de posición de una columna a la otra, y eso hace casi imposible compararlas visualmente. **Pero si hay solo dos partes**, ese problema desaparece.

![Barras apiladas con 2 categorías vs. 3+ categorías — las barras intermedias flotan sin base fija](files/11-03-stacked-2-vs-3.png)

**Ejemplo.** Proporción de mujeres en el parlamento de Ruanda, 1997-2016. Con solo dos categorías (hombres y mujeres), la secuencia de barras apiladas muestra una historia clarísima:
- Hasta 2003: mayoría masculina aplastante.
- 2003-2007: casi paridad.
- 2008 en adelante: mayoría femenina, llegando a casi dos tercios en 2013.

Una línea punteada en el 50% ayuda al lector a identificar el momento exacto del cruce sin saturar el gráfico con más líneas de referencia.

### Densidades apiladas: la versión continua

Cuando la variable del eje *x* es continua (no años discretos, sino edad, ingreso, etc.), podemos usar **densidades apiladas**: el equivalente continuo de las barras apiladas, obtenido mediante estimación de densidad por kernel.

**Ejemplo.** Estado de salud según la edad. Cuatro categorías (excelente, buena, regular, mala) se apilan como bandas de color. Vemos que la salud decae con la edad, pero más de la mitad de la población sigue en estado bueno o excelente hasta edades muy avanzadas.

El problema de este enfoque es que oculta cuánta gente hay en cada edad. Como hay muchos más jóvenes que viejos en la población, la franja de "salud buena" en jóvenes representa muchísima más gente que la misma franja a los 80 años.

---

## Proporciones separadas como partes del total

Para resolver el problema de "no sé cuánta gente hay en cada grupo de edad", podemos mostrar **cada categoría por separado**, superpuesta sobre la distribución total (en gris).

**Ejemplo.** Estado civil por edad. Un gráfico de densidades apiladas es un desastre: las curvas se deforman y cuesta interpretar. Pero si mostramos cada estado civil por separado —con la distribución general de fondo en gris—, vemos claramente:
- Los casados alcanzan su pico alrededor de los 38 años.
- Los divorciados alrededor de los 42.
- Los viudos alrededor de los 75.
- Los solteros dominan entre los 18 y 25.

Además, si en vez de cantidades absolutas mostramos **proporciones relativas** en el eje *y*, podemos responder preguntas como "¿a qué edad más del 50% de las personas están casadas?" (respuesta: desde los 28 años aproximadamente).

![Proporciones absolutas vs. 100% apiladas — la normalización oculta diferencias de tamaño total](files/11-03-proporciones-absolutas-vs-norm.png)

---

## Proporciones anidadas: cuando hay jerarquía

Muchas veces necesitamos desglosar proporciones por **más de una variable categórica** a la vez. Por ejemplo: material de construcción de puentes (acero, hierro, madera) **y** era de construcción (artesanal, emergente, madura, moderna). A esto le llamamos **proporciones anidadas**.

### Cómo NO hacerlo: la torta tramposa

No podés simplemente poner todas las categorías en una misma torta. Si tenés puentes de acero (45), hierro (10) y madera (15), y también puentes artesanales (30) y modernos (40), las porciones suman más del 100% porque estás contando cada puente dos veces (todo puente moderno es de acero, y todo puente artesanal es de hierro o madera).

### Mosaic plots

Un **mosaic plot** es como un gráfico de barras apiladas donde **tanto el ancho como el alto** de los rectángulos varían según las proporciones.

**Cómo se construye:**
1. Dividimos el eje *x* según la primera variable (era de construcción). El ancho de cada columna es proporcional al número de puentes en esa era.
2. Dentro de cada columna, dividimos el eje *y* según la segunda variable (material). La altura es proporcional al número de puentes de cada material dentro de esa era.

El resultado muestra, por ejemplo, que en la era moderna (columna ancha) solo hay puentes de acero, mientras que en la era artesanal (columna angosta) hay una mezcla de hierro y madera.

### Treemaps

Un **treemap** divide un rectángulo grande en rectángulos más chicos cuyas áreas representan proporciones. La diferencia con el mosaic plot es que el treemap anida recursivamente: primero dividimos por material (acero, hierro, madera), y luego subdividimos cada material por era.

**Ventaja:** los treemaps no requieren que las variables sean "ortogonales" (que toda combinación sea posible). Funcionan bien para jerarquías como país → región → estado.

**Desventaja:** comparar áreas de rectángulos con formas distintas es difícil. Dos rectángulos pueden representar la misma cantidad de puentes pero verse muy distintos por su forma. Para mitigarlo, **siempre mostrá los números** sobre las áreas.

### Gráfico de torta anidada

Podés hacer una torta con un círculo interno (material) y uno externo (era), pero es problemático: seguís contando cada puente dos veces. O podés subdividir cada porción de material en porciones más finas por era, coloreando con tonos del mismo color (verde oscuro, verde medio, verde claro para los tres tipos de puentes de madera). Es válido pero un treemap suele ser preferible: aprovecha mejor el espacio y permite etiquetas internas.

### Parallel sets

Cuando tenés **tres o más variables categóricas** y querés ver cómo fluyen las categorías de una a otra, usá un **diagrama de conjuntos paralelos** (*parallel sets*).

**Ejemplo.** Puentes de Pittsburgh desglosados por material → longitud → era → río. Bandas coloreadas conectan las categorías: las bandas verdes (madera) fluyen hacia "longitud media", luego hacia "era artesanal", luego principalmente hacia "río Allegheny". Las bandas azules (acero) se diversifican en todas direcciones.

**Consejos para parallel sets:**
- La variable que define el color debe estar en el extremo izquierdo (leemos de izquierda a derecha).
- Ordená las columnas para minimizar el entrecruzamiento de bandas.
- Con más de 4 variables, incluso con buen orden el gráfico puede volverse una maraña. Usalo con criterio.

---

## El debate de la torta: ¿es realmente mala?

La respuesta corta: **no siempre**. Knaflic dice que las tortas son "malvadas" porque el ojo humano es malo para comparar áreas y ángulos. Wilke es más matizado: dependiendo de los datos y el mensaje, una torta puede ser la mejor opción.

Mi postura: las tortas funcionan para **pocos datos, fracciones simples y cuando la relación entre porciones adyacentes importa**. Para todo lo demás —muchas categorías, series temporales, comparaciones precisas—, usá barras.

Y nunca, **nunca** uses gráficos de torta en 3D. La perspectiva distorsiona las áreas: las porciones de abajo se ven más grandes y las de arriba más chicas. Es mentir con datos, aunque no sea tu intención.

---

## Puntos clave de esta sección

- **Torta:** pocas categorías, fracciones simples, porciones adyacentes que suman significado. No para series temporales.
- **Barras lado a lado:** comparar partes entre sí. No muestran la relación con el todo.
- **Barras apiladas:** ideales con solo 2 categorías. Con más de 2, solo la barra de abajo y la de arriba son comparables.
- **Densidades parciales:** mostrá cada categoría sobre el total en gris para ver cuánto contribuye realmente.
- **Proporciones anidadas:** mosaic plots y treemaps para 2 variables. Parallel sets para 3+ variables. Siempre incluí los números.
- **Nunca 3D en gráficos de proporciones.** Distorsiona áreas y ángulos.

---

⬅ [Anterior: 11.2 Cantidades y distribuciones](02-cantidades-y-distribuciones.md) &nbsp; | &nbsp; ▶ [Siguiente: 11.4 Relaciones entre variables](04-relaciones-entre-variables.md)

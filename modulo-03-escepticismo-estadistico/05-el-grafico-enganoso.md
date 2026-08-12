# 3.5: El gráfico engañoso

Un gráfico puede decir la verdad... y sin embargo mentir. No en los números — en lo que tus ojos creen ver. El gráfico es la herramienta más poderosa de comunicación de datos, y por eso mismo es también la más peligrosa: el cerebro procesa imágenes mucho más rápido que números, y una impresión visual equivocada es casi imposible de corregir con texto. Esta sección te enseña a detectar las nueve formas más comunes en que un gráfico te engaña.

> ⬅ [Anterior: 3.4 Mucho ruido y pocas nueces](04-mucho-ruido-y-pocas-nueces.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.6 La cifra semiadjunta y la falacia post hoc](06-la-cifra-semiadjunta-y-la-falacia-post-hoc.md)

---

## El eje Y truncado: la diferencia que no lo es

Es el truco más común y el más efectivo. Consiste en cortar el eje vertical para que una diferencia mínima parezca enorme.

> **Ejemplo:** ventas mensuales de dos sucursales de "Supermercados El Roble":
> - Sucursal Centro: ₲ 145,000,000
> - Sucursal Norte: ₲ 147,500,000
>
> Diferencia real: menos del 2 %.

```
Eje Y desde 0:               Eje Y desde 144,000,000:
150M  ██ ██                   147.5M            ██
100M  ██ ██                   146.0M      ██
 50M  ██ ██                   145.0M      ██
  0M  ██ ██                   144.0M      ██
      C   N                          C   N
```

En el gráfico de la izquierda, las barras son prácticamente iguales. En el de la derecha, la barra N parece el doble o el triple de C. El dato es el mismo. La percepción no.

**¿Siempre está mal truncar?** No necesariamente. Si estás graficando temperaturas corporales humanas — un rango relevante de 35 °C a 42 °C — arrancar desde 0 °C es ridículo. En ese contexto la diferencia entre 37 °C y 39 °C es una fiebre alta vs. normal, y **merece** verse. La clave está en dos cosas:

1. **No truncar para exagerar.** Si truncás el eje para hacer que una diferencia del 1.7 % parezca una crisis, estás manipulando.
2. **Si truncás, avisá.** Un eje que arranca en 144,000,000 debe tener una marca visual clara — un quiebre, una línea más gruesa, una anotación — que indique que no empieza en cero.

---

## El gráfico de una dimensión... que parece de tres

Una barra representa una cantidad. Dos barras, el doble de altas, representan el doble. Hasta ahí, todo bien.

Pero cuando convertís una barra en un **objeto tridimensional** (una bolsa de dinero, una bolsa de cemento, una persona, un silo), el problema estalla. Si duplicás la altura, también duplicás el ancho... y la profundidad. Tu ojo percibe el doble de alto, el doble de ancho y el doble de profundo. Resultado: el objeto parece **ocho veces más grande** (2 × 2 × 2).

### Las bolsas de cemento: 12 mil vs. 24 mil

Querés comparar el salario mensual de un obrero industrial (₲ 4,800,000) con el de un obrero agrícola (₲ 2,400,000). La diferencia real es **2 a 1**.

Hacés un pictograma: una bolsa de cemento para el agrícola, dos bolsas para el industrial. Correcto y honesto.

Pero si en vez de dos bolsas hacés **una sola bolsa el doble de alta**, el área en la página es **4 veces** mayor (2×2). Y como tu cerebro interpreta la bolsa como un objeto 3D, el volumen percibido es **8 veces** mayor (2×2×2).

El dato sigue diciendo 2×. Tu cerebro percibe 8×. La impresión que queda es la del cerebro, no la del dato.

> La revista "Negocios Hoy" hizo exactamente esto con bolsas de dinero comparando salarios. La "Cámara de la Construcción" lo hizo con camiones de carga, mostrando uno actual que parecía **tres** veces más grande que el de hace una década, cuando la diferencia real era de 1.3×. "Casi uno y medio" convertido visualmente en "tres".

### Los silos que crecieron

Entre 1995 y 2025, la capacidad de almacenamiento de granos del país pasó de 6 millones a 22 millones de toneladas. Un aumento real de 3.7×. Si dibujás un silo de 2025 casi cuatro veces más alto que el de 1995, el lector apurado puede concluir que **los silos son más altos ahora**. No que hay más — que son más altos. Y el lector se va con una imagen mental completamente equivocada de lo que cambió.

---

## El "gee-whiz graph": impresiona pero no informa

Este tipo de gráfico se ve en todas partes: muchos efectos visuales, brillos, sombras, colores flúor, degradados, íconos gigantes... y cero sustancia. Líneas que trepan como cohetes pero no tienen números en los ejes. Barras que impresionan pero no podés saber si representan millones o centavos.

> **Ejemplo clásico:** un gráfico en la revista "Negocios Hoy" — una publicación para ejecutivos — mostraba la tendencia ascendente del negocio de una consultora de marketing. La línea subía de manera impresionante. Pero **los ejes no tenían números.** Con total honestidad, esa línea podía representar un crecimiento explosivo (facturación triplicándose) o un crecimiento microscópico (un par de millones más al año).

**Regla:** si un gráfico no tiene escalas numéricas en los ejes, no es un gráfico — es un dibujo. Tratalo como tal.

---

## Gráficos 3D: distorsión garantizada

Un gráfico de torta en 3D tiene las porciones del fondo visualmente más chicas y las del frente más grandes. Un gráfico de barras en 3D sufre de perspectiva: las barras del fondo parecen más chicas aunque representen valores mayores. La tercera dimensión **siempre** distorsiona la percepción de las proporciones. No hay forma de hacer un gráfico 3D que sea visualmente honesto.

> **Regla simple:** si necesitás recurrir al 3D para que tu gráfico sea "interesante", tu dato no lo es. Volvé al 2D y buscá una historia mejor que contar.

---

## El mapa que oscurece en vez de iluminar

Los mapas son una categoría especial de gráfico engañoso. Un ejemplo clásico: el mapa de "La Sombra Que Oscurece" distribuido por "Banco del Horizonte".

El mapa sombreaba los departamentos al norte del río para mostrar que el gasto del gobierno central igualaba el ingreso total de la población de esos departamentos. La idea era asustar: ¡mirá cuánto territorio "se come" el gobierno!

El truco: los departamentos sombreados son **enormes en área pero chicos en población**. Ocupan mucho en el mapa porque los departamentos del norte son grandes geográficamente, pero tienen poca gente. Si el banco hubiera querido ser honesto, habría sombreado un conjunto de distritos con **área total proporcional a su ingreso total**, como el área metropolitana más algunos vecinos. Pero ese mapa habría sido mucho menos impresionante.

> **Doble engaño:** los diarios y revistas que reproducían este mapa sabían que era engañoso. Los libros de texto de visualización de datos ya lo habían denunciado como ejemplo de mapa deshonesto. Lo reprodujeron igual. Porque un mapa que asusta vende más que uno que informa.

---

## Escalas no lineales mal etiquetadas

Una escala logarítmica es perfectamente legítima para ciertos tipos de datos (crecimiento exponencial, órdenes de magnitud). Pero si usás una escala logarítmica y:
- No lo aclarás en ninguna parte
- La audiencia no está familiarizada con ese tipo de escala

...entonces tu gráfico engaña. Una línea que sube suavemente en escala logarítmica puede representar un crecimiento explosivo en términos reales.

> **Regla:** si cambiás la escala, etiquetala. Si usás log, que el lector lo sepa.

---

## El gráfico que cambia de unidad a mitad de camino

Algunos gráficos comparan dos variables con escalas tan distintas que necesitás dos ejes Y (izquierdo y derecho). Esto es válido, pero peligroso: si manipulás las escalas de los dos ejes, podés hacer que dos curvas se crucen o se separen a voluntad.

> **Ejemplo:** un gráfico de la "Secretaría de Desarrollo Económico" con "salarios medios" (eje izquierdo, ₲ 0–₲ 8M) y "ganancias empresariales" (eje derecho, ₲ 0–₲ 3,000M). Si comprimís el eje izquierdo y expandís el derecho, las curvas pueden mostrar lo que vos quieras: que los salarios crecen más que las ganancias, o al revés.

---

## Señales de alerta para detectar un gráfico engañoso

| Señal | Qué buscar |
|---|---|
| Eje Y no empieza en cero | ¿La diferencia se vería igual desde cero? ¿Hay una marca de truncado visible? |
| Ejes sin números | Si no hay escalas, es un dibujo, no un gráfico |
| Objetos 3D o pictogramas | Compará alturas, no áreas ni volúmenes. El número es lo único que importa |
| Efectos visuales excesivos | Brillos, sombras, degradados, íconos, colores flúor: todo distrae del dato |
| Mapas con sombreado por área | ¿El área sombreada es proporcional al dato, o solo geográficamente grande? |
| Dos ejes Y con escalas distintas | ¿La relación visual entre las curvas cambia si ajusto las escalas? |

---

## La tabla: cuando los números hablan solos

A veces lo más honesto es **no hacer un gráfico**. Si tenés tres o cuatro números precisos que necesitás comparar, una tabla limpia es superior a cualquier gráfico:

> | Trimestre | Ventas | Margen |
> |---|---|---|
> | Q1 | ₲ 3.8M | 13 % |
> | Q2 | ₲ 4.1M | 15 % |

Decidir **no** graficar también es una decisión de diseño. Y a veces es la correcta.

---

> **En criollo:** un gráfico es una historia contada con formas. Como toda historia, puede ser veraz o tendenciosa. El analista que mira un gráfico no se fija solo en si los datos son correctos — se fija en si la historia que el gráfico cuenta se corresponde con los datos. Si hay un abismo entre lo que ves y lo que dicen los números, el gráfico miente. Aunque los números digan la verdad.

---
⬅ [Anterior: 3.4 Mucho ruido y pocas nueces](04-mucho-ruido-y-pocas-nueces.md) &nbsp; | &nbsp; ▶ [Siguiente: 3.6 La cifra semiadjunta y la falacia post hoc](06-la-cifra-semiadjunta-y-la-falacia-post-hoc.md)

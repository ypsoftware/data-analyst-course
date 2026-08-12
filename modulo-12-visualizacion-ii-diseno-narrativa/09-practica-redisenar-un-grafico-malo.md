# 12.9: 🔧 Práctica — rediseñar un gráfico malo

En esta práctica vas a aplicar todos los principios del módulo — los de Knaflic (diseño y narrativa) y los de Tufte (integridad gráfica) — para transformar un gráfico desordenado en comunicación efectiva. Vas a pasar de un gráfico que confunde a uno que convence.

> ⬅ [Anterior: 12.8 Diseño integral](08-diseno-integral.md)

---

## Objetivo

Transformar un gráfico que viola casi todos los principios de buena visualización en uno que comunique un mensaje claro, con elementos visuales justificados y una historia detrás.

Al terminar, vas a tener:
- Un gráfico rediseñado en Python (matplotlib/seaborn).
- Un análisis documentado de cada decisión de diseño.
- Un storyboard de 3 diapositivas que cuente la historia.

---

## Material de partida: el gráfico del caos

Imaginá que llegás a tu puesto de analista en una cadena de tiendas de electrónica, y te pasan este gráfico del reporte mensual de ventas. Lo hizo el analista anterior. No te dan los datos crudos — solo el gráfico y la tabla de abajo.

### El gráfico (describimos sus pecados)

Es un **gráfico de barras 3D** con las siguientes características:

- **Título:** *"Ventas Mensuales"* (centrado, Arial 11pt, gris oscuro)
- **Eje Y:** truncado, empieza en $60,000 en vez de $0. Etiqueta: *"Ventas"*, sin unidad de medida.
- **Eje X:** meses de enero a diciembre, en inglés (Jan, Feb, Mar...), fuente 8pt.
- **Barras:** efecto 3D con sombra y degradado azul metálico. Cada barra tiene un color levemente distinto (escala tipo arcoíris porque el analista aplicó "variación de color por punto").
- **Gridlines:** horizontales y verticales gruesas, color negro sólido (#000000).
- **Leyenda:** abajo a la derecha, dentro de un recuadro gris con borde negro. Texto: *"Ventas 2026"* (una sola serie, no hace falta leyenda).
- **Fondo:** gris claro con borde negro de 2px en todo el gráfico.
- **Anotación:** ninguna. No sabés por qué ciertos meses suben o bajan.
- **Efectos adicionales:** las paredes laterales del efecto 3D (el "piso" y la "pared izquierda") agregan 9 líneas diagonales que no representan ningún dato.

### Los datos

Lo que el gráfico intenta mostrar:

| Mes | Ventas ($) |
|-----|-----------|
| Enero | 82,000 |
| Febrero | 79,500 |
| Marzo | 85,200 |
| Abril | 88,100 |
| Mayo | 84,300 |
| Junio | 91,700 |
| Julio | 78,400 |
| Agosto | 87,900 |
| Septiembre | 72,300 |
| Octubre | 94,600 |
| Noviembre | 98,200 |
| Diciembre | 105,000 |

### Información adicional de contexto (para tu historia)

Investigando un poco más, descubriste datos extra que el gráfico original omite y que explican los movimientos:

- **Enero - marzo:** ventas estables. Sin campañas especiales.
- **Abril:** leve suba por lanzamiento de una nueva línea de notebooks.
- **Junio:** pico por campaña del Día del Padre (la tienda hizo 15% de descuento en todo).
- **Julio:** caída post-campaña y vacaciones de invierno (el local principal estuvo cerrado 4 días por refacciones).
- **Septiembre:** la caída más pronunciada. Un competidor abrió una tienda a 200 metros con precios 20% más bajos en productos equivalentes. Además, la tienda redujo su inversión publicitaria en redes sociales a la mitad.
- **Octubre - diciembre:** recuperación fuerte. En octubre se respondió al competidor con un programa de fidelización (clientes frecuentes obtienen 10% de descuento acumulable). Noviembre incluye Black Friday y Cyber Monday. Diciembre es temporada navideña.

---

## Paso 1 — Análisis del contexto

Antes de tocar un solo píxel, definí:

### ¿Quién es la audiencia?

**La gerencia general de la cadena de electrónica.** Tres personas: el CEO, el director comercial y el CFO. Tienen 10 minutos en la agenda para este tema. No son analistas de datos. Quieren saber:

- ¿Cómo estamos?
- ¿Hay algún problema?
- ¿Qué hacemos al respecto?

### ¿Qué necesitan saber?

No necesitan saber las ventas de cada mes individual. Eso lo pueden ver en una tabla si les interesa. Necesitan saber **la historia**: hubo una amenaza competitiva en septiembre, se respondió con un programa de fidelización en octubre, y las ventas no solo se recuperaron sino que superaron los niveles previos. Diciembre fue el mejor mes del año.

### ¿Cuál es la Big Idea?

> *"Tras una caída en septiembre por la entrada de un competidor, la respuesta con fidelización revirtió la tendencia y llevó las ventas a un máximo histórico en diciembre."*

### La historia de 3 minutos

> *"Este año arrancó estable, con ventas alrededor de $82,000 por mes. En junio tuvimos un pico por el Día del Padre. Pero en septiembre, cuando un competidor abrió a 200 metros con precios más bajos, nuestras ventas cayeron a $72,300 — el peor mes del año. En vez de entrar en una guerra de precios, respondimos con un programa de fidelización en octubre. El resultado: las ventas no solo se recuperaron, sino que llegaron a $105,000 en diciembre con la temporada navideña — un 27% más que el promedio del primer semestre. Mi recomendación es profundizar el programa de fidelización y mantener la inversión publicitaria que recortamos en septiembre."*

---

## Paso 2 — Eliminar el desorden (clutter)

Aplicamos el método de Knaflic: cada elemento del gráfico pasa el test de tolerancia. ¿Suma claridad? Si no, se elimina.

| Elemento del gráfico original | ¿Suma claridad? | Decisión | Por qué |
|------------------------------|-----------------|----------|---------|
| Efecto 3D en barras | No | **Eliminar** | Distorsiona la percepción: la barra de $105,000 parece desproporcionadamente más grande porque el 3D agranda el volumen, no solo la altura. Viola el principio de tinta proporcional. |
| Paredes laterales 3D (piso y pared) | No | **Eliminar** | Son puro chartjunk. No representan ningún dato. |
| Sombra y degradado azul metálico | No | **Eliminar** | Distraen sin informar. El degradado no codifica ninguna variable. |
| Colores distintos por barra (arcoíris) | No | **Eliminar** | La variación de mes no es una variable categórica que necesite colores distintos. Es ruido visual. |
| Gridlines horizontales gruesas negras | No | **Eliminar o atenuar** | Unas pocas gridlines grises muy tenues pueden ayudar, pero negras y gruesas compiten con los datos. |
| Gridlines verticales | No | **Eliminar** | En un gráfico de barras con 12 meses, las gridlines verticales no ayudan a leer ningún valor. |
| Borde negro del gráfico (2px) | No | **Eliminar** | Encierra el gráfico innecesariamente. El espacio en blanco delimita mejor. |
| Fondo gris claro | No | **Eliminar** | El gris no agrega información. Fondo blanco maximiza el contraste con los datos. |
| Leyenda con una sola serie | No | **Eliminar** | Si hay una sola serie, no hace falta leyenda. Es redundante. |
| Recuadro gris con borde en la leyenda | No | **Eliminar** | Si ya eliminamos la leyenda, esto también desaparece. |
| Eje Y truncado (empieza en $60,000) | No | **Corregir** | Viola integridad gráfica. Exagera visualmente las diferencias entre meses. |
| Eje Y sin unidad | No | **Corregir** | "Ventas" no dice si son dólares, miles de dólares o unidades vendidas. |
| Nombres de meses en inglés | No | **Corregir** | Audiencia hispanohablante. Usar español o abreviaturas estándar (Ene, Feb, Mar...). |
| Título "Ventas Mensuales" | No | **Reemplazar** | Es descriptivo, no declarativo. No cuenta nada. |
| Falta de anotaciones | — | **Agregar** | El gráfico no explica por qué septiembre cayó ni por qué octubre-diciembre se recuperó. Las anotaciones convierten datos en historia. |

---

## Paso 3 — Dirigir la atención (atributos preatentivos)

### Punto focal

El punto focal de esta historia es **septiembre y la recuperación posterior**. Queremos que el ojo vaya primero a la barra más baja (septiembre, la caída por el competidor) y después siga el camino de la recuperación (octubre → diciembre).

### Estrategia de atributos preatentivos

| Elemento | Atributo preatentivo | Propósito |
|----------|---------------------|-----------|
| Barra de septiembre | **Color intenso** (naranja/rojo) + **anotación directa** | Señalar el problema: el peor mes, el punto de inflexión |
| Barras de octubre-diciembre | **Color distinto al resto** (verde o azul distintivo) | Señalar la recuperación: la respuesta funcionó |
| Resto de barras (ene-ago) | **Gris** | Contexto, no compiten por la atención |
| Anotaciones (competidor, fidelización) | **Texto + líneas de referencia** | Explicar los porqués sin que el lector tenga que adivinar |
| Título | **Negrita, tamaño grande** | Primer punto de contacto visual |

### Jerarquía visual resultante

1. **Título** (lo primero que se lee, arriba a la izquierda).
2. **Barra de septiembre** en naranja, con la anotación "Competidor abre a 200m".
3. **Barras de recuperación** (oct-dic), en verde, con anotación.
4. **Barras de contexto** (ene-ago) en gris, como referencia.
5. **Eje Y y etiquetas**, en gris medio, para consulta si hace falta.

---

## Paso 4 — Verificar integridad gráfica

### Cálculo del *lie factor* aproximado del gráfico original

El *lie factor* de Tufte se calcula como:

```
Lie Factor = (tamaño del efecto en el gráfico) / (tamaño del efecto en los datos)
```

Un lie factor de 1 es ideal. Mayor que 1 exagera; menor que 1 minimiza.

En el gráfico original, el eje Y está truncado en $60,000 en vez de $0. Veamos cómo afecta esto a la percepción de la diferencia entre el peor mes (septiembre, $72,300) y el mejor mes (diciembre, $105,000).

**Datos reales:**
- Diferencia real: $105,000 - $72,300 = $32,700
- Rango real de los datos: $105,000 - $72,300 = $32,700 (sobre una base de $0, el máximo es $105,000)
- Proporción real: diciembre es 1.45 veces septiembre (105,000 / 72,300).

**En el gráfico con eje truncado (empieza en $60,000):**
- Altura visual de septiembre: 72,300 - 60,000 = 12,300 unidades del eje
- Altura visual de diciembre: 105,000 - 60,000 = 45,000 unidades del eje
- Proporción visual: 45,000 / 12,300 ≈ 3.66

```
Efecto en los datos: diciembre / septiembre = 1.45
Efecto en el gráfico: 3.66
Lie Factor = 3.66 / 1.45 ≈ 2.52
```

**El gráfico original exagera la diferencia entre el mejor y el peor mes en un factor de ~2.5.** La audiencia percibe que diciembre fue 3.66 veces más grande que septiembre, cuando en realidad fue solo 1.45 veces. Esta distorsión es grave.

### Ajuste en el nuevo diseño

Para el nuevo gráfico, el eje Y **debe empezar en $0**. Esto respeta el principio de tinta proporcional: la barra de $105,000 debe verse exactamente 1.45 veces más alta que la de $72,300.

Si consideramos que el rango de interés está entre ~$70,000 y ~$105,000 (una variación de ~$35,000), y el rango total desde $0 es de $105,000, las diferencias entre meses van a ser sutiles. ¿Es eso un problema? No — es la **representación honesta** de los datos. La variación mensual real es de aproximadamente ±15% alrededor de un promedio de ~$87,000. Un gráfico honesto muestra eso.

> **Alternativa (si el foco está en la variación, no en la magnitud):** podés usar un gráfico de línea en vez de barras. Las líneas no necesitan empezar en $0 para ser honestas — el ojo compara pendientes, no áreas. Pero si usás barras, el eje debe empezar en $0. Punto.

Para este ejercicio, vamos a usar **barras con eje desde $0**, pero también vamos a agregar una línea de tendencia o anotaciones que hagan visible el patrón sin depender de la exageración visual.

---

## Paso 5 — Color

### ¿Qué tipo de paleta necesitamos?

Tenemos 12 meses. No son categorías independientes (no es "productos A, B, C") sino **puntos en una secuencia temporal con significado narrativo**. La paleta debe reflejar la historia: normalidad (gris), crisis (naranja), recuperación (verde).

Es una paleta **cualitativa** de 3 colores con propósito narrativo.

### Paleta elegida

| Rol | Color | Código HEX | Justificación |
|-----|-------|-----------|---------------|
| Contexto (ene-ago, excepto sep) | Gris medio | `#B0B0B0` | Neutro, no compite por la atención. Sugiere "lo normal". |
| Crisis (septiembre) | Naranja intenso | `#E6550D` | Color cálido de alerta. Universalmente asociado a advertencia. |
| Recuperación (oct-dic) | Verde azulado | `#238B45` | Color asociado a crecimiento, mejora, "positivo". |
| Línea de tendencia (opcional) | Gris oscuro | `#555555` | Sutil, no compite con las barras pero guía el ojo. |

### Verificación de accesibilidad para daltonismo (CVD)

Aproximadamente el 8% de los hombres tiene alguna forma de daltonismo (deuteranopia o protanopia, que afectan la distinción rojo/verde). Verifiquemos:

- **Naranja (`#E6550D`) vs. Gris (`#B0B0B0`):** el naranja es más oscuro y saturado que el gris. Una persona daltónica puede no ver la diferencia de tono, pero sí va a ver la diferencia de **luminosidad**. OK.
- **Verde (`#238B45`) vs. Gris (`#B0B0B0`):** mismo caso — el verde es más oscuro que el gris. Diferencia de luminosidad clara. OK.
- **Codificación redundante:** además del color, cada barra especial tiene una **anotación textual directa** que explica su significado. Si alguien no distingue el naranja del gris, el texto "Competidor abre" le da la misma información. OK.

> **Consejo:** si querés validar tu paleta, usá herramientas como [Coblis](https://www.color-blindness.com/coblis-color-blindness-simulator/) o [ColorBrewer](https://colorbrewer2.org) con el modo "colorblind safe" activado.

---

## Paso 6 — Títulos y etiquetas

### Título declarativo

En vez de "Ventas Mensuales", el nuevo título:

> **"Tras la caída de septiembre por un competidor, el programa de fidelización impulsó las ventas a un récord en diciembre"**

Es largo, sí. Pero comunica la historia completa. La audiencia ejecutiva no necesita leer el gráfico después de leer el título — ya sabe qué va a ver. El gráfico es la evidencia del título.

### Etiquetas de ejes

| Eje | Etiqueta | Tamaño | Observaciones |
|-----|----------|--------|--------------|
| Eje X | (sin etiqueta — los meses son autoexplicativos) | — | Solo las abreviaturas de los meses debajo de cada barra: Ene, Feb, Mar... en 11pt. |
| Eje Y | Ventas (miles de USD) | 11pt | Formatear los ticks como $80K, $90K, $100K para ahorrar espacio y ser más legibles. |
| Nota al pie | Fuente: sistema de facturación interno. Período: enero-diciembre 2026. | 9pt, gris claro | Transparencia sobre la fuente. |

### Anotaciones directas

Sobre el gráfico, agregamos tres anotaciones que cuentan la historia:

1. **Sobre la barra de septiembre** (naranja): una flecha que apunta hacia abajo con texto:
   > *"Competidor abre a 200 m\ncon precios -20%.\nVentas: $72,300"*

2. **Sobre la barra de octubre** (verde, primera de la recuperación): una flecha que apunta hacia arriba con texto:
   > *"Lanzamiento programa\nde fidelización.\nVentas: $94,600"*

3. **Sobre la barra de junio** (gris, evento normal): texto pequeño opcional para contexto:
   > *"Día del Padre\n(-15% dto.)"*

---

## Paso 7 — Crear el gráfico en Python

A continuación, el código completo para generar el gráfico rediseñado con Matplotlib y Seaborn.

```python
import matplotlib.pyplot as plt
import numpy as np

# ── Datos ──────────────────────────────────────────────────
meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun',
         'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
ventas = [82000, 79500, 85200, 88100, 84300, 91700,
          78400, 87900, 72300, 94600, 98200, 105000]

# ── Colores según narrativa ─────────────────────────────────
# Sep = crisis (naranja), Oct-Dic = recuperación (verde), resto = gris
gris   = '#B0B0B0'
naranja = '#E6550D'
verde   = '#238B45'

colores = [gris]*9 + [naranja] + [verde]*3
# Nota: colores[8] = septiembre (índice 8), colores[9:] = oct-nov-dic

# ── Crear figura ────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(14, 7))

# Barras
barras = ax.bar(meses, ventas, color=colores, width=0.65, edgecolor='white', linewidth=0.5)

# ── Ejes ────────────────────────────────────────────────────
ax.set_ylim(0, 120000)
ax.set_ylabel('Ventas (miles de USD)', fontsize=12, labelpad=10)
ax.set_yticks([0, 20000, 40000, 60000, 80000, 100000, 120000])
ax.set_yticklabels(['$0', '$20K', '$40K', '$60K', '$80K', '$100K', '$120K'], fontsize=10)

# Eliminar bordes y gridlines innecesarios
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#CCCCCC')
ax.spines['bottom'].set_color('#CCCCCC')
ax.tick_params(left=False, bottom=False)
ax.yaxis.grid(True, color='#E5E5E5', linewidth=0.8)
ax.set_axisbelow(True)  # gridlines detrás de las barras

# ── Título ──────────────────────────────────────────────────
titulo = (
    'Tras la caída de septiembre por un competidor,\n'
    'el programa de fidelización impulsó las ventas a un récord en diciembre'
)
ax.set_title(titulo, fontsize=16, fontweight='bold', color='#333333',
             loc='left', pad=20, linespacing=1.5)

# ── Anotaciones ─────────────────────────────────────────────
# Septiembre: crisis
ax.annotate(
    'Competidor abre\na 200 m\ncon precios -20%',
    xy=(8, 72300), xytext=(8, 56000),
    fontsize=10, fontweight='bold', color=naranja, ha='center',
    arrowprops=dict(arrowstyle='->', color=naranja, lw=1.5,
                    connectionstyle='arc3,rad=0')
)

# Octubre: recuperación
ax.annotate(
    'Lanzamiento\nprograma de\nfidelización',
    xy=(9, 94600), xytext=(10.2, 92000),
    fontsize=10, fontweight='bold', color=verde, ha='center',
    arrowprops=dict(arrowstyle='->', color=verde, lw=1.5)
)

# Junio: contexto adicional
ax.annotate(
    'Día del\nPadre\n(-15%)',
    xy=(5, 91700), xytext=(5, 98000),
    fontsize=9, color='#888888', ha='center',
    arrowprops=dict(arrowstyle='->', color='#BBBBBB', lw=1)
)

# ── Etiquetas de valor en cada barra ─────────────────────────
for i, (bar, valor) in enumerate(zip(barras, ventas)):
    color_texto = colores[i] if colores[i] in [naranja, verde] else '#666666'
    fontweight_texto = 'bold' if colores[i] in [naranja, verde] else 'normal'
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1500,
        f'${valor/1000:.0f}K',
        ha='center', va='bottom',
        fontsize=10, fontweight=fontweight_texto, color=color_texto
    )

# ── Nota al pie ─────────────────────────────────────────────
ax.text(
    1.0, -0.08,
    'Fuente: sistema de facturación interno. Período: enero-diciembre 2026.',
    transform=ax.transAxes, fontsize=9, color='#AAAAAA', ha='right'
)

# ── Línea de referencia: promedio del primer semestre ────────
promedio_h1 = np.mean(ventas[:6])
ax.axhline(y=promedio_h1, color='#999999', linewidth=1, linestyle='--', zorder=0)
ax.text(
    0.5, promedio_h1 + 1500,
    f'Promedio Ene-Jun: ${promedio_h1/1000:.0f}K',
    fontsize=9, color='#999999', ha='left'
)

plt.tight_layout()
plt.savefig('ventas_redisenadas.png', dpi=150, bbox_inches='tight')
plt.show()
```

### Verificación del resultado

Ejecutá el código y revisá:

- [ ] ¿El título cuenta la historia por sí solo?
- [ ] ¿Lo primero que ve el ojo es septiembre y la recuperación?
- [ ] ¿Los meses de contexto (grises) no compiten visualmente?
- [ ] ¿Las anotaciones explican los porqués?
- [ ] ¿El eje Y empieza en $0?
- [ ] ¿No hay bordes, gridlines pesadas ni decoración innecesaria?
- [ ] ¿Las unidades son claras ($K)?

### Versión en Excel

Si preferís trabajar en Excel (o tu empresa lo exige), estos son los pasos equivalentes:

1. **Insertar gráfico de barras agrupadas** con los datos de la tabla.
2. **Eliminar:** líneas de cuadrícula verticales (clic derecho → *Dar formato a líneas de cuadrícula* → *Sin línea*), borde del gráfico, efectos 3D y sombras.
3. **Cambiar colores de las barras manualmente** (clic en cada barra → *Formato de punto de datos* → *Relleno* → color personalizado con los HEX de arriba).
4. **Eje Y:** clic derecho en el eje → *Dar formato al eje* → *Límites*: mínimo 0, máximo 120000. *Unidades*: 20000. *Formato de número*: personalizado `$#,##0,K`.
5. **Título:** eliminar el título automático. Insertar un cuadro de texto arriba a la izquierda con el título declarativo.
6. **Anotaciones:** Insertar → *Formas* → flechas y cuadros de texto para las anotaciones. Agrupar con el gráfico para que no se desacomoden.
7. **Línea de referencia:** agregar una serie auxiliar con el valor del promedio en todas las columnas, graficarla como línea discontinua. O bien Insertar → *Formas* → línea horizontal.
8. **Nota al pie:** cuadro de texto abajo a la derecha.

---

## Paso 8 — Storyboard de presentación

Ahora preparás un storyboard de 3 diapositivas que cuente la historia del gráfico ante la gerencia. Aplicamos horizontal y vertical logic.

### Diapositiva 1: El problema

**Título (action title):** *"En septiembre, las ventas cayeron a $72,300 — el peor mes en 3 años"*

**Contenido:** una versión simplificada del gráfico que muestra **solo enero a septiembre**. Las barras son grises, salvo septiembre en naranja. La anotación dice claramente "Competidor abre a 200 m. Ventas -15% vs. agosto."

**Propósito narrativo:** presentar el conflicto. Crear tensión. La audiencia debe preguntarse "¿y después qué pasó?"

### Diapositiva 2: La respuesta

**Título (action title):** *"El programa de fidelización revirtió la tendencia: +31% en octubre vs. septiembre"*

**Contenido:** una versión del gráfico que muestra **septiembre a diciembre**. Septiembre en naranja, octubre a diciembre en verde. El contraste es dramático. La anotación dice "Programa de fidelización: 10% de descuento para clientes frecuentes."

**Propósito narrativo:** presentar la solución. Mostrar que la respuesta funcionó. Pasar de "lo que es" (crisis) a "lo que podría ser" (recuperación).

### Diapositiva 3: La recomendación

**Título (action title):** *"Recomendación: profundizar el programa de fidelización y restaurar inversión publicitaria"*

**Contenido:** tabla simple con tres columnas:

| Acción | Inversión estimada | Impacto proyectado |
|--------|-------------------|-------------------|
| Duplicar puntos del programa de fidelización | $15,000/mes en descuentos | +8% de recurrencia |
| Restaurar inversión publicitaria a nivel pre-septiembre | $8,000/mes adicionales | Recuperar tráfico perdido |
| Monitoreo mensual con este mismo gráfico | 0 (interno) | Detección temprana de amenazas |

**Propósito narrativo:** llamado a la acción. La audiencia sale de la presentación sabiendo exactamente qué decidir.

### Horizontal logic check

Leé solo los títulos de las tres diapositivas:

1. *"En septiembre, las ventas cayeron a $72,300 — el peor mes en 3 años"*
2. *"El programa de fidelización revirtió la tendencia: +31% en octubre vs. septiembre"*
3. *"Recomendación: profundizar el programa de fidelización y restaurar inversión publicitaria"*

¿Se entiende la historia? Sí: hubo una caída, respondieron con fidelización, funcionó, hay que profundizarlo.

### Vertical logic check

Para cada diapositiva, ¿el contenido respalda directamente el título?

- **Diapositiva 1:** título dice "cayó a $72,300". El gráfico muestra exactamente eso, con septiembre en naranja destacado. ✓
- **Diapositiva 2:** título dice "revirtió la tendencia, +31%". El gráfico muestra el contraste septiembre vs. octubre, con valores exactos. ✓
- **Diapositiva 3:** título dice "recomendación: profundizar fidelización". La tabla detalla acciones, costos y proyecciones. ✓

---

## Paso 9 — Verificación final

### Checklist de autoevaluación

Revisá tu trabajo con esta lista antes de darlo por terminado. Si algo no se cumple, volvé al paso correspondiente y ajustá.

#### Narrativa y storytelling

- [ ] ¿Mi presentación tiene un principio que plantea el problema, un desarrollo que muestra los datos y un final con llamado a la acción?
- [ ] ¿La audiencia es la protagonista de la historia? (no yo, no los datos)
- [ ] ¿Creé tensión entre "lo que es" (problema) y "lo que podría ser" (solución)?
- [ ] ¿Apliqué Bing, Bang, Bongo? (anuncio, desarrollo, resumen)
- [ ] ¿Los títulos de cada diapositiva cuentan la historia completa por sí solos? (horizontal logic)
- [ ] ¿Cada gráfico respalda directamente el título de su diapositiva? (vertical logic)
- [ ] ¿Mi última diapositiva tiene un llamado a la acción claro y específico?

#### Diseño y eliminación de clutter

- [ ] ¿Eliminé los bordes del gráfico?
- [ ] ¿Eliminé o atenué las gridlines?
- [ ] ¿Eliminé los efectos 3D, sombras y degradados?
- [ ] ¿Eliminé la leyenda innecesaria?
- [ ] ¿El fondo es blanco o neutro, sin color innecesario?
- [ ] ¿Cada elemento que permanece pasa el test de tolerancia: suma claridad?

#### Atributos preatentivos

- [ ] ¿El elemento más importante del gráfico es lo primero que ve el ojo?
- [ ] ¿Usé el color para destacar la señal y el gris para el contexto?
- [ ] ¿Hay un solo punto focal por gráfico?

#### Integridad gráfica

- [ ] ¿El eje Y empieza en $0 si es un gráfico de barras?
- [ ] ¿La representación visual es proporcional a los datos?
- [ ] ¿El lie factor es aproximadamente 1?
- [ ] ¿No hay distorsiones 3D ni ejes truncados?

#### Color

- [ ] ¿La paleta tiene 4 colores o menos?
- [ ] ¿Cada color tiene un propósito claro?
- [ ] ¿Verifiqué que la paleta sea accesible para daltonismo?
- [ ] ¿Agregué codificación redundante (texto/posición) además del color?

#### Títulos y etiquetas

- [ ] ¿Mi título es declarativo, no descriptivo?
- [ ] ¿Los ejes tienen etiquetas con unidades claras?
- [ ] ¿Agregué anotaciones directas para explicar matices?
- [ ] ¿La nota al pie cita la fuente de los datos?

#### Proceso e iteración

- [ ] ¿Iteré al menos 3 veces sobre el diseño del gráfico?
- [ ] ¿Le mostré el gráfico a alguien sin contexto y lo entendió en 15 segundos?
- [ ] ¿Me pregunto "puedo sacar algo más sin perder claridad"?

### Para entregar

Si estás haciendo esta práctica como parte de un portfolio o una evaluación, prepará un documento breve (2-3 páginas) que contenga:

1. **El gráfico original** descrito (o una recreación aproximada en la herramienta que uses).
2. **El gráfico rediseñado final.**
3. **Una justificación de 300-500 palabras** explicando tus 5 decisiones de diseño más importantes y por qué las tomaste.
4. **El storyboard de 3 diapositivas** con horizontal logic verificada.
5. **El checklist de autoevaluación** completado.

---

## Ejercicios adicionales (opcionales)

Si querés practicar más, acá hay dos escenarios extra:

### Escenario B: Campaña de marketing multicanal

Tenés un gráfico de torta 3D con 8 porciones (canales de marketing) y colores neón, sin etiquetas de porcentaje, leyenda con 8 items en fuente 7pt. Los datos muestran que Google Ads + Email generan el 72% de las conversiones con solo el 40% del presupuesto. Aplicá el mismo proceso de 8 pasos para rediseñarlo.

### Escenario C: Satisfacción del cliente por trimestre

Gráfico de barras apiladas con 5 segmentos de NPS (promotores, pasivos, detractores, etc.) para 8 trimestres. Grises, 12 colores, leyenda ilegible, sin tendencia visible. Los datos muestran una mejora consistente de 12 puntos en el NPS desde que se implementó un nuevo proceso de atención al cliente. Rediseñalo para que esa historia sea lo primero que se vea.

---

⬅ [Anterior: 12.8 Diseño integral](08-diseno-integral.md) &nbsp; | &nbsp; ▶ [Test de autoevaluación](TEST-PREGUNTAS.md)

# 15.5: Visualización y comunicación

**Concepto:** construir las visualizaciones que responden cada pregunta de negocio, aplicar los principios de diseño de Knaflic y Wilke, y preparar una presentación ejecutiva de 5 diapositivas que la CEO pueda llevar a la reunión de directorio.

> ⬅ [Anterior: 15.4 Análisis estadístico aplicado](04-analisis-estadistico-aplicado.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.6 Evaluación por rúbrica](06-evaluacion-por-rubrica.md)

---

## De los números a la historia

En la sección anterior calculaste p-valores, pendientes, R² y coeficientes. Todo eso es necesario, pero ningún gerente quiere ver una tabla de ANOVA en una reunión. Lo que necesitan es entender qué está pasando, por qué importa y qué deberían hacer al respecto.

Esta sección tiene tres entregables:

1. **Cinco gráficos** — uno por cada pregunta de negocio — que comuniquen el hallazgo principal de forma inmediata.
2. **Una presentación ejecutiva de 5 diapositivas** — estructura narrativa con principio, desarrollo y cierre, diseñada para una audiencia no técnica.
3. **Un documento breve de metodología y limitaciones** — para quien quiera entender cómo llegaste a esas conclusiones (generalmente tu jefe directo o el equipo de datos).

Los principios de diseño que viste en los módulos 11 y 12 aplican acá con toda su fuerza:

- **Una idea por gráfico.** Si necesitás dos ideas, hacé dos gráficos.
- **Eliminá el desorden.** Cada línea de cuadrícula, cada borde, cada color que no comunica, resta.
- **Dirigí la atención.** Usá color, tamaño y posición para guiar el ojo hacia la señal.
- **Etiquetas declarativas.** El título del gráfico debe decir lo que el lector tiene que llevarse: "Las devoluciones en moda duplican a las de tecnología", no "Tasa de devolución por categoría".
- **Tinta proporcional al dato.** Si una barra vale el doble que otra, debe verse el doble de grande. Nada de 3D, nada de ejes truncados sin aviso.

---

## Paso 1: Configuración visual

Antes de hacer los gráficos, definí un estilo limpio y profesional:

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import sqlite3
import warnings
warnings.filterwarnings("ignore")

# Configuración global de estilo
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": "#333333",
    "axes.grid": False,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.family": "sans-serif",
    "font.size": 11,
    "axes.titlesize": 14,
    "axes.labelsize": 11,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 10,
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
})

# Paleta de colores corporativa (Lumina Store)
COLORES = {
    "tecnologia": "#2E86AB",
    "hogar": "#A23B72",
    "moda": "#F18F01",
    "destacado": "#E63946",
    "gris": "#8D99AE",
    "gris_claro": "#CED4DA",
    "fondo": "#F8F9FA",
}

# Cargar datos limpios
datos = {}
for archivo in ["p1_limpio", "p2_cat_limpio", "p2_mkt_limpio",
                "p3_clientes_limpio", "p3_frec_limpio", "p3_cohorte_limpio",
                "p4_resumen_canal_limpio", "p4_clientes_limpio",
                "p5_subcat_limpio", "p5_motivo_limpio"]:
    path = f"datos_limpios/{archivo}.csv"
    try:
        datos[archivo] = pd.read_csv(path, parse_dates=["mes"] if "mes" in open(path).readline() else None)
    except:
        datos[archivo] = pd.read_csv(path)
print("✓ Datos cargados. Listo para graficar.")
```

---

## Paso 2: Cinco gráficos — uno por pregunta

### Gráfico 1: Evolución de ingresos con tendencia

**Lo que queremos comunicar:** si los ingresos están creciendo, estancándose o cayendo, y si hay un patrón estacional visible.

```python
df_p1 = pd.read_csv("datos_limpios/p1_limpio.csv", parse_dates=["mes"])

fig, ax = plt.subplots(figsize=(14, 6))

# Barras de ingresos mensuales
ax.bar(df_p1["mes"], df_p1["ingresos_totales"] / 1_000_000,
       color=COLORES["gris_claro"], edgecolor="white", label="Ingreso mensual")

# Línea de tendencia (media móvil 3 meses)
ax.plot(df_p1["mes"], df_p1["ingresos_ma3"] / 1_000_000,
        color=COLORES["tecnologia"], linewidth=2.5, label="Tendencia (media móvil 3 meses)")

# Formato del eje Y en millones
ax.yaxis.set_major_formatter(mticker.FuncFormatter(
    lambda x, _: f"${x:.1f}M"
))

ax.set_title("Los ingresos de Lumina Store muestran crecimiento con picos estacionales",
             fontsize=14, fontweight="bold", pad=15)
ax.set_ylabel("Ingresos mensuales")
ax.set_xlabel("")
ax.legend(frameon=False, loc="upper left")

# Anotar pico más alto y valle más bajo
pico = df_p1.loc[df_p1["ingresos_totales"].idxmax()]
valle = df_p1.loc[df_p1["ingresos_totales"].idxmin()]
ax.annotate(f"Pico: {pico['mes'].strftime('%b %Y')}",
            xy=(pico["mes"], pico["ingresos_totales"] / 1_000_000),
            xytext=(10, 12), textcoords="offset points",
            fontsize=9, color=COLORES["destacado"],
            arrowprops=dict(arrowstyle="->", color=COLORES["destacado"], lw=1))

plt.tight_layout()
plt.savefig("g1_ingresos_tendencia.png")
plt.show()
print("✓ Gráfico 1 guardado: g1_ingresos_tendencia.png")
```

### Gráfico 2: Ingresos y margen por categoría

**Lo que queremos comunicar:** qué categoría genera más ingresos y cuál genera más margen. El hallazgo clave es si la categoría #1 en ingresos es también la #1 en margen, o si hay un desacople.

```python
df_cat = pd.read_csv("datos_limpios/p2_cat_limpio.csv", parse_dates=["mes"])

# Agregar por categoría
resumen = df_cat.groupby("categoria").agg(
    ingresos=("ingresos", "sum"),
    margen=("margen_bruto", "sum"),
    margen_pct=("margen_pct", "mean"),
).reset_index()

# Ordenar por ingresos descendente
resumen = resumen.sort_values("ingresos", ascending=False)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# —— Panel izquierdo: ingresos ——
barras = ax1.bar(resumen["categoria"], resumen["ingresos"] / 1_000_000,
                 color=[COLORES[c] for c in resumen["categoria"]], edgecolor="white")
ax1.set_title("Ingresos totales por categoría", fontweight="bold")
ax1.set_ylabel("Millones de USD")
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.1f}M"))

# Etiquetas sobre las barras
for bar, ingreso in zip(barras, resumen["ingresos"]):
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.02,
             f"${ingreso/1_000_000:.1f}M", ha="center", fontsize=11, fontweight="bold")

# —— Panel derecho: margen % ——
barras2 = ax2.bar(resumen["categoria"], resumen["margen_pct"],
                  color=[COLORES[c] for c in resumen["categoria"]], edgecolor="white")
ax2.set_title("Margen bruto porcentual por categoría", fontweight="bold")
ax2.set_ylabel("Margen %")
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))

for bar, marg in zip(barras2, resumen["margen_pct"]):
    ax2.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
             f"{marg:.1f}%", ha="center", fontsize=11, fontweight="bold")

fig.suptitle("Tecnología lidera en ingresos, pero Hogar tiene mejor margen",
             fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("g2_ingresos_margen_categoria.png")
plt.show()
print("✓ Gráfico 2 guardado: g2_ingresos_margen_categoria.png")
```

### Gráfico 3: Retención — ¿los clientes vuelven?

**Lo que queremos comunicar:** qué porcentaje de clientes compra una sola vez vs. repite, y si las cohortes recientes retienen peor.

```python
df_frec = pd.read_csv("datos_limpios/p3_frec_limpio.csv")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# —— Panel izquierdo: distribución de frecuencia ——
# Agrupar categorías
categorias = {
    "1 compra": df_frec[df_frec["total_ordenes"] == 1]["porcentaje"].sum(),
    "2 compras": df_frec[df_frec["total_ordenes"] == 2]["porcentaje"].sum(),
    "3-5 compras": df_frec[(df_frec["total_ordenes"] >= 3) & (df_frec["total_ordenes"] <= 5)]["porcentaje"].sum(),
    "6+ compras": df_frec[df_frec["total_ordenes"] >= 6]["porcentaje"].sum(),
}

colores_p3 = [COLORES["destacado"], COLORES["moda"], COLORES["tecnologia"], COLORES["hogar"]]
wedges, texts, autotexts = ax1.pie(
    categorias.values(), labels=None, autopct="%1.1f%%",
    colors=colores_p3, startangle=90,
    textprops={"fontsize": 11, "fontweight": "bold"}
)
ax1.set_title("Frecuencia de compra de los clientes", fontweight="bold")
ax1.legend(
    [f"{k} ({v:.1f}%)" for k, v in categorias.items()],
    loc="lower center", ncol=2, frameon=False
)

# —— Panel derecho: recurrencia por cohorte ——
df_cohorte = pd.read_csv("datos_limpios/p3_cohorte_limpio.csv")
ax2.bar(df_cohorte["cohorte"], df_cohorte["tasa_recurrencia_pct"],
        color=COLORES["tecnologia"], edgecolor="white")

# Línea de referencia: media general
media_recurrencia = df_cohorte["tasa_recurrencia_pct"].mean()
ax2.axhline(y=media_recurrencia, color=COLORES["destacado"],
            linestyle="--", linewidth=1.5, alpha=0.7)
ax2.text(len(df_cohorte) - 0.5, media_recurrencia + 1.5,
         f"Media: {media_recurrencia:.1f}%",
         fontsize=9, color=COLORES["destacado"], ha="right")

ax2.set_title("Tasa de recurrencia por cohorte de registro", fontweight="bold")
ax2.set_ylabel("Clientes que repitieron compra (%)")
ax2.set_xlabel("")
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))
ax2.tick_params(axis="x", rotation=45)

fig.suptitle("Casi la mitad de los clientes compra una sola vez; las cohortes recientes repiten menos",
             fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("g3_retencion_clientes.png")
plt.show()
print("✓ Gráfico 3 guardado: g3_retencion_clientes.png")
```

### Gráfico 4: Calidad de clientes por canal de adquisición

**Lo que queremos comunicar:** qué canal trae clientes que más gastan, cuál trae los que más repiten, y cuál tiene el peor desempeño en devoluciones. Si un canal gasta mucho pero trae clientes malos, es una conversación necesaria con marketing.

```python
df_resumen = pd.read_csv("datos_limpios/p4_resumen_canal_limpio.csv")
df_clientes = pd.read_csv("datos_limpios/p4_clientes_limpio.csv")

fig, axes = plt.subplots(1, 3, figsize=(16, 5.5))

# —— Gasto promedio por cliente ——
orden_gasto = df_resumen.sort_values("gasto_promedio", ascending=True)
axes[0].barh(orden_gasto["canal_adquisicion"], orden_gasto["gasto_promedio"],
             color=COLORES["tecnologia"], edgecolor="white")
axes[0].set_title("Gasto promedio\npor cliente", fontweight="bold")
axes[0].set_xlabel("USD")
axes[0].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}"))

# —— Tasa de recurrencia ——
orden_rec = df_resumen.sort_values("tasa_recurrencia_pct", ascending=True)
axes[1].barh(orden_rec["canal_adquisicion"], orden_rec["tasa_recurrencia_pct"],
             color=COLORES["moda"], edgecolor="white")
axes[1].set_title("Clientes que repiten\ncompra (%)", fontweight="bold")
axes[1].set_xlabel("%")
axes[1].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))

# —— Tasa de devolución ——
# Calcular tasa de devolución agregada por canal
dev_canal = df_clientes.groupby("canal_adquisicion").agg(
    gasto=("gasto_total", "sum"),
    devuelto=("total_devuelto", "sum")
)
dev_canal["tasa_dev"] = (dev_canal["devuelto"] / dev_canal["gasto"] * 100)
dev_canal = dev_canal.sort_values("tasa_dev", ascending=True)

axes[2].barh(dev_canal.index, dev_canal["tasa_dev"],
             color=COLORES["destacado"], edgecolor="white")
axes[2].set_title("Tasa de devolución\n(% del gasto)", fontweight="bold")
axes[2].set_xlabel("%")
axes[2].xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.1f}%"))

fig.suptitle("Los clientes de email y orgánico gastan más y repiten más que los de Google Ads",
             fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("g4_canales_adquisicion.png")
plt.show()
print("✓ Gráfico 4 guardado: g4_canales_adquisicion.png")
```

### Gráfico 5: Devoluciones — qué productos fallan y por qué

**Lo que queremos comunicar:** qué categorías y subcategorías tienen tasas de devolución anormales, y si el motivo de devolución cambia según el tipo de producto.

```python
df_motivo = pd.read_csv("datos_limpios/p5_motivo_limpio.csv")
df_subcat = pd.read_csv("datos_limpios/p5_subcat_limpio.csv")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# —— Panel izquierdo: motivo de devolución por categoría (barras apiladas) ——
# Preparar datos en formato tabla pivote
pivot = df_motivo.pivot(index="categoria", columns="motivo", values="porcentaje")
# Ordenar columnas por el total de cada motivo
orden_motivos = df_motivo.groupby("motivo")["cantidad"].sum().sort_values(ascending=False).index
pivot = pivot[orden_motivos]

colores_motivo = ["#E63946", "#F18F01", "#2E86AB", "#A23B72", "#8D99AE"]
pivot.plot(kind="barh", stacked=True, ax=ax1, color=colores_motivo, edgecolor="white")
ax1.set_title("Motivo de devolución por categoría (%)", fontweight="bold")
ax1.set_xlabel("% de devoluciones")
ax1.legend(frameon=False, fontsize=9, loc="lower right")
ax1.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))

# —— Panel derecho: top 5 subcategorías con más devolución ——
top_dev = df_subcat.nlargest(5, "tasa_devolucion_pct")
media_general = df_subcat["tasa_devolucion_pct"].mean()

ax2.barh(top_dev["subcategoria"], top_dev["tasa_devolucion_pct"],
         color=COLORES["destacado"], edgecolor="white", alpha=0.85)
ax2.axvline(x=media_general, color=COLORES["gris"], linestyle="--",
            linewidth=1.5, alpha=0.7)
ax2.text(media_general + 0.3, len(top_dev) - 0.5,
         f"Media general: {media_general:.1f}%",
         fontsize=9, color=COLORES["gris"])
ax2.set_title("Subcategorías con mayor tasa\nde devolución", fontweight="bold")
ax2.set_xlabel("Tasa de devolución (%)")
ax2.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:.0f}%"))

fig.suptitle("Moda devuelve el doble que tecnología; 'no era lo esperado' y 'defectuoso' lideran los motivos",
             fontsize=14, fontweight="bold", y=1.02)
plt.tight_layout()
plt.savefig("g5_devoluciones.png")
plt.show()
print("✓ Gráfico 5 guardado: g5_devoluciones.png")
```

---

## Paso 3: La presentación ejecutiva de 5 diapositivas

La presentación sigue la estructura de Knaflic: principio (el problema), desarrollo (los hallazgos), cierre (la recomendación). Cada diapositiva responde una pregunta con **un gráfico dominante, un título declarativo y una frase de contexto**.

Creá una presentación en Google Slides, PowerPoint, o incluso en un PDF generado desde Python. Acá está la estructura y el contenido sugerido para cada diapositiva:

### Diapositiva 1: Portada y contexto

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║         ANÁLISIS DE DESEMPEÑO — LUMINA STORE             ║
║         Enero 2022 a Junio 2025                          ║
║                                                          ║
║         Preparado para: CEO y Gerente de Marketing       ║
║         Fecha: [poné la fecha de hoy]                    ║
║                                                          ║
║   Pregunta central:                                      ║
║   ¿Por qué se aplanó el crecimiento y qué podemos        ║
║   hacer para retomar la tendencia?                       ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

**Nota para el presentador (1 minuto):** "Buenos días. Me pidieron entender por qué los ingresos de Lumina dejaron de crecer al ritmo de antes. Analicé 42 meses de datos: más de 95.000 órdenes, 12.000 clientes y 8.000 productos. Les voy a mostrar cinco hallazgos y tres recomendaciones. Empecemos."

### Diapositiva 2: Los ingresos no se estancaron — están en un ciclo

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   Los ingresos CRECEN a un ritmo de $X/mes,              ║
║   pero con estacionalidad fuerte en fin de año           ║
║                                                          ║
║   [GRÁFICO 1: Ingresos mensuales con tendencia]          ║
║                                                          ║
║   ▸ Crecimiento promedio mensual: X.X%                   ║
║   ▸ Pico estacional en diciembre (efecto fiestas)        ║
║   ▸ Valle en febrero (post-fiestas)                      ║
║   ▸ La tendencia de largo plazo es positiva              ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

**Nota (1 minuto):** "El aplanamiento que percibieron en los últimos meses es en parte estacional. Febrero y agosto suelen ser meses bajos. La tendencia de fondo es de crecimiento a un ritmo de $X por mes. Diciembre solo fue el pico de las fiestas. El problema no es revenue total — hay que mirar retención y márgenes."

### Diapositiva 3: No todas las categorías son igual de rentables

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   Moda genera el X% del ingreso pero solo el Y%          ║
║   del margen — y tiene el DOBLE de devoluciones          ║
║                                                          ║
║   [GRÁFICO 2: Ingresos y margen por categoría]           ║
║                                                          ║
║   ▸ Tecnología: mayor ingreso, buen margen               ║
║   ▸ Hogar: margen más alto, menos devoluciones           ║
║   ▸ Moda: volumen alto, pero margen bajo y                ║
║     devoluciones que duplican a las otras categorías      ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

**Nota (1 minuto):** "Tecnología es nuestro motor de ingresos y tiene buen margen. Hogar es chico pero muy rentable y con pocas devoluciones. Moda vende mucho en volumen pero cada venta deja poco margen y además tiene la tasa de devolución más alta: casi el doble que tecnología. Si crecemos en moda sin resolver las devoluciones, perdemos plata."

### Diapositiva 4: El 47% de los clientes compra una sola vez

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   Casi la MITAD de los clientes nunca vuelve.            ║
║   Las cohortes más recientes repiten todavía menos.      ║
║                                                          ║
║   [GRÁFICO 3: Frecuencia de compra y recurrencia]        ║
║                                                          ║
║   ▸ X% de los clientes compra UNA sola vez               ║
║   ▸ Solo el Y% compra 3+ veces                           ║
║   ▸ Las cohortes 2024-H2 y 2025-H1 tienen la peor        ║
║     tasa de recurrencia de toda la serie                  ║
║   ▸ Google Ads trae clientes que gastan MENOS y           ║
║     repiten MENOS que los canales orgánicos               ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

**Nota (1 minuto):** "Acá está el problema de fondo. Casi la mitad de los clientes compra una sola vez y no vuelve. Y lo peor es que las cohortes más nuevas — los clientes que trajimos en el último año — repiten todavía menos que los clientes de 2022. Esto coincide con el aumento de gasto en Google Ads, que es el canal que trae clientes de peor calidad: gastan menos por compra y repiten menos que los que llegan por búsqueda orgánica o email."

### Diapositiva 5: Recomendaciones

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   TRES ACCIONES PARA LOS PRÓXIMOS 90 DÍAS                ║
║                                                          ║
║   1. REDIRIGIR MARKETING A CANALES DE CALIDAD            ║
║      Reducir Google Ads un 20% y redirigir ese           ║
║      presupuesto a email marketing y SEO.                ║
║      Impacto esperado: +X% en retención a 6 meses.       ║
║                                                          ║
║   2. ATACAR LAS DEVOLUCIONES EN MODA                     ║
║      El 45% de devoluciones en moda son por talle.       ║
║      Implementar guía de talles con medidas reales       ║
║      y fotos de productos en uso.                        ║
║      Impacto esperado: -X pp en tasa de devolución.      ║
║                                                          ║
║   3. PROGRAMA DE FIDELIZACIÓN POST-PRIMERA COMPRA        ║
║      Email automatizado a los 7, 30 y 60 días            ║
║      post-compra con descuentos crecientes.              ║
║      Impacto esperado: +X pp en tasa de repetición.      ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

**Nota (1 minuto):** "Para cerrar, tres acciones concretas. La primera ataca la raíz del problema de retención: estamos gastando en canales que traen clientes descartables. La segunda reduce el bleed de márgenes en moda, que es nuestra categoría menos eficiente. La tercera construye relación con el cliente después de la primera venta, cuando hoy no hacemos nada. Con estas tres acciones, proyectamos recuperar la tendencia de crecimiento en dos trimestres. ¿Preguntas?"

---

## Paso 4: Documento metodológico breve

Además de la presentación, prepará un documento de una o dos páginas con:

1. **Metodología:** qué datos usaste, qué técnicas aplicaste a cada pregunta, qué herramientas (SQL, Python, librerías).
2. **Hallazgos principales:** un resumen de 3-5 bullets con los resultados más importantes.
3. **Limitaciones:** qué no podés afirmar con estos datos. Sé honesto — esto construye credibilidad.

```markdown
# Proyecto Capstone — Lumina Store
## Documento Metodológico

### Datos
- Base de datos SQLite con 6 tablas: clientes, productos, órdenes,
  detalle_ordenes, devoluciones, gastos_marketing.
- Período: enero 2022 a junio 2025 (42 meses).
- ~11.900 clientes, ~8.000 productos, ~95.000 órdenes, ~6.000 devoluciones.

### Técnicas aplicadas
| Pregunta | Técnica |
|---|---|
| Evolución de ingresos | Descomposición de series temporales, regresión lineal contra tiempo |
| Categorías y margen | Estadística descriptiva, regresión con interacción categoría×tiempo |
| Retención de clientes | Análisis de cohortes, chi-cuadrado de independencia |
| Canales de adquisición | ANOVA de una vía, Kruskal-Wallis, Tukey HSD post-hoc |
| Devoluciones | Chi-cuadrado, regresión lineal múltiple |

### Herramientas
SQLite (extracción), Python (pandas, numpy, scipy, statsmodels, matplotlib, seaborn).

### Limitaciones
- Los datos son sintéticos. Si bien se modelaron con estacionalidad y
  problemas realistas, las magnitudes exactas no representan a una empresa real.
- El ROI de marketing es estimado: no tenemos costo por cliente individual,
  solo el gasto total del canal dividido entre los clientes atribuidos a él.
- No se controlaron variables externas (competencia, cambios de precio,
  campañas específicas, contexto macroeconómico).
- La regresión de tasa de devolución tiene R² bajo, lo que sugiere que
  hay factores no capturados en los datos.
- Las recomendaciones de acciones son direccionales. Para cuantificar su
  impacto esperado haría falta un test A/B.
```

---

## Lista de verificación de diseño visual

Antes de dar por terminada esta sección, revisá cada gráfico contra esta checklist (basada en Knaflic y Wilke):

- [ ] **¿El título dice la conclusión?** El lector debería entender el mensaje sin leer nada más.
- [ ] **¿Eliminé lo que no comunica?** Sin bordes innecesarios, sin gridlines densas, sin leyendas redundantes, sin colores decorativos.
- [ ] **¿Hay un solo punto focal?** El color, tamaño o posición debe guiar el ojo hacia UNA idea principal. Si todo es importante, nada lo es.
- [ ] **¿Los ejes son honestos?** Sin truncar el eje Y para exagerar una diferencia. Si usé escala logarítmica, está claramente etiquetada.
- [ ] **¿Las etiquetas son legibles?** Tamaño mínimo 10pt para texto de ejes, 12pt para títulos. Sin etiquetas giradas a 90 grados si se pueden evitar.
- [ ] **¿Pasé el "test de los 3 segundos"?** Si alguien mira el gráfico 3 segundos y no sabe qué dice, el gráfico falla.
- [ ] **¿Probé en escala de grises?** Aproximadamente 8% de los hombres tiene daltonismo rojo/verde. Si el gráfico no funciona sin color, agregá textura, etiquetas directas o formas distintas.

---

## Verificación de la sección

Antes de pasar a la rúbrica en la sección 15.6, confirmá que:

- [ ] Generaste los 5 gráficos con títulos declarativos.
- [ ] Cada gráfico responde UNA pregunta de negocio y solo una.
- [ ] Preparaste la presentación de 5 diapositivas con la estructura: portada, hallazgos (3 diapositivas), recomendaciones.
- [ ] Escribiste el documento metodológico con hallazgos y limitaciones.
- [ ] Revisaste cada gráfico contra la checklist de diseño visual.

Si todo está listo, pasá a la [Sección 15.6: Evaluación por rúbrica](06-evaluacion-por-rubrica.md), donde vas a evaluar tu propio trabajo contra los criterios que usaría un empleador.

---

> ⬅ [Anterior: 15.4 Análisis estadístico aplicado](04-analisis-estadistico-aplicado.md) &nbsp; | &nbsp; ▶ [Siguiente: 15.6 Evaluación por rúbrica](06-evaluacion-por-rubrica.md)

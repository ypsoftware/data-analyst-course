"""
Genera todos los gráficos comparativos para el Módulo 11: Visualización I.
Cada imagen contiene comparaciones lado a lado para ilustrar las diferencias
entre técnicas de visualización buenas y malas, o enfoques alternativos.
"""

import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.gridspec import GridSpec
import seaborn as sns
from scipy import stats
from pathlib import Path

OUT = Path(__file__).resolve().parent
STYLE = {
    "figure.dpi": 150,
    "savefig.dpi": 150,
    "savefig.bbox": "tight",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
}
plt.rcParams.update(STYLE)

PALETTE = "#2B579A"
PALETTE_BAD = "#E74856"
SECONDARY = "#4A90D9"
GRAY = "#AAAAAA"


def save(name):
    path = OUT / f"{name}.png"
    plt.savefig(path, bbox_inches="tight", facecolor="white", edgecolor="none")
    plt.close()
    print(f"  ✓ {name}.png")


# ══════════════════════════════════════════════════════════════════════
# DATASET SINTÉTICO COMPARTIDO
# ══════════════════════════════════════════════════════════════════════
np.random.seed(42)

N = 300
categorias = ["Tecnología", "Hogar", "Moda", "Deportes", "Libros"]
ingresos_data = np.concatenate(
    [
        np.random.normal(3_500_000, 800_000, 120),
        np.random.normal(8_000_000, 2_000_000, 80),
        np.random.normal(15_000_000, 4_000_000, 50),
        np.random.normal(30_000_000, 8_000_000, 30),
        np.random.normal(80_000_000, 25_000_000, 15),
        np.random.exponential(200_000_000, 5),
    ]
)
ingresos_data = ingresos_data[ingresos_data > 0]
rng = np.random.default_rng(42)

df = pd.DataFrame(
    {
        "edad": rng.normal(38, 14, N).clip(18, 75).astype(int),
        "ingresos_mensuales": rng.choice(ingresos_data, N),
        "gasto_mensual": rng.normal(250, 90, N).clip(20, 800),
        "categoria": rng.choice(categorias, N),
        "region": rng.choice(["Norte", "Sur", "Este", "Oeste"], N),
        "mes": rng.choice(pd.date_range("2024-01-01", "2024-12-01", freq="MS"), N),
    }
)
df["ingresos_mensuales"] = df["ingresos_mensuales"].clip(500_000, 500_000_000)


# ══════════════════════════════════════════════════════════════════════
# 11.1 — ESCALAS: LINEAL vs LOG
# ══════════════════════════════════════════════════════════════════════
def graf_11_1_escalas():
    datos = np.concatenate(
        [
            np.random.lognormal(mean=0, sigma=1.8, size=200),
            np.random.lognormal(mean=4, sigma=1.2, size=50),
        ]
    )
    datos = datos[datos < 500]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle("Escala lineal vs. escala logarítmica", fontweight="bold", y=1.01)

    ax1.hist(datos, bins=40, color=PALETTE, edgecolor="white", linewidth=0.3)
    ax1.set_title("Escala lineal", fontweight="bold")
    ax1.set_xlabel("Valor")
    ax1.set_ylabel("Frecuencia")
    ax1.annotate(
        "Los valores bajos\nquedan aplastados",
        xy=(10, 20),
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    ax2.hist(datos, bins=40, color=SECONDARY, edgecolor="white", linewidth=0.3)
    ax2.set_xscale("log")
    ax2.set_title("Escala logarítmica", fontweight="bold")
    ax2.set_xlabel("Valor (escala log)")
    ax2.annotate(
        "La estructura\nde los datos\nes visible",
        xy=(3, 18),
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-01-lineal-vs-log")


# ══════════════════════════════════════════════════════════════════════
# 11.1 — COORDENADAS: CARTESIANAS vs POLARES
# ══════════════════════════════════════════════════════════════════════
def graf_11_1_polar():
    meses = np.arange(1, 13)
    temp = 15 + 12 * np.sin(2 * np.pi * (meses - 3) / 12)

    fig = plt.figure(figsize=(10, 4.5))
    fig.suptitle(
        "Temperatura mensual: coordenadas cartesianas vs. polares",
        fontweight="bold",
        y=1.02,
    )

    ax1 = fig.add_subplot(1, 2, 1)
    ax1.plot(meses, temp, "o-", color=PALETTE, linewidth=2, markersize=6)
    ax1.set_xticks(meses)
    ax1.set_xticklabels(["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax1.set_title("Cartesianas", fontweight="bold")
    ax1.set_ylabel("Temperatura (°C)")
    ax1.annotate(
        "Dic y Ene\nquedan separados",
        xy=(11.5, 14),
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
        ha="right",
    )

    ax2 = fig.add_subplot(1, 2, 2, projection="polar")
    theta = 2 * np.pi * (meses - 1) / 12
    ax2.plot(theta, temp, "o-", color=SECONDARY, linewidth=2, markersize=6)
    ax2.set_xticks(theta)
    ax2.set_xticklabels(
        [
            "Ene",
            "Feb",
            "Mar",
            "Abr",
            "May",
            "Jun",
            "Jul",
            "Ago",
            "Sep",
            "Oct",
            "Nov",
            "Dic",
        ]
    )
    ax2.set_title("Polares", fontweight="bold", pad=15)
    ax2.annotate(
        "El ciclo\nse cierra",
        xy=(0, 5),
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    plt.tight_layout()
    save("11-01-cartesianas-vs-polares")


# ══════════════════════════════════════════════════════════════════════
# 11.2 — BINS DE HISTOGRAMA (muy pocos / bien / demasiados)
# ══════════════════════════════════════════════════════════════════════
def graf_11_2_bins():
    datos = df["edad"].values

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.5), sharey=True)
    fig.suptitle(
        "Ancho de bin en histogramas: el mismo dataset, tres visiones",
        fontweight="bold",
        y=1.05,
    )

    configs = [
        (5, PALETTE_BAD, "5 bins — muy pocos\nse pierde la forma"),
        (18, PALETTE, "18 bins — equilibrio\nrevela la distribución real"),
        (60, PALETTE_BAD, "60 bins — demasiados\nruido, no señal"),
    ]
    for ax, (bins, color, label) in zip(axes, configs):
        ax.hist(datos, bins=bins, color=color, edgecolor="white", linewidth=0.3)
        ax.set_title(f"{bins} bins", fontweight="bold", fontsize=11)
        ax.set_xlabel("Edad")
        if ax == axes[0]:
            ax.set_ylabel("Frecuencia")
        ax.annotate(
            label,
            xy=(0.5, 0.85),
            xycoords="axes fraction",
            fontsize=8,
            ha="center",
            va="top",
            color=color,
            fontstyle="italic",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8),
        )

    plt.tight_layout()
    save("11-02-bins-histograma")


# ══════════════════════════════════════════════════════════════════════
# 11.2 — STACKED HISTOGRAM (malo) vs DENSITY OVERLAY (bueno)
# ══════════════════════════════════════════════════════════════════════
def graf_11_2_stacked_vs_density():
    g1 = df[df["categoria"].isin(["Tecnología", "Hogar", "Moda"])]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Comparar distribuciones: stacked histogram vs. densidades",
        fontweight="bold",
        y=1.01,
    )

    data_by_cat = [
        g1[g1["categoria"] == c]["gasto_mensual"].values
        for c in ["Tecnología", "Hogar", "Moda"]
    ]
    colors = ["#2B579A", "#E74856", "#2E8B57"]

    ax1.hist(
        data_by_cat,
        bins=20,
        stacked=True,
        color=colors,
        edgecolor="white",
        linewidth=0.3,
        label=["Tecnología", "Hogar", "Moda"],
    )
    ax1.set_title("Stacked histogram\n(no lo uses)", fontweight="bold")
    ax1.set_xlabel("Gasto mensual (USD)")
    ax1.legend(fontsize=7)
    ax1.annotate(
        "Barras flotantes\nimposibles de comparar",
        xy=(0.5, 0.5),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    for cat, color in zip(["Tecnología", "Hogar", "Moda"], colors):
        sns.kdeplot(
            data=g1[g1["categoria"] == cat]["gasto_mensual"],
            ax=ax2,
            color=color,
            label=cat,
            linewidth=2,
        )
    ax2.set_title("Densidades superpuestas\n(recomendado)", fontweight="bold")
    ax2.set_xlabel("Gasto mensual (USD)")
    ax2.legend(fontsize=7)
    ax2.annotate(
        "Cada curva\ncon su propia base",
        xy=(0.5, 0.85),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-02-stacked-vs-density")


# ══════════════════════════════════════════════════════════════════════
# 11.2 — BOXPLOT vs VIOLIN PLOT (bimodalidad)
# ══════════════════════════════════════════════════════════════════════
def graf_11_2_boxplot_vs_violin():
    g1 = rng.normal(50, 5, 120)
    g2 = np.concatenate([rng.normal(35, 4, 50), rng.normal(52, 3, 70)])
    g3 = rng.normal(60, 7, 100)
    datos = pd.DataFrame(
        {
            "valor": np.concatenate([g1, g2, g3]),
            "grupo": (
                ["A — unimodal"] * 120 + ["B — bimodal"] * 120 + ["C — unimodal"] * 100
            ),
        }
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4))
    fig.suptitle(
        "Boxplot vs. Violin plot — ¿ves la bimodalidad?", fontweight="bold", y=1.02
    )

    sns.boxplot(
        data=datos,
        x="grupo",
        y="valor",
        palette=[PALETTE, GRAY, PALETTE],
        ax=ax1,
        linewidth=1.2,
    )
    ax1.set_title("Boxplot", fontweight="bold")
    ax1.set_xlabel("")
    ax1.annotate(
        "Grupo B parece\nigual a A y C",
        xy=(1, 40),
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
        ha="center",
    )

    sns.violinplot(
        data=datos,
        x="grupo",
        y="valor",
        palette=[PALETTE, SECONDARY, PALETTE],
        ax=ax2,
        linewidth=1.2,
        inner="quartile",
    )
    ax2.set_title("Violin plot", fontweight="bold")
    ax2.set_xlabel("")
    ax2.annotate(
        "Grupo B tiene\ndos subgrupos",
        xy=(1, 40),
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    plt.tight_layout()
    save("11-02-boxplot-vs-violin")


# ══════════════════════════════════════════════════════════════════════
# 11.2 — DOT PLOT vs BAR CHART (rango angosto lejos de cero)
# ══════════════════════════════════════════════════════════════════════
def graf_11_2_dots_vs_bars():
    paises = [
        "Japón",
        "Suiza",
        "España",
        "Italia",
        "Australia",
        "Canadá",
        "Francia",
        "Suecia",
        "Noruega",
        "Países Bajos",
    ]
    esperanza = [84.6, 83.8, 83.5, 83.3, 83.2, 82.4, 82.3, 82.2, 82.1, 81.7]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Barras vs. puntos: cuando los valores no empiezan en cero",
        fontweight="bold",
        y=1.02,
    )

    ax1.barh(paises, esperanza, color=PALETTE, height=0.6)
    ax1.set_xlim(0, 86)
    ax1.set_title("Barras (deben empezar en cero)", fontweight="bold")
    ax1.set_xlabel("Esperanza de vida (años)")
    ax1.annotate(
        "Todas las barras\nse ven casi iguales",
        xy=(0.5, 0.2),
        xycoords="axes fraction",
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
        ha="center",
    )

    ax2.scatter(esperanza, paises, s=80, color=SECONDARY, zorder=3)
    ax2.set_xlim(81, 85.5)
    ax2.set_title("Dot plot (sin restricción de cero)", fontweight="bold")
    ax2.set_xlabel("Esperanza de vida (años)")
    ax2.grid(axis="x", alpha=0.3)
    ax2.annotate(
        "Las diferencias\nentre países\nson visibles",
        xy=(0.5, 0.2),
        xycoords="axes fraction",
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    # Mark x-axis break
    ax2.plot([80.7, 81], [10.5, 10.5], color="black", linewidth=0.8, clip_on=False)
    ax2.plot([80.7, 80.7], [10.3, 10.7], color="black", linewidth=0.8, clip_on=False)
    ax2.plot([81, 81], [10.3, 10.7], color="black", linewidth=0.8, clip_on=False)

    plt.tight_layout()
    save("11-02-barras-vs-dotplot")


# ══════════════════════════════════════════════════════════════════════
# 11.3 — PIE CHART (bueno) vs HORIZONTAL BARS (mejor) + 3D PIE (malo)
# ══════════════════════════════════════════════════════════════════════
def graf_11_3_pie_vs_bars():
    ventas = pd.DataFrame(
        {
            "categoria": categorias,
            "valor": [35, 28, 18, 12, 7],
        }
    )

    fig = plt.figure(figsize=(12, 4))
    fig.suptitle(
        "Torta 3D vs. Torta 2D vs. Barras horizontales — mismos datos",
        fontweight="bold",
        y=1.04,
    )

    colors_pie = ["#2B579A", "#E74856", "#2E8B57", "#E6A100", "#8B5CF6"]

    ax1 = fig.add_subplot(1, 3, 1)
    wedges, texts, _ = ax1.pie(
        ventas["valor"],
        labels=ventas["categoria"],
        colors=colors_pie,
        autopct="%1.0f%%",
        pctdistance=0.75,
        startangle=90,
        textprops={"fontsize": 7},
    )
    ax1.set_title("Torta 2D (aceptable)", fontweight="bold", fontsize=9)
    ax1.annotate(
        "✓ Pocas categorías\n✓ Partes de un todo",
        xy=(0, -1.3),
        fontsize=7,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    # Simulate distorted pie: exaggerate some slices
    ax2 = fig.add_subplot(1, 3, 2)
    distorsionado = ventas["valor"].astype(float).copy()
    distorsionado.iloc[0] *= 1.5
    distorsionado.iloc[-1] *= 0.5
    wedges2, texts2, _ = ax2.pie(
        distorsionado,
        labels=ventas["categoria"],
        colors=colors_pie,
        autopct="%1.0f%%",
        pctdistance=0.75,
        startangle=90,
        textprops={"fontsize": 7},
    )
    ax2.set_title(
        "Torta desbalanceada\n(nunca la uses)",
        fontweight="bold",
        fontsize=9,
        color=PALETTE_BAD,
    )
    ax2.annotate(
        "✗ Eje no empieza en 0\n✗ Áreas distorsionadas\n✗ Los % no suman 100",
        xy=(0, -1.3),
        fontsize=7,
        color=PALETTE_BAD,
        fontstyle="italic",
        ha="center",
    )

    ax3 = fig.add_subplot(1, 3, 3)
    ventas_sorted = ventas.sort_values("valor")
    ax3.barh(
        ventas_sorted["categoria"], ventas_sorted["valor"], color=PALETTE, height=0.6
    )
    ax3.set_title("Barras horizontales\n(recomendado)", fontweight="bold", fontsize=9)
    ax3.set_xlabel("% del total")
    for i, v in enumerate(ventas_sorted["valor"]):
        ax3.text(v + 0.5, i, f"{v}%", va="center", fontsize=8)
    ax3.annotate(
        "✓ Fácil comparar\n✓ Etiquetas claras",
        xy=(0.5, -0.25),
        xycoords="axes fraction",
        fontsize=7,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    plt.tight_layout()
    save("11-03-torta-vs-barras")


# ══════════════════════════════════════════════════════════════════════
# 11.3 — STACKED BARS: 2 categorías (bien) vs 3+ (mal)
# ══════════════════════════════════════════════════════════════════════
def graf_11_3_stacked():
    meses_abr = [
        "Ene",
        "Feb",
        "Mar",
        "Abr",
        "May",
        "Jun",
        "Jul",
        "Ago",
        "Sep",
        "Oct",
        "Nov",
        "Dic",
    ]
    hombres = [55, 53, 48, 45, 47, 44, 43, 46, 50, 52, 54, 56]
    mujeres = [45, 47, 52, 55, 53, 56, 57, 54, 50, 48, 46, 44]
    cat_a = [30, 28, 25, 22, 24, 20, 18, 21, 27, 29, 31, 33]
    cat_b = [25, 25, 23, 23, 23, 24, 25, 25, 23, 23, 23, 23]
    cat_c = [45, 47, 52, 55, 53, 56, 57, 54, 50, 48, 46, 44]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
    fig.suptitle(
        "Barras apiladas: 2 categorías vs. 3+ categorías", fontweight="bold", y=1.02
    )

    ax1.bar(meses_abr, hombres, color=PALETTE, label="Hombres")
    ax1.bar(meses_abr, mujeres, bottom=hombres, color="#E74856", label="Mujeres")
    ax1.set_title("2 categorías — funciona bien", fontweight="bold")
    ax1.set_ylabel("Ventas (%)")
    ax1.legend(fontsize=8)
    ax1.annotate(
        "Cada barra tiene\nuna sola división\n→ fácil comparar",
        xy=(0.5, 0.75),
        xycoords="axes fraction",
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
        ha="center",
    )

    ax2.bar(meses_abr, cat_a, color=PALETTE, label="Cat. A")
    ax2.bar(meses_abr, cat_b, bottom=cat_a, color="#E74856", label="Cat. B")
    ax2.bar(
        meses_abr,
        cat_c,
        bottom=np.array(cat_a) + np.array(cat_b),
        color="#E6A100",
        label="Cat. C",
    )
    ax2.set_title("3+ categorías — difícil de leer", fontweight="bold")
    ax2.set_ylabel("Ventas (%)")
    ax2.legend(fontsize=8)
    ax2.annotate(
        "Las barras intermedias\n'flotan' sin base fija\n→ imposible comparar",
        xy=(0.5, 0.75),
        xycoords="axes fraction",
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
        ha="center",
    )

    plt.tight_layout()
    save("11-03-stacked-2-vs-3")


# ══════════════════════════════════════════════════════════════════════
# 11.4 — ANSCOMBE'S QUARTET
# ══════════════════════════════════════════════════════════════════════
def graf_11_4_anscombe():
    anscombe = sns.load_dataset("anscombe")

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    fig.suptitle(
        "Cuarteto de Anscombe — r = 0.816 en los cuatro casos",
        fontweight="bold",
        y=1.01,
    )

    descripciones = [
        "Lineal — relación clara",
        "Curvilínea — no lineal",
        "Outlier — un punto arrastra la recta",
        "Vertical — un punto define todo",
    ]
    for i, (ax, desc) in enumerate(zip(axes.flat, descripciones)):
        subset = anscombe[anscombe["dataset"] == f"{['I', 'II', 'III', 'IV'][i]}"]
        ax.scatter(subset["x"], subset["y"], s=40, color=PALETTE, zorder=3)
        slope, intercept = np.polyfit(subset["x"], subset["y"], 1)
        xs = np.linspace(subset["x"].min(), subset["x"].max(), 100)
        ax.plot(xs, slope * xs + intercept, color=PALETTE_BAD, linewidth=1.5, alpha=0.7)
        ax.set_title(
            f"Dataset {['I', 'II', 'III', 'IV'][i]} — {desc}",
            fontweight="bold",
            fontsize=10,
        )
        ax.text(
            0.95,
            0.08,
            "r = 0.816",
            transform=ax.transAxes,
            fontsize=8,
            ha="right",
            fontstyle="italic",
            color="gray",
        )

    plt.tight_layout()
    save("11-04-anscombe")


# ══════════════════════════════════════════════════════════════════════
# 11.4 — SCATTER: COLOR vs SIZE vs SHAPE
# ══════════════════════════════════════════════════════════════════════
def graf_11_4_color_vs_size_vs_shape():
    n = 120
    rng_local = np.random.default_rng(99)
    x = rng_local.normal(50, 15, n)
    y = x * 1.5 + rng_local.normal(0, 12, n)
    grupos = rng_local.choice(["A", "B", "C"], n)
    tamanos = rng_local.uniform(20, 200, n)

    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
    fig.suptitle(
        "Tres formas de agregar una tercera variable al scatterplot",
        fontweight="bold",
        y=1.04,
    )

    colors = {"A": PALETTE, "B": "#E74856", "C": SECONDARY}
    for g in ["A", "B", "C"]:
        mask = grupos == g
        axes[0].scatter(x[mask], y[mask], color=colors[g], s=40, label=g, alpha=0.8)
    axes[0].set_title("Color (recomendado)", fontweight="bold")
    axes[0].legend(fontsize=7)
    axes[0].set_xlabel("X")
    axes[0].set_ylabel("Y")

    for g in ["A", "B", "C"]:
        mask = grupos == g
        axes[1].scatter(
            x[mask],
            y[mask],
            s=tamanos[mask],
            color=PALETTE,
            alpha=0.5,
            edgecolors="none",
        )
    axes[1].set_title("Tamaño (impreciso)", fontweight="bold")
    axes[1].set_xlabel("X")
    axes[1].annotate(
        "El ojo humano\ncompara mal\nlas áreas",
        xy=(0.5, 0.15),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    markers = {"A": "o", "B": "s", "C": "^"}
    for g in ["A", "B", "C"]:
        mask = grupos == g
        axes[2].scatter(
            x[mask], y[mask], marker=markers[g], s=40, color=PALETTE, label=g, alpha=0.8
        )
    axes[2].set_title("Forma (solo categórico)", fontweight="bold")
    axes[2].legend(fontsize=7)
    axes[2].set_xlabel("X")

    plt.tight_layout()
    save("11-04-color-vs-size-vs-shape")


# ══════════════════════════════════════════════════════════════════════
# 11.5 — PUNTOS vs LÍNEAS (series temporales)
# ══════════════════════════════════════════════════════════════════════
def graf_11_5_puntos_vs_lineas():
    meses_idx = np.arange(1, 13)
    ventas = np.array([120, 135, 148, 155, 162, 158, 170, 168, 175, 180, 178, 190])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Serie temporal: puntos vs. líneas — mismos datos", fontweight="bold", y=1.02
    )

    ax1.scatter(meses_idx, ventas, s=60, color=PALETTE, zorder=3)
    ax1.set_xticks(meses_idx)
    ax1.set_xticklabels(["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax1.set_title("Solo puntos", fontweight="bold")
    ax1.set_ylabel("Ventas (miles USD)")
    ax1.grid(alpha=0.3)
    ax1.annotate(
        "Énfasis en\ncada observación\n→ cuesta ver\n   la tendencia",
        xy=(0.75, 0.25),
        xycoords="axes fraction",
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    ax2.plot(
        meses_idx, ventas, "o-", color=SECONDARY, linewidth=2.5, markersize=7, zorder=3
    )
    ax2.set_xticks(meses_idx)
    ax2.set_xticklabels(["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax2.set_title("Puntos + líneas (recomendado)", fontweight="bold")
    ax2.grid(alpha=0.3)
    ax2.annotate(
        "La línea guía el ojo\n→ la tendencia es clara",
        xy=(0.75, 0.25),
        xycoords="axes fraction",
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-05-puntos-vs-lineas")


# ══════════════════════════════════════════════════════════════════════
# 11.5 — LEYENDA vs ETIQUETAS DIRECTAS
# ══════════════════════════════════════════════════════════════════════
def graf_11_5_leyenda_vs_directas():
    meses_idx = np.arange(1, 13)
    rng_local = np.random.default_rng(7)
    prod_a = 100 + np.cumsum(rng_local.normal(5, 8, 12))
    prod_b = 80 + np.cumsum(rng_local.normal(6, 7, 12))
    prod_c = 120 + np.cumsum(rng_local.normal(4, 9, 12))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Múltiples series: leyenda vs. etiquetas directas", fontweight="bold", y=1.02
    )

    ax1.plot(meses_idx, prod_a, linewidth=2, color=PALETTE, label="Producto A")
    ax1.plot(meses_idx, prod_b, linewidth=2, color="#E74856", label="Producto B")
    ax1.plot(meses_idx, prod_c, linewidth=2, color="#E6A100", label="Producto C")
    ax1.set_xticks(meses_idx)
    ax1.set_xticklabels(["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax1.set_title("Con leyenda separada", fontweight="bold")
    ax1.legend(fontsize=8)
    ax1.annotate(
        "El ojo viaja\nleyenda → curva\nida y vuelta",
        xy=(0.3, 0.25),
        xycoords="axes fraction",
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    ax2.plot(meses_idx, prod_a, linewidth=2, color=PALETTE)
    ax2.plot(meses_idx, prod_b, linewidth=2, color="#E74856")
    ax2.plot(meses_idx, prod_c, linewidth=2, color="#E6A100")
    ax2.set_xticks(meses_idx)
    ax2.set_xticklabels(["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    ax2.set_title("Con etiquetas directas (recomendado)", fontweight="bold")
    ax2.text(
        11.5,
        prod_a[-1],
        "Producto A",
        fontsize=8,
        color=PALETTE,
        fontweight="bold",
        va="center",
    )
    ax2.text(
        11.5,
        prod_b[-1],
        "Producto B",
        fontsize=8,
        color="#E74856",
        fontweight="bold",
        va="center",
    )
    ax2.text(
        11.5,
        prod_c[-1],
        "Producto C",
        fontsize=8,
        color="#E6A100",
        fontweight="bold",
        va="center",
    )
    ax2.annotate(
        "La etiqueta está\njunto a la curva\n→ sin viajes",
        xy=(0.3, 0.25),
        xycoords="axes fraction",
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-05-leyenda-vs-etiquetas")


# ══════════════════════════════════════════════════════════════════════
# 11.5 — SUAVIZADO: MEDIA MÓVIL vs LOESS
# ══════════════════════════════════════════════════════════════════════
def graf_11_5_suavizado():
    rng_local = np.random.default_rng(15)
    t = np.arange(0, 100)
    señal = 30 + 0.15 * t + 8 * np.sin(2 * np.pi * t / 30)
    ruido = rng_local.normal(0, 5, 100)
    y = señal + ruido

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Suavizado de series: media móvil vs. LOESS", fontweight="bold", y=1.02
    )

    ax1.scatter(t, y, s=10, color=GRAY, alpha=0.5, label="Datos crudos")
    ax1.plot(
        t[9:],
        pd.Series(y).rolling(window=10).mean().values[9:],
        color=PALETTE,
        linewidth=2,
        label="Media móvil (w=10)",
    )
    ax1.set_title("Media móvil", fontweight="bold")
    ax1.legend(fontsize=8)
    from scipy.interpolate import make_interp_spline

    x_smooth = np.linspace(t.min(), t.max(), 300)
    spl = make_interp_spline(t, y, k=3)
    y_smooth = spl(x_smooth)

    ax2.scatter(t, y, s=10, color=GRAY, alpha=0.5, label="Datos crudos")
    ax2.plot(x_smooth, y_smooth, color=SECONDARY, linewidth=2, label="Spline cúbico")
    ax2.set_title("Spline cúbico (similar a LOESS)", fontweight="bold")
    ax2.legend(fontsize=8)

    plt.tight_layout()
    save("11-05-media-movil-vs-loess")


# ══════════════════════════════════════════════════════════════════════
# 11.6 — BARRAS DE ERROR SIMPLES vs GRADUADAS
# ══════════════════════════════════════════════════════════════════════
def graf_11_6_errorbars():
    grupos_nombres = ["Control", "Tratamiento A", "Tratamiento B"]
    medias = [50, 62, 58]
    err_std = [8, 7, 9]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9, 4))
    fig.suptitle("Barras de error: simples vs. graduadas", fontweight="bold", y=1.02)

    x = np.arange(len(grupos_nombres))
    ax1.bar(
        x,
        medias,
        color=PALETTE,
        width=0.5,
        yerr=err_std,
        capsize=8,
        error_kw={"linewidth": 1.5},
    )
    ax1.set_xticks(x)
    ax1.set_xticklabels(grupos_nombres)
    ax1.set_title("Error simple", fontweight="bold")
    ax1.set_ylabel("Valor")
    ax1.annotate(
        "¿Esto es SD, SE o CI 95%?\nVisualmente son idénticos",
        xy=(0.5, 0.88),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color=PALETTE_BAD,
        fontstyle="italic",
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.8),
    )

    ax2.bar(x, medias, color=SECONDARY, width=0.5)
    for i, (m, e) in enumerate(zip(medias, err_std)):
        ax2.errorbar(
            i, m, yerr=e * 1.96, color="#1A1A1A", linewidth=3, capsize=6, zorder=5
        )
        ax2.errorbar(
            i, m, yerr=e * 1.0, color="#555555", linewidth=2, capsize=5, zorder=5
        )
        ax2.errorbar(i, m, yerr=e * 0.5, color=GRAY, linewidth=1.5, capsize=4, zorder=5)
    ax2.set_xticks(x)
    ax2.set_xticklabels(grupos_nombres)
    ax2.set_title("Error graduado (recomendado)", fontweight="bold")
    from matplotlib.lines import Line2D

    handles = [
        Line2D([0], [0], color="#1A1A1A", linewidth=3),
        Line2D([0], [0], color="#555555", linewidth=2),
        Line2D([0], [0], color=GRAY, linewidth=1.5),
    ]
    ax2.legend(handles, ["CI 95%", "± 1 SD", "± 0.5 SD"], fontsize=7, loc="upper left")
    ax2.annotate(
        "La incertidumbre\nes un espectro,\nno un sí/no",
        xy=(0.5, 0.88),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color="#1A7A3A",
        fontstyle="italic",
        bbox=dict(boxstyle="round", facecolor="white", alpha=0.8),
    )

    plt.tight_layout()
    save("11-06-error-simple-vs-graduado")


# ══════════════════════════════════════════════════════════════════════
# 11.6 — BANDA DE CONFIANZA SIMPLE vs GRADUADA
# ══════════════════════════════════════════════════════════════════════
def graf_11_6_banda_confianza():
    rng_local = np.random.default_rng(23)
    x = np.linspace(0, 10, 30)
    y = 5 + 1.5 * x + rng_local.normal(0, 3, 30)
    coef = np.polyfit(x, y, 1)
    poly = np.poly1d(coef)
    x_fit = np.linspace(0, 10, 100)
    y_fit = poly(x_fit)
    resid_se = np.sqrt(np.sum((y - poly(x)) ** 2) / (len(x) - 2))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle("Banda de confianza: simple vs. graduada", fontweight="bold", y=1.02)

    ax1.scatter(x, y, s=25, color=PALETTE, zorder=3)
    ax1.plot(x_fit, y_fit, color=PALETTE, linewidth=2)
    ax1.fill_between(
        x_fit,
        y_fit - 1.96 * resid_se,
        y_fit + 1.96 * resid_se,
        color=PALETTE,
        alpha=0.15,
    )
    ax1.set_title("Banda CI 95% simple", fontweight="bold")
    ax1.annotate(
        "Una sola zona gris\n→ no distingue niveles\nde certidumbre",
        xy=(0.5, 0.12),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    ax2.scatter(x, y, s=25, color=SECONDARY, zorder=6)
    ax2.plot(x_fit, y_fit, color=SECONDARY, linewidth=2)
    ax2.fill_between(
        x_fit,
        y_fit - 0.67 * resid_se,
        y_fit + 0.67 * resid_se,
        color=SECONDARY,
        alpha=0.35,
        label="50%",
    )
    ax2.fill_between(
        x_fit,
        y_fit - 1.0 * resid_se,
        y_fit + 1.0 * resid_se,
        color=SECONDARY,
        alpha=0.2,
        label="68%",
    )
    ax2.fill_between(
        x_fit,
        y_fit - 1.96 * resid_se,
        y_fit + 1.96 * resid_se,
        color=SECONDARY,
        alpha=0.1,
        label="95%",
    )
    ax2.legend(fontsize=7)
    ax2.set_title("Bandas graduadas (recomendado)", fontweight="bold")
    ax2.annotate(
        "Tres niveles de confianza\n→ la certeza es gradual",
        xy=(0.5, 0.12),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-06-banda-simple-vs-graduada")


# ══════════════════════════════════════════════════════════════════════
# 11.7 — 2×2 MULTIPANEL (práctica integradora)
# ══════════════════════════════════════════════════════════════════════
def graf_11_7_multipanel():
    fig, axes = plt.subplots(2, 2, figsize=(10, 8))
    fig.suptitle(
        "Figura multipanel: 4 vistas del mismo dataset",
        fontweight="bold",
        fontsize=13,
        y=1.01,
    )

    ax = axes[0, 0]
    ax.scatter(
        df["edad"],
        df["gasto_mensual"],
        s=20,
        alpha=0.6,
        color=PALETTE,
        edgecolors="none",
    )
    ax.set_title("Scatterplot: edad vs. gasto", fontweight="bold")
    ax.set_xlabel("Edad")
    ax.set_ylabel("Gasto mensual (USD)")

    ax = axes[0, 1]
    for cat, c in zip(categorias[:3], [PALETTE, "#E74856", "#E6A100"]):
        subset = df[df["categoria"] == cat]["gasto_mensual"]
        if len(subset) > 5:
            sns.kdeplot(data=subset, ax=ax, color=c, label=cat, linewidth=2)
    ax.set_title("Densidad: gasto por categoría", fontweight="bold")
    ax.set_xlabel("Gasto mensual (USD)")
    ax.legend(fontsize=7)

    ax = axes[1, 0]
    sns.boxplot(
        data=df,
        x="region",
        y="gasto_mensual",
        palette=[PALETTE, "#E74856", SECONDARY, "#E6A100"],
        ax=ax,
        linewidth=1.2,
        hue="region",
        legend=False,
    )
    ax.set_title("Boxplot: gasto por región", fontweight="bold")
    ax.set_xlabel("Región")
    ax.set_ylabel("Gasto mensual (USD)")

    ax = axes[1, 1]
    ventas_cat = df.groupby("categoria")["gasto_mensual"].sum().sort_values()
    ax.barh(ventas_cat.index, ventas_cat.values, color=PALETTE, height=0.6)
    ax.set_title("Barras: gasto total por categoría", fontweight="bold")
    ax.set_xlabel("Gasto total (USD)")
    for i, v in enumerate(ventas_cat.values):
        ax.text(v + 100, i, f"${v:,.0f}", va="center", fontsize=8)

    plt.tight_layout()
    save("11-07-multipanel")


# ══════════════════════════════════════════════════════════════════════
# 11.2 — ECDF para comparar distribuciones
# ══════════════════════════════════════════════════════════════════════
def graf_11_2_ecdf():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Histograma + densidad vs. ECDF — comparar distribuciones",
        fontweight="bold",
        y=1.02,
    )

    for cat, c in zip(["Tecnología", "Hogar"], [PALETTE, "#E74856"]):
        datos_cat = df[df["categoria"] == cat]["gasto_mensual"]
        sns.histplot(
            datos_cat,
            ax=ax1,
            color=c,
            alpha=0.4,
            label=cat,
            bins=18,
            stat="density",
            linewidth=0.3,
        )
        sns.kdeplot(datos_cat, ax=ax1, color=c, linewidth=2)
    ax1.set_title("Histograma + densidad", fontweight="bold")
    ax1.legend(fontsize=8)
    ax1.annotate(
        "Depende del ancho\nde bin y del bandwidth",
        xy=(0.5, 0.88),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    for cat, c in zip(["Tecnología", "Hogar"], [PALETTE, "#E74856"]):
        datos_cat = df[df["categoria"] == cat]["gasto_mensual"].sort_values()
        y_ecdf = np.arange(1, len(datos_cat) + 1) / len(datos_cat)
        ax2.step(datos_cat, y_ecdf, where="post", color=c, linewidth=2, label=cat)
    ax2.set_title("ECDF (función de distribución empírica)", fontweight="bold")
    ax2.set_ylabel("Proporción acumulada")
    ax2.legend(fontsize=8)
    ax2.annotate(
        "Sin parámetros arbitrarios\n→ muestra todos los datos",
        xy=(0.5, 0.15),
        xycoords="axes fraction",
        fontsize=8,
        ha="center",
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-02-ecdf")


# ══════════════════════════════════════════════════════════════════════
# 11.4 — SLOPEGRAPH: antes / después
# ══════════════════════════════════════════════════════════════════════
def graf_11_4_slopegraph():
    categorias_s = [
        "Producto A",
        "Producto B",
        "Producto C",
        "Producto D",
        "Producto E",
    ]
    antes = [25, 42, 58, 33, 47]
    despues = [38, 41, 52, 28, 55]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.suptitle(
        "Slopegraph: ranking de ventas antes y después de campaña",
        fontweight="bold",
        y=1.02,
    )

    ax.set_xlim(-0.3, 1.3)
    ax.set_ylim(20, 62)
    ax.axvline(x=0, color="gray", linewidth=0.5, alpha=0.4)
    ax.axvline(x=1, color="gray", linewidth=0.5, alpha=0.4)

    for i, (cat, a, d) in enumerate(zip(categorias_s, antes, despues)):
        color = "#1A7A3A" if d > a else PALETTE_BAD if d < a else GRAY
        ax.plot(
            [0, 1],
            [a, d],
            "o-",
            color=color,
            linewidth=2,
            markersize=8,
            markerfacecolor="white",
            markeredgewidth=2,
        )
        ax.text(-0.08, a, f"{cat}  ({a})", ha="right", va="center", fontsize=9)
        ax.text(1.08, d, f"({d})  {cat}", ha="left", va="center", fontsize=9)

    ax.text(-0.05, 63, "Antes", ha="center", fontsize=11, fontweight="bold")
    ax.text(1.05, 63, "Después", ha="center", fontsize=11, fontweight="bold")
    ax.set_yticks([])
    ax.spines[["top", "right", "left", "bottom"]].set_visible(False)
    ax.annotate(
        "Subió",
        xy=(0.5, 0.92),
        xycoords="axes fraction",
        ha="center",
        fontsize=8,
        fontstyle="italic",
        color="#1A7A3A",
    )
    ax.annotate(
        "Bajó",
        xy=(0.5, 0.1),
        xycoords="axes fraction",
        ha="center",
        fontsize=8,
        fontstyle="italic",
        color=PALETTE_BAD,
    )
    ax.annotate(
        "Sin cambio",
        xy=(0.5, 0.62),
        xycoords="axes fraction",
        ha="center",
        fontsize=8,
        fontstyle="italic",
        color=GRAY,
    )

    plt.tight_layout()
    save("11-04-slopegraph")


# ══════════════════════════════════════════════════════════════════════
# 11.3 — MOSAIC PLOT alternativo: barras apiladas normalizadas
# ══════════════════════════════════════════════════════════════════════
def graf_11_3_proporciones():
    segmentos = ["Premium", "Estándar", "Económico"]
    regiones = ["Norte", "Sur", "Este", "Oeste"]
    datos_reg = np.array(
        [
            [45, 30, 25],
            [20, 50, 30],
            [35, 40, 25],
            [30, 25, 45],
        ]
    )
    datos_reg_pct = datos_reg / datos_reg.sum(axis=1, keepdims=True) * 100

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    fig.suptitle(
        "Proporciones: barras apiladas (absolutas) vs. 100% apiladas",
        fontweight="bold",
        y=1.02,
    )

    bottom = np.zeros(4)
    colors_seg = [PALETTE, SECONDARY, "#E6A100"]
    for i in range(3):
        ax1.bar(
            regiones,
            datos_reg[:, i],
            bottom=bottom,
            color=colors_seg[i],
            label=segmentos[i],
            width=0.6,
        )
        bottom += datos_reg[:, i]
    ax1.set_title("Absolutas — las barras\nmiden distinto", fontweight="bold")
    ax1.set_ylabel("Clientes")
    ax1.legend(fontsize=8)
    ax1.annotate(
        "La altura total\ncambia por región\n→ difícil comparar\n   segmentos",
        xy=(0.7, 0.5),
        xycoords="axes fraction",
        fontsize=8,
        color=PALETTE_BAD,
        fontstyle="italic",
    )

    bottom = np.zeros(4)
    for i in range(3):
        ax2.bar(
            regiones,
            datos_reg_pct[:, i],
            bottom=bottom,
            color=colors_seg[i],
            label=segmentos[i],
            width=0.6,
        )
        bottom += datos_reg_pct[:, i]
    ax2.set_title("100% apiladas — todas miden\nlo mismo", fontweight="bold")
    ax2.set_ylabel("% de clientes")
    ax2.legend(fontsize=8)
    ax2.annotate(
        "Solo sirve si\nel total no importa.\nLa escala oculta\nel tamaño real.",
        xy=(0.7, 0.5),
        xycoords="axes fraction",
        fontsize=8,
        color="#1A7A3A",
        fontstyle="italic",
    )

    plt.tight_layout()
    save("11-03-proporciones-absolutas-vs-norm")


# ══════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("Generando gráficos para Módulo 11...\n")
    graf_11_1_escalas()
    graf_11_1_polar()
    graf_11_2_bins()
    graf_11_2_stacked_vs_density()
    graf_11_2_boxplot_vs_violin()
    graf_11_2_dots_vs_bars()
    graf_11_2_ecdf()
    graf_11_3_pie_vs_bars()
    graf_11_3_stacked()
    graf_11_3_proporciones()
    graf_11_4_anscombe()
    graf_11_4_color_vs_size_vs_shape()
    graf_11_4_slopegraph()
    graf_11_5_puntos_vs_lineas()
    graf_11_5_leyenda_vs_directas()
    graf_11_5_suavizado()
    graf_11_6_errorbars()
    graf_11_6_banda_confianza()
    graf_11_7_multipanel()
    print(f"\n✓ {OUT.name}/ generados en {OUT}")

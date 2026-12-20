"""Etapa 3: estadísticas descriptivas, tablas por pregunta y gráficos."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "outputs"
UMBRAL = 100_000  # Steam Spy desaconseja confiar en cifras menores a 30,000
AZUL, TINTA, GRIS, REJILLA = "#2a78d6", "#0b0b0b", "#52514e", "#e1e0d9"
FUENTE = "Fuente: Steam Spy vía Liza Wood / TidyTuesday (2019). Elaboración propia."
plt.rcParams.update({"text.parse_math": False, "font.family": "DejaVu Sans", "font.size": 10, "text.color": TINTA,
                     "axes.labelcolor": GRIS, "xtick.color": GRIS, "ytick.color": GRIS,
                     "axes.edgecolor": REJILLA, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titlelocation": "left"})

df = pd.read_csv(RAIZ / "data/clean/juegos_limpios.csv")
df["alcanza"] = df["propietarios_min"] >= UMBRAL
BANDAS = ["Menos de $5", "$5 a $9.99", "$10 a $19.99", "$20 a $29.99", "$30 o más"]
df["banda"] = pd.cut(df["precio_usd"], [0, 5, 10, 20, 30, float("inf")],
                     labels=BANDAS, right=False)
EPOCAS = ["2004-2012", "2013-2014", "2015-2016", "2017-2018"]
df["epoca"] = pd.cut(df["anio"], [2003, 2012, 2014, 2016, 2018], labels=EPOCAS)
pago = df[df["tiene_precio"]]


def tasa(grupo):
    t = grupo["alcanza"].agg(juegos="size", exitos="sum")
    t["pct"] = 100 * t["exitos"] / t["juegos"]
    return t


# Descriptivas
desc = df[["precio_usd", "propietarios_min", "metascore", "minutos_promedio_2sem"]].describe(
    percentiles=[.25, .5, .75, .9]).T
desc.to_csv(SALIDA / "descriptivas.csv", float_format="%.2f")

# P1 año, P2 precio, P3 precio dentro de cada época, P4 crítica
por_anio = tasa(df.groupby("anio"))
por_precio = tasa(pago.groupby("banda", observed=True))
cruce = tasa(pago.groupby(["banda", "epoca"], observed=True))
NOTAS = ["Menos de 60", "60 a 69", "70 a 79", "80 a 89", "90 o más"]
con_nota = pago[pago["metascore"].notna()].copy()
con_nota["nota"] = pd.cut(con_nota["metascore"], [0, 60, 70, 80, 90, 101],
                          labels=NOTAS, right=False)
por_nota = tasa(con_nota.groupby("nota", observed=True))
for nombre, t in {"p1_por_anio": por_anio, "p2_por_precio": por_precio,
                  "p3_precio_epoca": cruce, "p4_por_metascore": por_nota}.items():
    t.to_csv(SALIDA / f"{nombre}.csv", float_format="%.2f")

# Tasa ajustada: cada banda con el mismo peso de épocas (el de todos los juegos con precio)
pesos = pago["epoca"].value_counts(normalize=True)
matriz = cruce["pct"].unstack("epoca")[EPOCAS]
ajustada = (matriz * pesos[EPOCAS]).sum(axis=1)
ajustada.rename("pct_ajustado").to_csv(SALIDA / "p3_tasa_ajustada.csv", float_format="%.2f")


def guardar(fig, nombre, nota=""):
    fig.text(0.01, 0.01, (nota + "\n" if nota else "") + FUENTE, fontsize=8, color=GRIS, va="bottom")
    fig.savefig(SALIDA / nombre, dpi=160, facecolor="white")
    plt.close(fig)


def barras(t, titulo, xlabel, nombre, nota):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    b = ax.bar([f"{i}\n(n = {n:,})" for i, n in zip(t.index, t["juegos"])], t["pct"],
               width=.58, color=AZUL)
    ax.bar_label(b, fmt="%.1f%%", padding=3, color=TINTA, fontweight="bold")
    ax.set(xlabel=xlabel, ylabel="% de juegos con 100,000+ propietarios",
           ylim=(0, t["pct"].max() * 1.15))
    ax.set_title(titulo, fontweight="bold", pad=12)
    ax.grid(axis="y", color=REJILLA, lw=.8); ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False); ax.tick_params(length=0)
    fig.tight_layout(rect=(0, .07, 1, 1))
    guardar(fig, nombre, nota)


# G1: dos paneles, nunca doble eje
fig, (a, b) = plt.subplots(2, 1, figsize=(8, 5.6), sharex=True)
fig.suptitle("Se lanzan muchos más juegos y una parte menor llega a 100,000 propietarios",
             x=.01, ha="left", fontweight="bold", fontsize=11.5)
a.bar(por_anio.index, por_anio["juegos"], width=.62, color=AZUL)
a.set_title("Juegos lanzados por año", fontsize=10, color=GRIS); a.set_ylabel("Juegos")
a.yaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
b.plot(por_anio.index, por_anio["pct"], color=AZUL, lw=2, marker="o", ms=6)
b.set_title("Juegos con 100,000+ propietarios", fontsize=10, color=GRIS)
b.set(ylabel="% de los lanzados", xlabel="Año de lanzamiento", ylim=(0, 62))
b.set_xticks(por_anio.index)
for anio in (2013, 2018):
    a.annotate(f"{por_anio.juegos[anio]:,.0f}", (anio, por_anio.juegos[anio]), xytext=(0, 3),
               textcoords="offset points", ha="center", fontweight="bold")
    b.annotate(f"{por_anio.pct[anio]:.1f}%", (anio, por_anio.pct[anio]), xytext=(0, 7),
               textcoords="offset points", ha="center", fontweight="bold")
a.set_ylim(0, por_anio["juegos"].max() * 1.15)
for ax in (a, b):
    ax.grid(axis="y", color=REJILLA, lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
fig.tight_layout(rect=(0, .06, 1, 1))
guardar(fig, "g1_lanzamientos.png",
        "Los juegos recientes tuvieron menos tiempo para acumular propietarios.")

# G2
barras(por_precio, "Los juegos de $20 o más llegan a 100,000 propietarios con más frecuencia",
       "Precio en Steam (USD)", "g2_precio.png", "n = juegos con precio publicado, 2004-2018.")

# G3: mapa de calor, escala secuencial de un solo tono
fig, ax = plt.subplots(figsize=(8, 4.6))
mapa = LinearSegmentedColormap.from_list("azul", ["#e8f1fc", "#86b6ef", "#2a78d6", "#0d366b"])
n = cruce["juegos"].unstack("epoca")[EPOCAS]
im = ax.imshow(matriz, cmap=mapa, aspect="auto", vmin=0, vmax=65)
for i in range(len(BANDAS)):
    for j in range(len(EPOCAS)):
        v = matriz.iloc[i, j]
        ax.text(j, i, f"{v:.1f}%\n(n = {n.iloc[i, j]:,})", ha="center", va="center",
                fontsize=9, color="white" if v > 36 else TINTA)
ax.set_xticks(range(len(EPOCAS)), EPOCAS); ax.set_yticks(range(len(BANDAS)), BANDAS)
ax.set_xticks([k - .5 for k in range(1, 4)], minor=True)
ax.set_yticks([k - .5 for k in range(1, 5)], minor=True)
ax.grid(which="minor", color="white", lw=2); ax.tick_params(which="both", length=0)
for s in ax.spines.values(): s.set_visible(False)
ax.set(xlabel="Época de lanzamiento", ylabel="Precio en Steam (USD)")
fig.suptitle("En cada época, los juegos de $10 o más superan a los de menos de $10",
             x=.01, ha="left", fontweight="bold", fontsize=12)
cb = fig.colorbar(im, ax=ax); cb.set_label("% con 100,000+ propietarios"); cb.outline.set_visible(False)
fig.tight_layout(rect=(0, .07, 1, 1))
guardar(fig, "g3_precio_epoca.png", "n = juegos con precio publicado en cada celda.")

# G4
barras(por_nota, "A mejor nota de la crítica, mayor proporción de juegos con gran alcance",
       "Metascore (0 a 100)", "g4_metascore.png",
       "Solo juegos con precio y Metascore; la mayoría del catálogo no tiene nota.")

resumen = {
    "umbral": UMBRAL, "juegos": len(df), "con_precio": len(pago),
    "precio_mediana": pago["precio_usd"].median(), "precio_media": pago["precio_usd"].mean(),
    "pct_menos_20000": 100 * (df["propietarios_max"] <= 20_000).mean(),
    "pct_sin_metascore": 100 * df["metascore"].isna().mean(),
    "pct_sin_juego_reciente": 100 * (df["minutos_promedio_2sem"] == 0).sum()
                              / df["minutos_promedio_2sem"].notna().sum(),
    "juegos_2013": int(por_anio.juegos[2013]), "juegos_2018": int(por_anio.juegos[2018]),
    "pct_2013": por_anio.pct[2013], "pct_2018": por_anio.pct[2018],
    "por_precio": por_precio["pct"].to_dict(), "n_precio": por_precio["juegos"].to_dict(),
    "ajustada": ajustada.to_dict(),
    "reciente": matriz["2017-2018"].to_dict(), "n_reciente": n["2017-2018"].to_dict(),
    "exitos_reciente": cruce["exitos"].unstack("epoca")["2017-2018"].to_dict(),
    "por_nota": por_nota["pct"].to_dict(), "con_nota": len(con_nota)}
resumen = json.loads(json.dumps(resumen, default=float))
(SALIDA / "resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(resumen, ensure_ascii=False, indent=2))

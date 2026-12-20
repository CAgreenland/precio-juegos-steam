"""Etapa 2: limpia los datos y registra cuántas filas quedan tras cada paso."""
import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
df = pd.read_csv(RAIZ / "data/raw/video_games.csv")
pasos = [{"paso": "Datos originales", "filas": len(df), "eliminadas": 0}]
faltantes = df.isna().sum().to_dict()


def registrar(nombre):
    pasos.append({"paso": nombre, "filas": len(df),
                  "eliminadas": pasos[-1]["filas"] - len(df)})


# 1. Formatos de texto: espacios duros (\xa0) y espacios sobrantes.
filas_nbsp = int(df["owners"].str.contains("\xa0").sum())
for col in ["game", "release_date", "owners", "developer", "publisher"]:
    df[col] = df[col].str.replace("\xa0", " ", regex=False).str.strip()

# 2. Sin título no se puede identificar el juego.
df = df.dropna(subset=["game"])
registrar("Quitar filas sin título")

# 3. Fechas: la mayoría es 'Nov 16, 2004'; unas pocas traen otro formato o solo mes y año.
fecha = pd.to_datetime(df["release_date"], format="%b %d, %Y", errors="coerce")
fechas_otro_formato = int(fecha.isna().sum())
for formato in ["%d %b, %Y", "%b %Y"]:
    fecha = fecha.fillna(pd.to_datetime(df["release_date"], format=formato, errors="coerce"))
df["fecha_lanzamiento"] = fecha
df["anio"] = df["release_date"].str.extract(r"(\d{4})")[0].astype(int)
fechas_sin_resolver = int(fecha.isna().sum())

# 4. Duplicados: mismo título y desarrollador con dos fechas. Queda la más antigua.
clave = df["game"].str.lower() + "|" + df["developer"].fillna("").str.lower()
df = (df.assign(clave=clave).sort_values(["fecha_lanzamiento", "number"])
        .drop_duplicates("clave", keep="first").drop(columns="clave"))
registrar("Quitar duplicados (título + desarrollador)")

# 5. Propietarios: de texto '20,000 .. 50,000' a dos columnas numéricas.
rango = df["owners"].str.replace(",", "").str.split(" .. ", regex=False, expand=True).astype(int)
df["propietarios_min"], df["propietarios_max"] = rango[0], rango[1]

# 6. Precio vacío = gratuito o retirado de la venta; la fuente no lo distingue.
#    No se rellena con 0: la fila se conserva y se marca.
df["tiene_precio"] = df["price"].notna()

limpio = df.rename(columns={
    "game": "juego", "price": "precio_usd", "developer": "desarrollador",
    "publisher": "editor", "average_playtime": "minutos_promedio_2sem",
    "median_playtime": "minutos_mediana_2sem"})[
    ["juego", "fecha_lanzamiento", "anio", "precio_usd", "tiene_precio",
     "propietarios_min", "propietarios_max", "desarrollador", "editor",
     "minutos_promedio_2sem", "minutos_mediana_2sem", "metascore"]]

(RAIZ / "data/clean").mkdir(parents=True, exist_ok=True)
(RAIZ / "outputs").mkdir(exist_ok=True)
limpio.to_csv(RAIZ / "data/clean/juegos_limpios.csv", index=False)
reporte = {"pasos": pasos, "faltantes_originales": faltantes,
           "filas_con_espacio_duro": filas_nbsp,
           "fechas_con_otro_formato": fechas_otro_formato,
           "fechas_sin_resolver": fechas_sin_resolver,
           "con_precio": int(limpio["tiene_precio"].sum()),
           "sin_precio": int((~limpio["tiene_precio"]).sum())}
(RAIZ / "outputs/limpieza.json").write_text(
    json.dumps(reporte, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(reporte, ensure_ascii=False, indent=2))

"""Etapa 5: recalcula las cifras clave SIN pandas, desde el CSV original, y las compara."""
import csv
import json
import re
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
res = json.loads((RAIZ / "outputs/resumen.json").read_text(encoding="utf-8"))
NA = {"", "NA"}
juegos = {}
with open(RAIZ / "data/raw/video_games.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        titulo = r["game"].replace("\xa0", " ").strip()
        if titulo in NA:
            continue
        dev = "" if r["developer"] in NA else r["developer"].replace("\xa0", " ").strip()
        anio = int(re.search(r"\d{4}", r["release_date"])[0])
        fila = (anio, None if r["price"] in NA else float(r["price"]),
                int(re.split(r"\s*\.\.\s*", r["owners"])[0].replace(",", "")))
        clave = (titulo.lower(), dev.lower())
        if clave not in juegos or anio < juegos[clave][0]:
            juegos[clave] = fila

limites = [(5, "Menos de $5"), (10, "$5 a $9.99"), (20, "$10 a $19.99"),
           (30, "$20 a $29.99"), (float("inf"), "$30 o más")]
cuenta = defaultdict(lambda: [0, 0])
for anio, precio, duenos in juegos.values():
    grupos = [("anio", anio)]
    if precio is not None:
        banda = next(b for tope, b in limites if precio < tope)
        grupos += [("precio", banda)] + ([("reciente", banda)] if anio >= 2017 else [])
    for g in grupos:
        cuenta[g][0] += 1
        cuenta[g][1] += duenos >= 100_000

pruebas = [("juegos limpios", len(juegos), res["juegos"])]
pct = lambda g: 100 * cuenta[g][1] / cuenta[g][0]
for a in (2013, 2018):
    pruebas += [(f"juegos {a}", cuenta["anio", a][0], res[f"juegos_{a}"]),
                (f"% {a}", pct(("anio", a)), res[f"pct_{a}"])]
for _, b in limites:
    pruebas += [(f"% {b}", pct(("precio", b)), res["por_precio"][b]),
                (f"% {b} (2017-2018)", pct(("reciente", b)), res["reciente"][b])]
malas = 0
for nombre, propio, pandas_ in pruebas:
    ok = abs(propio - pandas_) < 1e-6
    malas += not ok
    print(f"{'OK ' if ok else 'MAL'} {nombre}: {propio:.2f} vs {pandas_:.2f}")
print(f"{len(pruebas) - malas} de {len(pruebas)} comprobaciones coinciden")
raise SystemExit(bool(malas))

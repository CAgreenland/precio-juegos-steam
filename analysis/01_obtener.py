"""Etapa 1: descarga el dataset original a data/raw/ (no se edita a mano)."""
from pathlib import Path
from urllib.request import urlretrieve

URL = ("https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/"
       "data/2019/2019-07-30/video_games.csv")
DESTINO = Path(__file__).resolve().parents[1] / "data" / "raw" / "video_games.csv"

if DESTINO.exists():
    print(f"Ya existe {DESTINO.name}; bórralo si quieres descargarlo de nuevo.")
else:
    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    urlretrieve(URL, DESTINO)
    print(f"Descargado: {DESTINO.name} ({DESTINO.stat().st_size:,} bytes)")

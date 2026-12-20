# ¿A qué precio lanzar un juego en Steam?

Trabajo final de Fundamentos de Ciencia de Datos (ISIL, 2026-20).

**Pregunta:** ¿qué rango de precio se asocia con una mayor probabilidad de llegar a 100,000 propietarios en Steam?
**Para quién:** un estudio independiente que debe fijar el precio de lanzamiento de su juego.

## Fuente

Steam Spy, recopilado por Liza Wood y publicado en [TidyTuesday, 30 de julio de 2019](https://github.com/rfordatascience/tidytuesday/tree/main/data/2019/2019-07-30). El repositorio tiene licencia CC0 1.0. Más detalle en [datos.md](datos.md).

## Cómo ejecutarlo

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python analysis/01_obtener.py
python analysis/02_limpiar.py
python analysis/03_analizar.py
python analysis/04_pagina.py
python analysis/05_verificar.py
```

## Estructura

- `data/raw/`: datos originales, sin editar
- `data/clean/`: datos limpios generados por el código
- `analysis/`: scripts de obtención, limpieza, análisis, página y verificación
- `outputs/`: tablas, gráficos y resúmenes generados
- `docs/`: página publicada

Elaborado con apoyo de Claude Code.

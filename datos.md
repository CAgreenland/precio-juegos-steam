# Datos

- **URL:** https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2019/2019-07-30/video_games.csv
- **Descarga:** 19/12/2026, con `analysis/01_obtener.py`
- **Permiso:** el repositorio TidyTuesday tiene licencia CC0 1.0. Los datos proceden de las descargas gratuitas de Steam Spy; no se encontró una licencia aparte para esa recopilación.
- **Tamaño:** 26,688 filas y 10 columnas. Juegos lanzados de 2004 a 2018.
- **Datos personales:** ninguno de jugadores; solo cifras agregadas por juego.

| Variable original | Significado | Unidad |
| --- | --- | --- |
| game | Título | texto |
| release_date | Fecha de lanzamiento | fecha |
| price | Precio en Steam | USD |
| owners | Propietarios estimados | rango de personas |
| developer / publisher | Desarrollador / editor | texto |
| average_playtime / median_playtime | Tiempo jugado en las últimas dos semanas | minutos |
| metascore | Nota de la crítica | 0 a 100 |

## Problemas y reglas

| Problema | Regla |
| --- | --- |
| 3 filas sin título | Se eliminan |
| 41 pares con el mismo título y desarrollador | Se conserva la fecha más antigua |
| 42 fechas con otro formato | Se convierten; las que solo traen mes usan el día 1 |
| `owners` es texto con espacios duros | Se separa en mínimo y máximo numéricos |
| 3,095 precios vacíos (3,093 tras limpiar) | Se marcan; no se rellenan con 0 |
| 23,838 Metascore vacíos | Se conservan; P4 usa solo los que tienen nota y precio |

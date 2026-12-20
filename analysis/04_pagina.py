"""Etapa 4: genera docs/index.html solo con cifras y gráficos de outputs/."""
import json
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
r = json.loads((RAIZ / "outputs/resumen.json").read_text(encoding="utf-8"))
l = json.loads((RAIZ / "outputs/limpieza.json").read_text(encoding="utf-8"))
for g in (RAIZ / "outputs").glob("g*.png"):
    shutil.copy(g, RAIZ / "docs" / g.name)

p, rec, nota = r["por_precio"], r["reciente"], r["por_nota"]
MEDIO, BAJO = "$10 a $19.99", "$5 a $9.99"
pasos = "".join(f"<tr><td>{x['paso']}</td><td>{x['eliminadas']:,}</td><td>{x['filas']:,}</td></tr>"
                for x in l["pasos"])
tabla = "".join(f"<tr><td>{b}</td><td>{r['n_precio'][b]:,}</td><td>{p[b]:.1f}%</td>"
                f"<td>{r['ajustada'][b]:.1f}%</td><td>{rec[b]:.1f}%</td></tr>" for b in p)


def seccion(titulo, img, alt, texto):
    return f"""<section><h2>{titulo}</h2><p>{texto}</p>
<figure><img src="{img}" alt="{alt}" loading="lazy"></figure></section>"""


html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>¿A qué precio lanzar un juego en Steam?</title>
<meta name="description" content="Análisis de {r['juegos']:,} juegos de Steam lanzados entre 2004 y 2018.">
<style>
:root{{color-scheme:light}}*{{box-sizing:border-box}}
body{{margin:0;font:17px/1.6 system-ui,"Segoe UI",sans-serif;color:#191919;background:#fff}}
header{{background:#0e3d7e;color:#fff;padding:56px 0 44px}}
header>div,main,footer{{max-width:820px;margin:auto}}header>div,main,footer{{padding:0 20px}}
h1{{font-size:clamp(1.8rem,5vw,2.7rem);line-height:1.15;margin:0 0 14px}}
h2{{font-size:1.45rem;line-height:1.25;margin:52px 0 10px}}
header p{{margin:0;font-size:1.1rem}}
.respuesta{{border-bottom:1px solid #c2c2c2;padding:30px 0;font-size:1.2rem}}
figure{{margin:18px 0}}img{{width:100%;height:auto;display:block}}
.tabla{{overflow-x:auto}}table{{border-collapse:collapse;width:100%;font-size:.95rem;font-variant-numeric:tabular-nums}}
th,td{{text-align:right;padding:9px 10px;border-bottom:1px solid #e7e7e7}}
th:first-child,td:first-child{{text-align:left}}th{{color:#595959}}
a{{color:#1757ac}}footer{{color:#595959;font-size:.92rem;padding-top:30px;padding-bottom:50px}}
</style></head><body>
<header><div><h1>¿A qué precio lanzar un juego en Steam?</h1>
<p>Para estudios independientes que deben fijar su precio de lanzamiento. Análisis de {r['juegos']:,} juegos publicados entre 2004 y 2018.</p></div></header>
<main>
<p class="respuesta">El rango de <strong>{MEDIO}</strong> es un buen punto de partida. Entre los juegos de 2017 y 2018, el {rec[MEDIO]:.1f}% llegó a 100,000 propietarios, frente al {rec[BAJO]:.1f}% de los que cuestan {BAJO}. Es una asociación: subir el precio no garantiza más jugadores.</p>
{seccion("¿Es más difícil destacar ahora?", "g1_lanzamientos.png", "Barras de juegos lanzados por año y línea del porcentaje con 100,000 propietarios",
f"En 2013 se lanzaron {r['juegos_2013']:,} juegos y en 2018, {r['juegos_2018']:,}. La proporción que alcanzó 100,000 propietarios pasó de {r['pct_2013']:.1f}% a {r['pct_2018']:.1f}%. Parte de la caída se debe a que los juegos recientes tuvieron menos tiempo para venderse.")}
{seccion("¿Qué precios tienen mayor alcance?", "g2_precio.png", "Barras del porcentaje de juegos con 100,000 propietarios por rango de precio",
f"Llegó a 100,000 propietarios el {p['Menos de $5']:.1f}% de los juegos de menos de $5 y el {p['$20 a $29.99']:.1f}% de los de $20 a $29.99. Desde $30 la proporción ya no sube ({p['$30 o más']:.1f}%).")}
{seccion("¿Se mantiene al comparar juegos de la misma época?", "g3_precio_epoca.png", "Mapa de calor del porcentaje con 100,000 propietarios por precio y época",
"Sí. En las cuatro épocas, todos los rangos desde $10 superan a los dos rangos de menos de $10. La diferencia no se explica solo por la antigüedad del juego.")}
<div class="tabla"><table><thead><tr><th>Precio</th><th>Juegos</th><th>% con 100,000+</th><th>% ajustado por época</th><th>% en 2017-2018</th></tr></thead><tbody>{tabla}</tbody></table></div>
{seccion("¿Cuánto acompaña la calidad?", "g4_metascore.png", "Barras del porcentaje con 100,000 propietarios por rango de Metascore",
f"Entre los {r['con_nota']:,} juegos con precio y nota de la crítica, alcanzó el umbral el {nota['Menos de 60']:.1f}% de los que tienen menos de 60 puntos y el {nota['80 a 89']:.1f}% de los que tienen de 80 a 89.")}
<section><h2>Cómo se limpiaron los datos</h2>
<div class="tabla"><table><thead><tr><th>Paso</th><th>Filas eliminadas</th><th>Filas restantes</th></tr></thead><tbody>{pasos}</tbody></table></div>
<p>También se convirtieron a número los rangos de propietarios y se unificaron {l['fechas_con_otro_formato']} fechas con otro formato. Hay {l['sin_precio']:,} juegos sin precio: son gratuitos o fueron retirados, y la fuente no los distingue. Se conservan, pero no entran en las comparaciones de precio.</p></section>
<section><h2>Qué no dicen estos datos</h2><ul>
<li>Los propietarios son estimaciones de Steam Spy publicadas en rangos, no ventas exactas. Incluyen regalos, paquetes y fines de semana gratis.</li>
<li>El precio es el registrado en 2019, que puede diferir del precio de lanzamiento.</li>
<li>No hay datos de presupuesto ni de marketing. Los juegos caros suelen venir de estudios más grandes, y eso puede explicar parte de la diferencia.</li>
<li>Los datos terminan en 2018. Conviene actualizarlos antes de fijar un precio hoy.</li></ul></section>
</main><footer><p><strong>Fuente:</strong> Steam Spy, recopilado por Liza Wood y publicado por <a href="https://github.com/rfordatascience/tidytuesday/tree/main/data/2019/2019-07-30">TidyTuesday (2019)</a>, repositorio con licencia CC0 1.0. Metodología en <a href="https://steamspy.com/about">Steam Spy</a>.</p>
<p>Cifras y gráficos generados con Python (pandas y Matplotlib). Trabajo final de Fundamentos de Ciencia de Datos, ISIL, 2026-20. Elaborado con apoyo de Claude Code.</p></footer></body></html>"""
(RAIZ / "docs/index.html").write_text(html, encoding="utf-8")
print("Generado: docs/index.html")

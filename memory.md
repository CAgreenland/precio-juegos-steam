# Memoria

**Estado (19/12/2026):** datos, limpieza, análisis, gráficos y página listos en local. Falta publicar.

## Decisiones
- Umbral de 100,000 propietarios.
- Precio vacío no equivale a gratuito.
- Comparar precios dentro de cada época, porque los juegos antiguos tuvieron más tiempo.

## Registro de IA
| Qué hizo la IA | Cómo se comprobó |
| --- | --- |
| Propuso la pregunta y la fuente a partir del enunciado | Descarga directa y lectura de licencia y diccionario |
| Detectó espacios duros en `owners` al fallar la conversión a número | Conteo: 26,688 filas afectadas |
| Propuso la comparación por época para evitar una conclusión engañosa | Tabla `p3_precio_epoca.csv` y tasa ajustada |
| Escribió los scripts y la página | Recalculo sin pandas: 15 de 15 cifras coinciden |

Decisiones del estudiante: pendiente de completar.

## Próximo paso
Publicar el repositorio, activar GitHub Pages y abrir ambos enlaces en una ventana privada.

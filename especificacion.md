# Especificación

- **Pregunta principal:** ¿qué rango de precio se asocia con una mayor probabilidad de llegar a 100,000 propietarios en Steam?
- **Usuario y decisión:** un estudio independiente que fija el precio de lanzamiento de su juego.
- **Flujo:** CSV público → limpieza con pandas → tablas y gráficos en `outputs/` → página en `docs/`.

| Pregunta de análisis | Cálculo | Gráfico |
| --- | --- | --- |
| P1. ¿Es más difícil destacar ahora? | Lanzamientos y % con 100,000+ propietarios por año | Dos paneles |
| P2. ¿Qué precios tienen mayor alcance? | % por rango de precio | Barras |
| P3. ¿Se mantiene entre juegos de la misma época? | % por precio y época; tasa ajustada | Mapa de calor |
| P4. ¿Cuánto acompaña la calidad? | % por rango de Metascore | Barras |

**Umbral:** 100,000 propietarios. Steam Spy desaconseja confiar en cifras menores a 30,000.

**Fuera de alcance:** modelos predictivos, ingresos y juegos posteriores a 2018.

| Etapa | Comprobación | Estado |
| --- | --- | --- |
| Limpieza | Sin títulos vacíos, duplicados ni fechas sin resolver | Verificado |
| Análisis | `05_verificar.py` coincide con pandas en 15 de 15 cifras | Verificado |
| Gráficos | Título, ejes y fuente en los cuatro | Verificado |
| Publicación | Página y repositorio abren sin iniciar sesión | Pendiente |

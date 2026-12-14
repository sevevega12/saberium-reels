# C01 · Corto del huevo (réplica de R06)

Primer vídeo corto (6 a 10 s) de Saberium. Referencia: R06 en `claude/analisis-videos-referencia.md` (huevo que rueda y cae de una encimera, y tarjetas de texto al ritmo).

Estado (14-12-2026): idea aprobada por Seve y por Yannick con una prueba privada que usaba el clip de R06. **Falta el clip propio del huevo** (grabado por Seve o de un banco con licencia libre como Pexels). El clip de R06 no está en este repositorio y no se publica.

## Tiempos (copiados de R06 al fotograma, 30 fps, 7,0 s)

| Fotogramas | Segundos | Qué sale |
|---|---|---|
| 0–63 | 0–2,13 | Clip del huevo; el corte cae justo cuando el huevo sale del borde |
| 64–85 | 2,13–2,87 | «¿Necesitas una web?» (fondo blanco) |
| 86–111 | 2,87–3,73 | «Clara.» (azul noche) |
| 112–136 | 3,73–4,57 | «Rápida.» (blanco) |
| 137–162 | 4,57–5,43 | «Hecha para ti.» (azul noche) |
| 163–209 | 5,43–7,00 | «Comenta WEB y te enseñamos gratis cómo quedaría la tuya» (blanco, WEB en pastilla) |

Sin música: la pone Seve en Instagram, con el mismo audio que R06 y empezando en el mismo punto para que los cortes caigan en los golpes.

## Cómo se monta

1. `python3 tarjetas.py tarjetas.mp4` (Poppins, cairocffi, opencv). Sale la parte de las tarjetas: 146 fotogramas, 4,87 s.
2. Recortar el clip propio a 64 fotogramas en vertical 1080×1920, con el huevo saliendo del borde en el fotograma 63.
3. Juntar clip + tarjetas y añadir una pista de audio muda (ffmpeg concat + anullsrc).
4. Comprobar los cortes con el método de análisis: deben caer en 2,133 / 2,867 / 3,733 / 4,567 / 5,433 s.

# 24 · No es solo una web (réplica adaptada)
- **Estado (17-12-2026): terminado.** `reels/2026-12-23-no-es-solo-una-web.mp4`, 36,5 s, 1080×1920, 30 fps. La voz acaba en el segundo 35; el resto es la tarjeta final.
- **Referencia:** vídeo pasado por Seve el 17-12 (snapgram fobg0rbtnio7, 56 s, sistema para una clínica dental). Mismos pasos, rótulos y subtítulos.
- **Qué cambia:** inmobiliaria inventada («Tramo»), azul de Saberium en lugar de amarillo. En el original el cliente edita la web desde un panel; aquí los cambios los hace Saberium gratis (norma del proyecto).
- Las fotos son las 3D del vídeo 25 (`montaje/img` y `montaje/fu` de aquella carpeta).
- **Seve (17-12-2026): le encanta el borrador.** Solo pide acortarlo un poco. `e.html` está hecho para el guion largo: ajustar las palabras al corto cuando llegue la voz.
- **Reparto (17-12-2026):** lo termina el chat «A MI ESTILO», no la tarea de la noche. Al acabar: copiar el MP4 a `reels/2026-12-23-no-es-solo-una-web.mp4`, dejar aquí la descripción y los hashtags, y poner la fila del Registro en «vídeo aprobado». La tarea de las 9:50 lo publica el miércoles 23.
- **Voz (17-12-2026):** lista en `voz.mp3` de esta carpeta, con el guion corto. Dura 42,3 s, más que los 35 previstos. Hay pausas largas entre frases que se pueden recortar; la velocidad no se toca.
- **Tiempos por palabra:** `palabras.json` (palabra, inicio y fin en segundos) y `montaje/24_t.json`, ya con el formato que lee `guion.py`.

## Cómo se vuelve a montar

Desde `montaje/`, con `voz.mp3` al lado y las carpetas `img` y `fu` del vídeo 25:

1. `python3 recorta.py`: recorta solo los silencios, sin acelerar la voz. Lee `voz_palabras.json` (tiempos de la voz original) y escribe `24_mezcla.wav` y `24_t.json` (tiempos ya recortados).
2. `python3 guion.py` y `python3 graba.py v 0:1095`.
3. Unir `fr/%04d.jpg` a 30 fps con `24_mezcla.wav` en ffmpeg.

## Para Instagram

Una web puede ser un escaparate o puede trabajar contigo. 🏡

Esta es la idea para una inmobiliaria: los pisos bien enseñados, visitas que se piden solas, conexión con tu programa y respuestas también cuando la oficina está cerrada. La inmobiliaria del vídeo es inventada, para enseñarte cómo funciona.

¿Qué te gustaría que hiciera la tuya?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#inmobiliaria #agenteinmobiliario #marketinginmobiliario #paginaweb #negociolocal

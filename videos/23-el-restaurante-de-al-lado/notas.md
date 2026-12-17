# 23 · El restaurante de al lado (réplica adaptada)
- **Estado (17-12-2026):** terminado con voz, 40,5 s: `reels/2026-12-26-el-restaurante-de-al-lado.mp4`. Falta el visto bueno de Seve al vídeo y a la fecha propuesta (sábado 26). Con su ok, poner la fila del Registro en «vídeo aprobado».
- **Referencia:** vídeo pasado por Seve el 17-12 (snapgram qjsrgonlew92, 44 s, 3D, dos barberías). Estructura: 0–4,7 calle con las dos fachadas y gente entrando en la buena; 4,7–8,4 la protagonista duda; 8,4–13,2 móvil con el primero (hay que llamar); 13,2–18,3 móvil con el segundo (enlace, día, hora, confirmado); 18,3 «+1 cliente»; 19,9 sale con el móvil; 21,5 tarjeta de sellos; 24,4 intenta irse y se da la vuelta; 27,7 trae a tres amigos, contador 1/3–3/3; 32,9 mensaje al grupo; 34 amigos con el móvil; 35 fila entrando, «Coste: una barba»; 39,2 el de al lado, solo; 41,5 cierre con el rótulo cambiado.
- **Montaje previsto:** un fotograma entero tarda 60–130 s. No cabe animarlo todo: fondos fijos por plano, personajes aparte con transparencia (ciclo de andar de 12 fotogramas) y reflejo en el suelo; pantallas del móvil en HTML.
- Seve pidió copiarlo, aunque el «de al lado» estaba en la lista de conceptos gastados. Sin nombres de negocios reales.

## Retomado (17-12-2026, tarde)
Seve: «sigue con el del restaurante; no te enfoques tanto en la calidad del vídeo sino en el contenido».
- **Idea:** es un partido. Marcador fijo «Casa Emilio 0 – 0 Lumbre» que sube con cada cliente; al final cambia a «TÚ 0 – 4 EL DE AL LADO». Gancho: un imán gigante arrastra a la gente de un local al otro.
- **Método rápido:** un solo fondo 3D (`calle.py vacio`) y personajes recortados con transparencia (`gente.py`, carpeta `sp/`), movidos en `r.html`. Todo en unos 10 minutos en lugar de horas.
- **Estado:** borrador mudo de 43 s. Con la voz: `23_t.json` (de `alinea.py` y `voz.py`, vídeo 22), `guion.py` y `graba.py`. Las fuentes y `noche.jpg` están en el vídeo 25.

## Con voz (17-12-2026)

- **Voz:** generada por Claude a petición de Seve en el chat «A MI ESTILO»: ElevenLabs, «Sofia - Natural Conversations», `eleven_multilingual_v2`, una toma. La transcripción coincide con el guion palabra por palabra.
- **Pausas:** `montaje/recorta.py` quita silencios (de 46,1 a 40,5 s) sin acelerar la voz. Lee `voz_palabras.json` y escribe `23_t.json` y `23_mezcla.wav`. Después, `guion.py`, `graba.py v 0:1214` y ffmpeg a 30 fps.

## Para Instagram

Viernes, nueve de la noche. Dos restaurantes, uno al lado del otro. ¿Por qué Marta entra siempre en el mismo? 🍽️

Porque en uno hay que llamar y en el otro reserva desde el móvil. Porque a la quinta cena le invitan. Y porque, si trae a tres amigos, el postre lo pone la casa.

No hace falta bajar precios: hace falta ponérselo fácil y darle un motivo para volver. Marta y los dos restaurantes son inventados, pero la idea te la puedes llevar tal cual.

¿Cómo reservan mesa en el tuyo?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#restaurantes #hosteleria #marketingpararestaurantes #reservasonline #negociolocal

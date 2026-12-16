# 22 · Los que pintan pistas (réplica adaptada)

- **Estado:** guion pendiente de que Seve lo apruebe y grabe la voz. Vídeo sin empezar.
- **Referencia:** vídeo que pasó Seve el 15-12-2026 (22 s, español). Archivo snapgram mihw0taiyyye. No se usan sus imágenes.
- **Estructura de la referencia:** 0–7,4 s tres planos de gente pintando pistas (roja, turquesa a los 3,5 s, amarilla a los 5,8 s) con una palabra cada vez sobre una franja negra; 7,4 s corte a negro y «IGUAL QUE TÚ»; 8,5–13 s el texto se acumula línea a línea sobre un chico trabajando de noche; 14–17,5 s «RECUERDA / NO ES UN RIESGO…»; 20 s «EMPIEZA HOY» y fundido a negro.
- **Por qué funciona:** la pregunta obliga a quedarse, la imagen hipnotiza y el corte a negro cambia el «ellos» por «tú».
- **Qué cambia:** aquí la pregunta sí se responde (la referencia la deja a medias) y el golpe es la web que siempre se deja para luego.
- **Problema:** la web se aplaza año tras año y quien busca el negocio no encuentra nada · **Solución:** empezar hoy, con la propuesta gratis
- **Gancho:** tensión visual · **Cuerpo:** historia con giro a negro · **E de valor:** emocionar
- **Objeto:** rodillo que cierra el círculo de pintura · **Mundo visual:** pista deportiva recién pintada, vista desde arriba

## Idea de montaje
Vista desde arriba: sombrero, brazos, rodillo y la pintura cerrándose alrededor de los pies. Corte a negro en «Con tu web». Si Seve permite pexels.com en Capacidades, se puede usar un clip real con licencia.

## Para Instagram
Parece que no tienen salida. Y siempre la tienen. 🎨

Con la web pasa al revés: se deja para el mes que viene, y mientras tanto la gente te busca y no encuentra nada. Una web clara dice qué haces, dónde estás y cómo escribirte, también cuando tienes el local cerrado.

¿Cuánto llevas diciendo que la vas a hacer?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#diseñoweb #paginaweb #negocioslocales #emprendedores #saberium

## Cambio del 15-12-2026 (tarde)
Seve quiere el guion casi igual que la referencia y pone él la voz. Claude monta lo que va después del gancho.
- Hecho: `despues-del-gancho/22-despues-del-gancho.mp4` (17 s, sin sonido), con los tiempos de la referencia desde el segundo 7,5 y el cierre añadido. Escena 3D propia (`esc.py`, Blender) y textos (`cola.py`). Las rutas de los dos guiones son las de aquella sesión.
- Falta: el gancho (0–7,5 s) con imágenes y voz propias. La grabación de pantalla que pasó Seve es el vídeo original de la otra cuenta: no se usa.

## Versión nueva (16-12-2026)
Seve rechazó la primera parte montada (una sola escena del portátil: «mala calidad, sin 3D ni motion graphics»). Quiere **un cambio de escena por cada frase**. Aquella versión se ha borrado.
- **Opción 1, 3D:** `montaje/mundo.py` (Blender, ocho escenas) → `montaje/fr/` (417 fotogramas) → `montaje/monta.py A salida.mp4 gancho.mp4`.
- **Opción 2, negro:** `monta.py B`. Cada frase entra, desaparece y deja paso a la siguiente; en «Empieza hoy» se enciende la escena 8.
- Duran 23,6 s y van sin sonido. Los tiempos están en la lista `E` de `monta.py`: se ajustan cuando Seve pase la voz.
- El gancho es la grabación que pasó Seve, sin sonido (decisión suya). No se sube a este repositorio público.
- Render: 720×1280, 6 muestras y limpieza de ruido en modo rápido, unos 8–10 s por fotograma.

## Con voz (16-12-2026)
- Seve subió la voz (los dos MP3 eran el mismo archivo). Va en las dos versiones; las dos duran 24,4 s.
- `montaje/alinea.py` saca el tiempo de cada palabra comparando la voz con una sintética (espeak + DTW); sirve para cualquier vídeo con voz. Resultado en `pal.json`.
- Seve quiere publicar las dos, una primero y otra después, para comparar. Fechas propuestas, sin confirmar: 3D el sábado 19, negro el sábado 26. Los MP4 no están en el repositorio: llevan el gancho de la referencia.

## Voces nuevas (16-12-2026, 11:00)
A Seve no le gustó la voz «Pablo - Casual». Ahora: **3D con «Gabo - Deep, Evocative and Resonant»** (26,5 s) y **negro con «Mario - Evocative, Deep and Warm»** (24,3 s). `montaje/voz.py` acorta los silencios sin acelerar la voz. Montar: `VOZ=gabo monta.py A salida.mp4` y `VOZ=mario monta.py B salida.mp4`.

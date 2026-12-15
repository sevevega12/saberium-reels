# C02 · «No. Le hice la web.» (réplica de R11)

Chat «¿Esta empresa es tuya?» / «No. Le hice la web.», zoom a la respuesta y muestrario de Amperiza, Atlantis Charters y The Barber Kingdom en tarjetas sobre su propio color desenfocado. Referencia: R11 en `claude/analisis-videos-referencia.md`.

- Cortes copiados de R11 al fotograma (30 fps): zoom en 75; webs en 159, 168, 188, 200, 217, 229, 247, 275, 288, 305, 314 y 319; el original acaba en 358. Se añaden 50 fotogramas con «Comenta WEB y te enseñamos gratis cómo quedaría la tuya» (13,6 s en total).
- Sin música: Seve pone en Instagram el audio de R11 desde el principio para que los cortes caigan en los golpes.
- `python3 montaje.py salida.mp4` (cairocffi, opencv, Poppins). Usa las capturas de `assets/webs/escritorio/`. Con grabaciones de pantalla de las tres webs quedaría mejor.

## v2 (15-12-2026): webs inventadas

Seve prefiere webs inventadas con nivel de estudio en vez de las capturas reales. En `webs/` hay seis webs hechas en HTML (Ohm & Roble, Ocre, Umbral, caudal°, Brasa Lenta y pulso.), sin fotos, con su animación propia (circuito que se enciende, abanico de colores, plano que se dibuja, olas, brasas, electrocardiograma).

1. `cd webs && npm install` (fuentes de @fontsource) y `python3 tomas.py`: captura con Chrome sin pantalla las 12 tomas con los fotogramas de R11.
2. `python3 ../montaje_v2.py salida.mp4` (ajusta `TOMAS_DIR`).

Pendiente: webs con fotos cuando Seve permita `images.pexels.com` y `images.unsplash.com` en Capacidades.

## v3 (15-12-2026): más lenta y con el chat de R11

- Chat copiado de R11 medida a medida (franja, avatar, burbujas gris y morada #5A3CF3, letra Inter, zoom seco en el fotograma 72), en español.
- Cada web dura 3 golpes a 123 BPM (unos 1,46 s) en vez de 0,3–0,9 s. Cortes en `webs/cuts.txt` (159, 203, 247… 686). Dura 24,5 s con el cierre.
- `cd webs && python3 tomas_v3.py`, luego `python3 ../montaje_v3.py salida.mp4`.

## v4 (15-12-2026)

Los mensajes se envían con animación: la pregunta aparece con rebote, la burbuja morada «escribiendo» con tres puntos (fotogramas 15–33) y la respuesta salta en el 34. `python3 montaje_v4.py salida.mp4`. Música: «Training Season (Live from the Royal Albert Hall)», Dua Lipa.

## v5 (15-12-2026)

Sonidos de mensaje hechos en código (`sonidos.py`): «pop» al llegar la pregunta (0 s), uno suave al empezar «escribiendo» y un soplido al enviar la respuesta (1,03 s). El resto del audio va en silencio para que Seve ponga la canción en Instagram sin quitar el sonido original.

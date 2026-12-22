# Motor de reels de Saberium

Biblioteca para montar los reels de @saberium.studio. Lo que se repite en todos los vídeos se programa una sola vez aquí. Cada vídeo escribe solo sus escenas.

Probado el 18 de noviembre de 2026 con la plantilla `videos/00-plantilla`: borrador en 1,5 minutos y render final en unos minutos, en una máquina de 2 núcleos.

## Lo que pone el motor (igual en todos los vídeos)

- Render fotograma a fotograma a 1080×1920 y 30 fps con Chrome, y codificación H.264 con ffmpeg.
- Tiempos sacados de la voz real: detecta los silencios del MP3 y encaja cada frase del guion en su tramo. Las frases solo se separan dentro de los silencios; nunca se acelera, se estira ni se reordena nada.
- Subtítulos palabra a palabra: pastilla azul claro en la palabra que suena, palabra clave en azul claro y palabra de matiz en cursiva con serifa. Texto de 70 px.
- Logo pequeño en la esquina, frase de cierre literal («Comenta WEB y te enseñamos gratis cómo quedaría la tuya») y tarjeta final con el logo.
- **Sin música generada en código** (Seve, 15-12-2026). El vídeo lleva solo la voz, a unos -16 LUFS. Si Seve elige una pista, se guarda como `musica.mp3` en la carpeta del vídeo y el motor la pone por debajo de la voz.
- Control automático (`check.py`): duración de 28 a 35 s, nada de texto en el quinto superior ni en el inferior, ninguna pantalla plana o blanca, cierre literal y tarjeta final visible. Genera la hoja de fotogramas.
- Capturas de las webs reales en `assets/webs/`: `escritorio/` (limpias, del 18 de noviembre) y `movil/` (tienen defectos de captura; recortar lo limpio o usar las de escritorio dentro de un portátil).

## Lo que NO fija

Las escenas, la metáfora, el lugar, la composición y el ritmo son de cada vídeo. Las piezas de `core/piezas.js` (fondo de mesa, móvil, portátil, contador de cristal, contador que rueda como un cuentakilómetros, lista que se marca, reloj, reloj grande de dígitos que ruedan, candado de latón que se balancea y se cierra, alfiler e hilo de tablero de corcho, indicador de paletas que caen, placa 3D) son opcionales. Ningún vídeo está obligado a usarlas, y conviene no repetir la pieza protagonista de los últimos vídeos. Cuando un vídeo invente una pieza buena, se añade a `piezas.js`.

## Cómo se hace un vídeo

1. Crear la carpeta `videos/NN-nombre/` (NN = número siguiente del Registro).
2. Escribir `guion.txt`:

   ```
   duracion: 32
   voz: voz.mp3
   1 | Tu cliente quería [reservar].
   1 | Y no encontró *cómo*.
   2 +0.4 | Abrió tu web / desde el móvil.
   ...
   6 | Comenta [WEB],
   6 | y te enseñamos *gratis* / cómo quedaría la tuya.
   ```

   - Una fila por frase, tal como suena entre dos silencios de la voz. El número es la línea del guion (una idea). Varias filas pueden tener el mismo número.
   - `+0.4` añade aire antes de esa frase (en segundos). El resto del aire lo reparte el motor hasta llegar a `duracion`.
   - `|` abre una pantalla nueva de subtítulos, `/` parte la línea, `[palabra]` va en pastilla y `*palabra*` en cursiva.
   - La última línea es siempre el cierre, dicho entero.
   - Si el número de filas no coincide con los silencios reales, el motor encaja cada corte en el silencio más cercano; ninguna frase se corta por la mitad.
3. Poner la voz como `voz.mp3` (o la ruta que diga `voz:`). Sin voz, el motor usa tiempos sintéticos y avisa.
4. Escribir `escenas.js` (y `escenas.css` si hace falta). Copiar el esqueleto de `videos/00-plantilla/escenas.js`:
   - Anclas: `L(n)` es la línea n con su `start` y `end`; `W(n,'palabra')` es una palabra con su `start` y `end`. Todo movimiento cuelga de la voz.
   - `Reel.scene({name, z, build(root){...}, update(t){...}})` por cada capa o escena.
   - `Reel.section(t0, t1, 'tension'|'pulso'|'calma'|'claro')` para la música, y `Reel.hit(t, 'hit'|'whoosh'|'whoosh_rev'|'click'|'tick'|'thud'|'rise'|'pluck'|'knock')` para los golpes.
   - Todo texto que pongan las escenas lleva la clase `txt`, para que el control de zonas seguras lo vea.
   - Ayudas: `seg`, `mv`, `inout`, `E.expo`, `E.io`, `el`, `css`, `fmt` (coma decimal), `ASSET('webs/...')`, `rng(semilla)`.
5. Borrador y revisión:

   ```
   python3 motor/build.py videos/NN-nombre borrador
   python3 motor/render.py videos/NN-nombre stills /tmp/f 1,3,8,15,22,30   # fotogramas sueltos
   ```

   Mirar `out/hoja.jpg` y los fotogramas. Una sola ronda de correcciones.
6. Render final: `python3 motor/build.py videos/NN-nombre final` → `out/reel.mp4`. Si el control da algún error, el código de salida es 1 y no se envía.
7. Subir al repositorio la carpeta del vídeo (sin `work/`) y el MP4 final en `reels/AAAA-MM-DD-nombre.mp4`.

## Escenas 3D de verdad (desde el vídeo 20)

Blender se instala como módulo de Python (`pip install bpy`, Python 3.13) y calcula la luz con Cycles en la CPU. El ejemplo completo está en `videos/20-bono-regalo/3d/`:

- `texturas.py`: dibuja en HTML las texturas (tarjetas, carteles, pantallas del móvil fotograma a fotograma).
- `escena.py`: un solo decorado y una función `paso(t)` que coloca todo según las palabras de la voz (`Wd(línea, 'palabra')`). Trae piezas para reutilizar: sobre con solapa, cinta, lazo, puerta de cristal con cartel, móvil, taza, billete, tela simulada y luces desenfocadas.
- `Piezas.Placa` (en `piezas.js`) pone esos fotogramas como fondo; los subtítulos y el cierre los sigue poniendo el motor, nítidos, encima.

Tiempos con 2 núcleos: unos 10,6 s por fotograma a 1080×1920 con 6 muestras y limpieza de ruido (unas 2 h y media para 27 s de imagen); la pasada de prueba al 30 % tarda 3 minutos. Las texturas con luces desenfocadas se calculan una vez y se usan como imagen. Con la cámara quieta basta un fotograma de cada 6: la placa los funde.

`silencio: 0.115` en `guion.txt` hace que `timing.py` detecte también las pausas cortas de las comas. Con una fila por cada tramo, los subtítulos van mucho más clavados.

### Luz por estados (desde el vídeo 19)

La forma barata de tener luz 3D de verdad: se calcula la misma imagen una vez por cada estado de luz y la página funde unas con otras siguiendo la voz. Ejemplo en `videos/19-hasta-donde-llegas/3d/`:

- `base19.py`: materiales, casas con tejado nevado (`Pueblo`, con ventanas y farolas que se encienden), pinos, tubos y textos.
- `bombilla.py`: objeto de vidrio sobre fondo transparente. El color se calcula sobre negro y la silueta aparte; `capas.py` los une en PNG sin ruido en el vidrio. Unos 85 s por estado a 1191×1992.
- `carretera.py`: viaje con cámara, desenfoque de movimiento y frenada. Unos 7,5 s por fotograma al 64 %; en movimiento no se nota que está ampliado. El plano final, quieto, va al 100 %.

El primer subtítulo ya sale puesto en el fotograma 0, para que la miniatura tenga texto.

## Archivos

| Archivo | Qué hace |
|---|---|
| `timing.py` | `guion.txt` + `voz.mp3` → `out/timing.json` |
| `render.py` | monta la página y renderiza fotogramas, vídeo o el informe de cajas de texto |
| `musica.py` | ya no se usa: era la banda sonora en código |
| `build.py` | todo el proceso: tiempos, imagen, música, voz, mezcla, control |
| `check.py` | control automático y hoja de fotogramas |
| `core/engine.js` | tiempos, subtítulos, cierre, tarjeta final, logo |
| `core/piezas.js` | piezas opcionales |
| `core/base.css` | estilos de marca y de las piezas |

Necesita Chrome en `/usr/bin/google-chrome` (o la variable `CHROME`), Playwright para Python, ffmpeg, numpy, scipy y las fuentes Poppins, Lora, Inter y DejaVu Sans Mono.

El código del vídeo de la puerta (`codigo/02-la-puerta/`) se queda como ejemplo de un vídeo completo con escenas muy trabajadas, hecho antes del motor.

## Palabra del cierre y formatos (22-12-2026)

`palabra: PISOS` en `guion.txt` cambia la palabra del cierre en pantalla y en el control (sin ella, WEB). `formato: historia` acepta de 28 a 45 segundos.

# 26 · Si abriera una peluquería canina

- **Publicación:** domingo 20 de diciembre de 2026 · **Estado:** vídeo aprobado (montado por la tarea de producción el 18-12-2026, control sin errores, examen 33/40): `reels/2026-12-20-peluqueria-canina.mp4`, 40 s
- **Formato:** `docs/formato-si-abriera.md` (réplica adaptada de «Si abriera una barbería…», de @interwebdesigns)
- **Problema:** se compite por precio y el cliente vuelve cuando se acuerda · **Solución:** web con antes y después, aviso a las seis semanas y reserva sola
- **E de valor:** enseñar

## Voz (para copiar)

Si abriera una peluquería canina, no bajaría ni un euro. Y tendría lista de espera. Haría tres cosas.

Uno: cada perro que sale guapo, a la web. El antes y el después. No hay mejor anuncio.

Dos: a las seis semanas, un mensaje. «A Coco ya no se le ven los ojos. ¿Le guardo hueco el martes?»

Tres: que reserven en tres toques, a las once de la noche, mientras yo duermo.

El corte dura seis semanas. El cliente, toda la vida del perro.

¿Tienes peluquería canina? Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

## Antes de montar (tarea de producción, 18-12-2026)

- **Punto flojo del anterior (23):** el marcador fijo ocupaba la parte de arriba todo el vídeo, un rótulo de la web quedaba pisado por el subtítulo («Casa Emilio» con «En el primero hay») y había pantallas blancas planas. Del 19 quedaba pendiente repartir mejor los silencios.
- **Lo que arreglo:** ningún texto propio en la franja de los subtítulos (el móvil termina por encima de ellos), el número de cada idea en una chapa pequeña en la esquina en lugar de un marcador fijo, y la voz con menos aire: 40 s en vez de 45 (`duracion: 40` y `silencio: 0.115`), sin huecos de más de un segundo.
- **Mejora nueva:** el objeto del gancho (Coco) cambia de estado según la voz sin volver a calcular el 3D: dos imágenes con transparencia (pelo largo y cortado) que se funden, se cortan con una cuchilla de luz (antes y después) y crecen y se cortan en bucle cada vez más rápido. Y un remate que rima con el gancho: la etiqueta de «12 €» sale volando al principio y al final cuelga una chapa con «WEB».

## Guion gráfico

| Voz | Qué se ve |
|---|---|
| Si abriera una peluquería canina | Coco, un caniche gigante con tanto pelo que no tiene ojos, solo nariz. Estornuda y le vuela el flequillo. Está en `carruseles/motor/perro.py` (perro_largo) |
| no bajaría ni un euro | Una etiqueta «12 €» le cuelga de la oreja. Se la sacude y sale volando |
| lista de espera | Se abre el plano: una fila de perros peludos esperando sentados |
| Haría tres cosas | Un 3 gigante de pelo |
| Uno… antes y después | Giro completo de Coco: entra peludo y sale cortado (perro_guapo). La imagen se encoge hasta ser la foto de la web «Trufa» en un móvil |
| Dos… mensaje | El pelo le crece en tiempo rápido, semana 1 a semana 6, hasta taparle los ojos. Entra el móvil con el mensaje |
| Tres… tres toques | Noche, el peluquero dormido. El móvil se ilumina: tamaño, día, hora. Reservado |
| El corte dura seis semanas… | Coco cachorro, Coco adulto, Coco con canas, siempre con el mismo corte y el mismo collar |
| Comenta WEB | Coco con la palabra WEB en la chapa del collar |

Pantallas ya hechas en `carruseles/motor/pantallas/`: trufa, cita y aviso.

## Montaje (18-12-2026)

- **3D:** `3d/coco.py largo|guapo 100 20 1350` (Blender, Cycles, fondo transparente, `NF=.5`), unos 7,5 minutos cada uno con 2 núcleos. Resultado en `3d/img/`. Todo lo demás se anima con código en `escenas.js`: la mesa de acero va delante del perro y tapa el corte de la imagen.
- **Planos:** etiqueta de 12 € que sale volando (0–3 s) · fila de espera de cinco perros (3,5 s) · un 3 de pelo que vuela a la chapa dorada (5,5 s) · cuchilla de luz: antes y después (9 s) · se encoge dentro de la web «Trufa» con la galería (10–13 s) · fondo azul, el pelo crece «semana 1 a 6» (14,5 s) · mensaje en el móvil con respuesta (16–21 s) · noche, 23:04, tres toques y «Cita reservada» con aviso (22–27 s) · corte en bucle cada vez más rápido y años de 2026 a 2040 (28–31 s) · Coco cortado con la chapa «WEB» (32 s) · cierre.
- **Examen (sobre 5):** gancho 4, objeto 5, movimiento 4, transiciones 4, composición 4, texto 4, mensaje 4, originalidad 4 = 33/40.

## Para Instagram

A Coco ya no se le ven los ojos. Y su dueña no se ha dado cuenta de que han pasado seis semanas. 🐩

Con una web que enseña tus antes y después, deja reservar a cualquier hora y te avisa de a quién le toca, el cliente vuelve sin que tengas que perseguirle ni bajar el precio.

¿Cuál de las tres pondrías primero: las fotos, el aviso o la reserva?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

*Los mensajes, solo a clientes que hayan dado su permiso.

#peluqueriacanina #peluquerocanino #groomer #mascotas #negociolocal

**Tiempos por palabra de la voz:** `palabras.json` (segundos del MP3 original, sin el aire que añade el motor).

# Historias de Instagram

## Norma nueva (Seve, 22 de diciembre de 2026: manda sobre todo lo demás de este archivo)

A Seve no le gustaban: «las historias y los carruseles son lo mismo, tienen que ser diferentes» y «usas demasiado 3D».

- **Solo inmobiliarias.** Se habla de lo que les preocupa: conseguir pisos que vender (captación), propietarios, exclusivas, llamadas y portales. La web es la herramienta, no el tema.
- **Nada de 3D:** ni objetos gigantes ni móviles 3D.
- **La historia y el carrusel del mismo día no comparten tema, foto, colores ni frases.**
- Palabra para responder o comentar: **PISOS**.
- **Las dos palabras (Seve, 22-12-2026): NUEVO y GRATIS.** El cierre es: «NUEVO: te diseñamos GRATIS la página para captar pisos en tu barrio» y «Responde PISOS». Van en mayúsculas o en grande, una vez cada una. Manda sobre cualquier otro cierre. Lo gratis es el **diseño de esa página para verla**, nunca la web entera: que no se entienda otra cosa.
- **La historia de la oferta no es un recuadro azul plano (Seve, 22-12-2026):** siempre con algo que mirar en el centro. Diseños de partida en `motor/opciones.py`: la página en el móvil, el papel de la calle, el edificio al anochecer y el mapa del barrio. **A Seve le gustan sobre todo la página en el móvil y el papel de la calle:** son las dos principales; las otras, de vez en cuando. Nunca el mismo que en el carrusel de ese día. El móvil plano con la página sí vale.
- **Sin descuentos:** el −20 % deja de anunciarse. Las ofertas especiales, con sus fechas, están en `docs/ofertas.md`.
- Referencias miradas en Instagram el 22 de diciembre: `docs/referencias-inmobiliarias.md`.
- **La historia parece hecha con el móvil:** una foto realista de la calle, un portal, una cocina o una oficina, con una o dos frases cortas en etiqueta blanca, como las que pone cualquiera en Instagram. Una o dos fotos, no tres.
- Solo la última lleva el recuadro azul con el logo, «Hacemos webs para inmobiliarias» y «Responde PISOS».
- Modelo: `2026-12-23-el-balcon/`. Se monta con `motor/foto.py` (ejemplo en `motor/2026-12-23.py`). Las fotos están en `fotos/`; las genera el chat jefe con ElevenLabs. **Si no queda ninguna sin usar,** se hace una captura inventada (una nota del móvil, un chat entre dos agentes, un anuncio de «se vende»), nunca 3D.
- No se presenta una foto de IA como un cliente, un piso o un caso real.

Decidido por Seve el 16 de diciembre de 2026: una idea distinta cada día, de una a tres fotos sencillas pero brutales, sin encuestas. **Se publican solas, sin su aprobación.** El objetivo es conseguir leads.

- **Ideas:** `ideas.md`, con fecha.
- **Archivos:** JPEG de 1080x1920 en `AAAA-MM-DD-nombre/`, numerados en el orden en que salen.
- **Publicación:** la tarea de las 9:50, con Windsor (`instagram_create_story`) y el enlace directo del repositorio. Al terminar apunta los identificadores en `publicadas.md`, para no repetir.

## Descuento vigente

**Ninguno.** El −20 % se retiró el 22 de diciembre de 2026: no se anuncia. Sí hay un regalo de Reyes del 26 de diciembre al 6 de enero: `docs/ofertas.md`.

## Que se vea lo que vendemos (Seve, 17 de diciembre de 2026)

1. **Arriba, en todas las fotos:** logo de Saberium y «Hacemos webs para negocios locales».
2. **Etiqueta de color con el sector:** «¡ATENCIÓN, PELUQUERÍAS!». Solo en la primera foto de la serie.
3. **Foto 1, el problema,** concreto y reconocible. **Foto 2, la web que hacemos,** grande y legible en un móvil. **Foto 3, la oferta,** con lista corta y «Responde WEB».
4. Prueba: alguien que no nos conoce ve solo una de las tres y sabe que hacemos webs. Si no, se rehace.

## Estilo

- Un solo objeto 3D grande que cuente la idea sin leer nada, y un texto corto arriba a la izquierda. Se entiende en dos segundos.
- Colores de la marca: azul noche, azul eléctrico, azul claro y blanco, con luz cálida como contraste. Títulos en Poppins gruesa y la palabra de matiz en Lora cursiva.
- Nada importante en los 250 px de arriba ni en los 340 de abajo, que los tapa Instagram.
- En las series de tres, el mismo objeto y el mismo encuadre cambian de una foto a otra: fallo, solución y oferta.
- Ni clientes, ni reseñas, ni cifras inventadas. No se prometen ventas.

## Cómo se hacen

Desde `historias/motor/`: `pip install bpy --break-system-packages`, `mkdir -p work`, `python3 escena.py p1 34 24` (prueba, unos segundos) y `python3 escena.py p1 100 56` (final, unos 3 minutos). Escenas hechas: p1, p2 y p3 (la puerta), nav y desc. Cada idea nueva añade su escena a `escena.py` y sus textos a `textos.py`. Desde el 18 de diciembre las escenas con móvil se hacen en `carruseles/motor/` (`esmalte.py`, `lupa.py`, `llave.py`, `tornillo.py`) y los textos en `historias/motor/textos-AAAA-MM-DD.py`. `lupa.py` (m1, m2, m3) trae una lupa de latón cuya lente enseña una imagen ampliada de verdad (`zoom=`). `python3 textos.py 100 ESCENA` pone los textos.

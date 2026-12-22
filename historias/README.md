# Historias de Instagram

Decidido por Seve el 16 de diciembre de 2026: una idea distinta cada día, de una a tres fotos sencillas pero brutales, sin encuestas. **Se publican solas, sin su aprobación.** El objetivo es conseguir leads.

- **Ideas:** `ideas.md`, con fecha.
- **Archivos:** JPEG de 1080x1920 en `AAAA-MM-DD-nombre/`, numerados en el orden en que salen.
- **Publicación:** la tarea de las 9:50, con Windsor (`instagram_create_story`) y el enlace directo del repositorio. Al terminar apunta los identificadores en `publicadas.md`, para no repetir.

## Descuento vigente

**−20 % en cualquier web nueva encargada hasta el 31 de diciembre de 2026, incluido.** Lo eligió Claude por encargo de Seve. Después de esa fecha no se publica ningún descuento hasta que Seve diga otro. Es la única excepción a la norma de no dar precios.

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

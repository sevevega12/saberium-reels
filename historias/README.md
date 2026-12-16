# Historias de Instagram

Formato pedido por Seve el 16 de diciembre de 2026: fotos sencillas pero brutales, de una a tres al día, con una idea distinta cada día. Sin encuestas. Tipos: serie de tres (fallo, solución, oferta), Navidad o fecha señalada, y descuento.

**Estado: muestra pendiente de que Seve la apruebe. Nada se publica todavía.** Ningún descuento se publica sin que Seve diga el porcentaje, la fecha y las condiciones.

- Un solo objeto 3D grande y un texto corto arriba. Nada importante en los 250 px de arriba ni en los 340 de abajo, que los tapa Instagram.
- JPEG de 1080x1920 en `AAAA-MM-DD-nombre/`, numerados en orden. Windsor las publica con `instagram_create_story` y el enlace directo del repositorio.

Cómo se hacen, desde `historias/motor/`: `pip install bpy`, `mkdir -p work`, `python3 escena.py p1 34 24` (prueba, unos segundos) y `python3 escena.py p1 100 56` (final, unos 3 minutos). Escenas: p1, p2 y p3 (la puerta), nav y desc. Después, `python3 textos.py 100` pone los textos.

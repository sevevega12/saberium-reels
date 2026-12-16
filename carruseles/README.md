# Carruseles de Instagram

Decidido por Seve el 16 de diciembre de 2026: martes y jueves, **sin su aprobación**. El objetivo es conseguir leads.

- **Ideas:** `ideas.md`, con fecha. Se turnan las listas útiles y los antes y después de un sector, con webs y negocios inventados.
- **Archivos:** de 5 a 8 JPEG de 1080x1350 en `AAAA-MM-DD-nombre/`, numerados, y `texto.txt` con la descripción y los hashtags, según el modelo del apartado 2 de `docs/instrucciones.md`.
- **Publicación:** la tarea de las 9:50, con Windsor (`instagram_create_carousel_post`, `image_urls` en orden). Al terminar se apunta en `publicados.md`.

## Estilo

- La portada lleva un objeto o un número gigante y una frase que deja con ganas de pasar. Se entiende en miniatura.
- Una idea por lámina: título de dos líneas, una frase corta y un objeto 3D que la explique. Nada de párrafos.
- Fondos que se turnan: azul eléctrico con objeto blanco y casi blanco con objeto azul. Poppins gruesa y Lora cursiva.
- Lo mejor va al final, y la última lámina siempre pide: «Comenta WEB y te enseñamos gratis cómo quedaría la tuya.»
- Nada importante a menos de 80 px del borde. Ni clientes, ni reseñas, ni cifras inventadas. No se prometen ventas.

## Cómo se hacen

Desde `carruseles/motor/`: `pip install bpy --break-system-packages`, `mkdir -p work`, `python3 escena.py lupa 34 20` (prueba, segundos) y `python3 escena.py lupa 100 40` (final, algo más de 1 minuto). Objetos hechos: cover (número), lupa, pin, estrella, precio, mensaje y web. Para uno nuevo basta dibujar su silueta con `shape()`. `python3 textos.py 100` pone los textos en `work/out_*.jpg`.

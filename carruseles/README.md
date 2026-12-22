# Carruseles de Instagram

Decidido por Seve: **uno cada día** (17 de diciembre de 2026; antes, martes y jueves), **sin su aprobación**. El objetivo es conseguir leads.

- **Ideas:** `ideas.md`, con fecha. Se turnan las listas útiles y los antes y después de un sector, con webs y negocios inventados.
- **Archivos:** de 5 a 8 JPEG de 1080x1350 en `AAAA-MM-DD-nombre/`, numerados, y `texto.txt` con la descripción y los hashtags, según el modelo del apartado 2 de `docs/instrucciones.md`.
- **Publicación:** la tarea de las 9:50, con Windsor (`instagram_create_carousel_post`, `image_urls` en orden). Al terminar se apunta en `publicados.md`.

## Que se vea lo que vendemos (17 de diciembre de 2026)

- En todas las láminas, abajo: logo y «Hacemos webs para negocios locales».
- Al menos dos láminas enseñan una web inventada, en un móvil o un portátil, grande y legible.
- La portada nombra un sector. Se habla del negocio del que mira, no de la web.

## Estilo

- La portada lleva un objeto o un número gigante y una frase que deja con ganas de pasar. Se entiende en miniatura.
- Una idea por lámina: título de dos líneas, una frase corta y un objeto 3D que la explique. Nada de párrafos.
- Fondos que se turnan: azul eléctrico con objeto blanco y casi blanco con objeto azul. Poppins gruesa y Lora cursiva.
- Lo mejor va al final, y la última lámina siempre pide: «Comenta WEB y te enseñamos gratis cómo quedaría la tuya.»
- Nada importante a menos de 80 px del borde. Ni clientes, ni reseñas, ni cifras inventadas. No se prometen ventas.

## Cómo se hacen

Desde `carruseles/motor/`: `pip install bpy --break-system-packages`, `mkdir -p work`, `python3 escena.py lupa 34 20` (prueba, segundos) y `python3 escena.py lupa 100 40` (final, algo más de 1 minuto). Objetos hechos: cover (número), lupa, pin, estrella, precio, mensaje y web. `perro.py` hace a Coco, el caniche (perro_largo, perro_guapo, perro_oferta); con `NF=.5` y al 80 % tarda unos 4 minutos. `movil.py NOMBRE PCT MUESTRAS ALTO PANTALLA.png FONDO GX GZ GY PX PZ LENTE` mete cualquier pantalla en un móvil 3D. Las pantallas están en `pantallas/`, en HTML. `llave.py` (21 de diciembre) trae una llave de latón con etiqueta de cartón escrita a mano (`llave(rot,loc,escala,'3º B',giro_etiqueta)`) y admite varios móviles por escena (`python3 llave.py c-albar 100 32 1350`, unos 40 segundos); sus webs de inmobiliaria («Albar», «Portal 7», «Cielo», «Nido» y la plantilla clonada `clon.html?n=Nombre`) se capturan con `pantallas/shot-inmo.py`, y las fotos de casas están en `pantallas/img/`. `tornillo.py` (22 de diciembre) trae un tornillo de acero con rosca de verdad y tuerca (`tornillo(rot,loc,escala,oxido)`, con `oxido=1` sale oxidado) y móviles como `llave.py` (`python3 tornillo.py c-foto 100 40 1350`); las webs de taller («Biela», sus mensajes y la web antigua `taller-mala.html`) se capturan con `pantallas/shot-taller.py`. Para un objeto nuevo basta dibujar su silueta con `shape()`. `python3 textos.py 100` pone los textos en `work/out_*.jpg`. Cada día tiene su `textos-AAAA-MM-DD.py`, que escribe las láminas directamente en su carpeta.

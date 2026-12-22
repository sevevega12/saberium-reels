# Carruseles de Instagram

## Norma nueva (Seve, 22 de diciembre de 2026: manda sobre todo lo demás de este archivo)

A Seve no le gustaban: «las historias y los carruseles son lo mismo, tienen que ser diferentes» y «usas demasiado 3D».

- **Solo inmobiliarias.** Se habla de lo que les preocupa: conseguir pisos que vender (captación), propietarios, exclusivas, llamadas y portales. La web es la herramienta, no el tema.
- **Nada de 3D:** ni objetos gigantes ni móviles 3D.
- **La historia y el carrusel del mismo día no comparten tema, foto, colores ni frases.**
- Palabra para responder o comentar: **PISOS**.
- **Las dos palabras (Seve, 22-12-2026): NUEVO y GRATIS.** El cierre es: «NUEVO: te diseñamos GRATIS la página para captar pisos en tu barrio» y «Comenta PISOS y te la enseñamos». Van en mayúsculas o en grande, una vez cada una. Manda sobre cualquier otro cierre. Lo gratis es el **diseño de esa página para verla**, nunca la web entera: que no se entienda otra cosa.
- **La última lámina enseña la página** (`historias/motor/pagina-movil.png` u otro dibujo) con NUEVO y GRATIS en amarillo. Nada de solo texto blanco sobre azul: a Seve le parece plano.
- **Sin descuentos:** el −20 % deja de anunciarse.
- Referencias miradas en Instagram el 22 de diciembre: `docs/referencias-inmobiliarias.md`.
- **El carrusel enseña algo que se guarda:** una lista, una prueba para hacer ahora en su web, un guion para una llamada, un antes y después. Plano y tipográfico: portada azul con una frase enorme, láminas blancas y trozos de web dibujados en HTML. Sin fotos de móviles.
- Tiene que servirle al agente aunque no nos contrate.
- Modelo: `2026-12-23-el-que-vende/`, con `motor/plano-inmo.py CARPETA` (se cambia la lista `S`). Que no salgan todos con la misma composición: cambia lo que se dibuja en cada uno.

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

# 21 · La luz roja (réplica adaptada)

- **Estado:** publicado el 25-12-2026 (https://www.instagram.com/reel/DhXY-6cuJh9/, id 18065608232800209; en la descripción «campanario» pasó a «castillo», como en el vídeo). Antes: vídeo aprobado (montado por la tarea de producción el 20-12-2026, control sin errores, examen 32/40): `reels/2026-12-25-la-luz-roja.mp4`, 32 s. Se publica el viernes 25 de diciembre.
- **Referencia:** vídeo que pasó Seve el 15-12-2026 (39,9 s, voz en inglés, subtítulo corto abajo). Archivo snapgram 0jmvgpqhr4y3. No se usan sus imágenes, su castillo ni su marca.
- **Estructura de la referencia:** 0–3,5 s la grúa coloca la punta del castillo; 3,5–4 s una flecha roja mide la altura; 4–6,5 s se monta la luz roja; 6,5–9 s cabina de avión y avión que pasa; 9–11 s folleto y pulgar abajo; 11–18 s web antigua con la misma luz roja encima y etiquetas de fallos; 18–21,5 s la web mala en el móvil; 21,5 s barrido de luz que la convierte en la buena; 24–28 s tres tarjetas; 28–33 s precio; 33–37 s «Comment DEMO»; 37–40 s logo.
- **Por qué funciona:** empieza con una curiosidad que no parece un anuncio, y el objeto (la luz roja) vuelve encima de la web.
- **Qué cambia:** campanario de pueblo español; azul de Saberium en lugar de verde. Fuera el precio, el «pagas después» y «más clientes» (apartado 11).
- **Dato:** la norma española de servidumbres aeronáuticas trata como obstáculo lo que supera los 100 m (Decreto 584/1972, BOE-A-1972-426) y AESA tiene guía de iluminación de obstáculos. No está comprobado que la luz sea obligatoria siempre: por eso el guion dice «podrían ponerle».
- **Problema:** la web antigua tapa lo bien que trabaja el negocio · **Solución:** web rápida, clara y pensada para el móvil
- **Gancho:** tensión visual · **Cuerpo:** comparación por metáfora · **E de valor:** entretener
- **Objeto:** luz roja de obstáculo · **Mundo visual:** pueblo con campanario, del día a la noche

## Idea de montaje
Blender (`pip install bpy`, con Cycles; necesita Python 3.13) tarda unos 15 s por fotograma a 720×1280: no da para todo el vídeo. Se sacan capas fijas en alta calidad (cielo, pueblo, torre, grúa, luz encendida y apagada, avión) y la cámara se mueve entre ellas en el motor.
1. Primer fotograma: la grúa baja la punta del campanario, enorme y centrada.
2. Flecha que mide hasta 100 m. La luz roja se enciende y tiñe la piedra. Pasa el avión, anochece.
3. La luz roja aterriza encima de una web antigua inventada.
4. Barrido azul: la misma web, buena, en el móvil. La luz se apaga y queda el brillo azul.

## Para Instagram
Un campanario precioso y una luz roja encima. ¿Dónde miras? 🔴

Con una web antigua pasa igual: da igual lo bien que trabajes, el cliente se queda con la web. Una buena web se ve bien en el móvil, se entiende a la primera y enseña tu trabajo como es.

¿Qué ve tu cliente cuando abre la tuya?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#diseñoweb #paginaweb #negocioslocales #webparanegocios #saberium

## Cambio de Seve (15-12-2026, noche)
El guion nombra el castillo de Disney, como la referencia (el límite de allí son 200 pies, unos 61 m). En imagen va un castillo de cuento inventado, no el de Disney. Sustituye a la idea del campanario. Un cambio de escena 3D por frase.

**Tiempos por palabra de la voz:** `palabras.json` (segundos del MP3 original, sin el aire que añade el motor).

## Antes de montar (tarea de producción, 20-12-2026)

- **Punto flojo del anterior (27):** la uña gigante era un dibujo plano en CSS al lado de un bote en 3D de verdad, el móvil entraba con medio segundo de pantalla casi vacía y las respuestas del final quedaban pequeñas.
- **Lo que arreglo:** todo lo que sale grande es 3D calculado con luz (castillo, baliza y los dos móviles); el móvil entra ya con su web llena y a tamaño grande, y nunca se ve una pantalla vacía.
- **Mejora nueva:** el objeto del gancho cruza de mundo. La misma baliza roja que ilumina de verdad el castillo (luz por estados: castillo apagado y encendido, calculados aparte) aterriza encima del móvil con la web antigua y lo tiñe de rojo; al decir «a tu altura» un barrido azul cambia la web y apaga la baliza. Y un avión con sus luces cruza el cielo cuando la voz lo dice.

## Guion gráfico (montaje)

| Voz | Qué se ve |
|---|---|
| Si el castillo de Disney pasara de sesenta metros | Torre de un castillo de cuento inventado, enorme, al anochecer. Una cinta métrica sube a su lado contando metros hasta «60 m» |
| tendría que llevar una luz roja arriba | La baliza se enciende y la piedra se tiñe de rojo (castillo encendido fundido sobre el apagado) |
| para que no chocaran los aviones | La cámara se abre y un avión con luces que parpadean cruza el cielo por detrás de la torre |
| Y ya nadie miraría el castillo. Solo la luz. | El castillo se apaga y se desatura; solo queda el destello rojo, que crece hasta llenar la pantalla |
| Una web antigua le hace lo mismo a tu negocio | Del rojo sale un móvil con una web antigua inventada y la baliza encima, tiñéndola |
| Tú trabajas bien, pero tu cliente no ve eso. Ve la web. | El castillo, bonito, con la etiqueta «Tu trabajo»; se desenfoca y el móvil de la baliza vuelve delante, grande |
| Nosotros te la hacemos a tu altura: rápida, clara y pensada para el móvil | Barrido azul: la web pasa a ser la de «Marea» (ejemplo inventado), la baliza se apaga; tres etiquetas a la vez que la voz |
| Comenta WEB… | Cierre del motor sobre el castillo de noche, tranquilo |

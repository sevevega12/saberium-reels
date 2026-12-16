# 20 · Bono regalo

- **Publicación:** miércoles 16 de diciembre de 2026 (antes, 7 de diciembre)
- **Estado:** guion aprobado por Seve el 30 de noviembre; vídeo montado el 16 de diciembre (control sin errores, 34 sobre 40)
- **Problema:** La web no permite comprar bonos ni tarjetas regalo: solo se pueden comprar en el local y en horario
- **Solución:** Tienda en la web para bonos regalo: se eligen, se pagan y llegan por correo listos para imprimir o reenviar
- **Gancho:** cómo conseguir x sin y · **Cuerpo:** demostración paso a paso
- **E de valor:** enseñar
- **Metáfora u objeto:** Sobre de regalo vacío en el mostrador
- **Mundo visual:** Mostrador de un centro de estética al cierre, en diciembre: guirnalda de luces cálidas desenfocadas, cinta de tela y papel kraft
- **Pieza protagonista:** Tarjeta regalo que entra en un sobre y se cierra con una cinta
- **Voz (78 palabras):** Cómo vender bonos regalo esta Navidad sin estar detrás del mostrador. Alguien quiere regalar una sesión en tu centro, pero es domingo por la noche, vive en otra ciudad o quiere que sea sorpresa. Si tu web no vende bonos, acaba regalando otra cosa. Con la tienda en tu web, elige el bono, lo paga y le llega por correo, listo para imprimir o reenviar, a cualquier hora. Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

## Gancho en tres capas

- **Voz:** Cómo vender bonos regalo esta Navidad sin estar detrás del mostrador.
- **Texto en pantalla:** Bonos regalo, sin mostrador
- **Imagen del primer fotograma:** Un sobre de regalo de papel kraft, abierto y vacío, sobre el mostrador; una cinta de tela cae despacio a su lado. Al fondo, desenfocadas, las luces del local apagándose. Se entiende parado: un regalo al que le falta lo de dentro.

Ganchos alternativos (por si Seve prefiere otro):
- En mitad de la acción: «Quería regalarte una clienta. Tu web no le dejó.»
- Espectador nombrado: «Si tienes un centro de estética, esta Navidad mira tu web.»
- Problema directo: «Tu web no vende regalos.»

## Qué se arregla del vídeo anterior y qué mejora (16-12-2026)

- **Puntos flojos que arregla:** paneles que pisan texto (14 y 17), subtítulos encima del objeto (08 y 14), tercio de arriba vacío y cierre a oscuras sin el objeto (10, 15 y 18).
- **Mejora nueva:** es el primer vídeo hecho entero en 3D de verdad (Blender con luz calculada): papel kraft con fibra, satén, mostrador de nogal que refleja, una tela simulada con física, cámara que sale por la puerta del local y vuelve a entrar, y guirnalda desenfocada que llena la parte de arriba. El regalo sigue en pantalla hasta el último fotograma.

## Guion gráfico montado

| Voz | Qué se ve | Cómo enlaza |
|---|---|---|
| Cómo vender bonos regalo esta Navidad | El bono asoma del sobre kraft y una cinta de satén cae sobre el mostrador | Ya está pasando en el fotograma 0 |
| sin estar detrás del mostrador | Se apagan las luces, el bono se esconde y la cámara sale por la puerta, que se cierra con el cartel «CERRADO» balanceándose | Un solo movimiento de cámara |
| Alguien quiere regalar una sesión en tu centro | Pasa un coche e ilumina el escaparate; el bono vuelve a asomar detrás del cristal | Sigue la misma toma |
| pero es domingo por la noche | Cae la placa «Domingo, 22:04» y el sobre se cierra | Golpe en «domingo» |
| vive en otra ciudad | Entra un billete de tren Valencia → Bilbao | El billete barre el encuadre y esconde el cambio de escena |
| o quiere que sea sorpresa | Una tela azul cae sobre el sobre (simulación) | La tela tapa el cambio por la taza |
| Si tu web no vende bonos | Sube un móvil con una web gris: «Solo en el local» | Delante de la tela |
| acaba regalando otra cosa | Tirón de la tela: debajo hay una taza navideña con un lazo barato | El móvil siguiente la tapa |
| Con la tienda en tu web, elige el bono | Tres bonos pasan en el móvil; el elegido sale de la pantalla y se hace real | El bono es el mismo del gancho |
| lo paga | El botón pasa de «Pagar» a «Pagado» | — |
| y le llega por correo | El móvil cae, el sobre sube y el bono entra | El sobre es el mismo del gancho |
| listo para imprimir o reenviar | La cinta lo cruza, se hace el lazo y el regalo da un salto | — |
| a cualquier hora | La cámara vuelve a salir: «CERRADO», domingo, 22:04, y el regalo ya está vendido | Rima con el principio |
| Comenta WEB… | La cámara entra y sube: texto arriba, regalo abajo | El objeto no desaparece |

La tienda del móvil es inventada: ninguna web real de Saberium vende bonos.

## Cómo se vuelve a montar

`pip install bpy` (Python 3.13). Después, desde `3d/`: `python3 texturas.py`, `python3 escena.py fondo`, `python3 escena.py tela`, `./render.sh` (unas 2 h y media con 2 núcleos, se puede cortar y reanudar) y, desde la raíz, `python3 motor/build.py videos/20-bono-regalo final`. Borrador rápido: `python3 escena.py rango 0.3 4 ../work/frb 0 814 3` y `PLACA_BORRADOR=1 python3 motor/build.py videos/20-bono-regalo borrador`. Los fotogramas van en `work/` y no se suben.

## Para Instagram

Domingo, diez de la noche. Alguien quiere regalar una sesión en tu centro y está cerrado. 🎁

Con una tienda de bonos en tu web no hace falta que abras: elige el bono, lo paga desde el móvil y le llega por correo, listo para imprimir o reenviar. También sirve para quien vive en otra ciudad o lo deja para el último momento.

¿Se puede comprar hoy un bono regalo en tu web?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#centrodeestetica #peluqueria #bonoregalo #regalosnavidad #paginaweb

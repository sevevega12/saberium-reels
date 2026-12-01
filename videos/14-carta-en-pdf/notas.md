# 14 · Carta en PDF

- **Publicación:** martes 1 de diciembre de 2026
- **Estado:** guion aprobado por Seve el 30 de noviembre
- **Problema:** El cliente está en casa decidiendo dónde cenar y no consigue ver la carta: es un PDF para imprimir que en el móvil hay que ampliar y arrastrar
- **Solución:** Carta dentro de la web, que se lee en el móvil sin ampliar, plato a plato y con los alérgenos a la vista
- **Gancho:** en mitad de la acción · **Cuerpo:** punto de vista del cliente en el móvil
- **E de valor:** emocionar
- **Metáfora u objeto:** Carta de papel que no cabe en la pantalla del móvil
- **Mundo visual:** Cocina de casa al anochecer: encimera, nevera con imanes, luz cálida de la campana
- **Pieza protagonista:** Móvil en mano con un PDF diminuto que los dedos amplían y arrastran
- **Voz (91 palabras):** Un cliente está en su casa, decidiendo dónde cenar, y no consigue ver tu carta. La busca en tu web y es un PDF para imprimir: letra diminuta y una página que hay que arrastrar de lado a lado. Así que no sabe qué tienes ni cuánto le va a costar, y esa noche ya no cuenta contigo. Una carta dentro de tu web se lee en el móvil sin ampliar, plato a plato, con precios y alérgenos a la vista. Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

## Gancho en tres capas

- **Voz:** Un cliente está en la puerta de tu restaurante, ampliando tu carta con dos dedos.
- **Texto en pantalla:** Tu carta, a dos dedos
- **Imagen del primer fotograma:** Plano muy cerrado de dos dedos separándose sobre la pantalla de un móvil: una carta en PDF diminuta, torcida, que se amplía a trozos. Detrás, desenfocada, la puerta del restaurante con la estufa encendida. Se entiende parado: alguien pelea con una carta.

Ganchos alternativos (por si Seve prefiere otro):
- Mago: «Mira lo que hace tu cliente con tu carta.»
- Espectador nombrado: «Si tienes un restaurante, abre hoy tu carta desde el móvil.»
- Problema directo: «Tu carta no se lee en el móvil. Se amplía.»

## Guion gráfico (idea)

1. **Primer fotograma:** Plano muy cerrado de dos dedos separándose sobre la pantalla de un móvil: una carta en PDF diminuta, torcida, que se amplía a trozos. Detrás, desenfocada, la puerta del restaurante con la estufa encendida. Se entiende parado: alguien pelea con una carta.
2. Gancho: los dedos amplían; el PDF se mueve a saltos y se sale por los lados. Texto «Tu carta, a dos dedos».
3. Problema: la página se arrastra de lado a lado; la letra se pixela al ampliar. Contador de gestos en cristal («ampliar ×4»).
4. Segundo 8 a 9, «Pero»: el dedo se para sobre un plato; donde deberían estar los alérgenos hay un hueco. El plato se tacha suavemente.
5. Solución: el PDF se despliega y se convierte en una página de carta limpia en el mismo móvil (web inventada y genérica, no una real), plato a plato, con iconos de alérgenos que aparecen uno tras otro al hacer scroll con un solo dedo.
6. Cierre: el móvil se aleja y la estufa queda de fondo; tarjeta final.

## Para Instagram

¿Se lee tu carta en el móvil sin ampliar?

#restaurante #hosteleria #cartadigital #alergenos #paginaweb


> Cambio de Seve (30 de noviembre): el cliente no está en la puerta del restaurante, está en su casa y no consigue ver la carta. El guion gráfico de arriba hay que adaptarlo: primer fotograma en casa, móvil en mano, PDF diminuto.

## Guion gráfico definitivo (montaje del 1 de diciembre)

Anclas sacadas de la voz (`out/timing.json`): voz de 27,4 s en 10 tramos, repartida en 33 s. Mundo: cocina de casa a las 21:14, ventana con el último cielo naranja y edificios con luces, campana con luz cálida, nevera con imanes, estante con botes y encimera de madera, todo desenfocado detrás del móvil.

1. **0,0 s · Gancho (`L(1)`).** Primer fotograma: el móvil en mano, muy cerca, con `carta_A4_imprimir.pdf` abierto y dos huellas de luz ya separándose (pellizco). El panel de cristal «GESTOS» ya marca 03. Rebote del zoom y segundo pellizco en «no» (`W(1,'no')`).
2. **5,4 s · «La busca en tu web» (`L(2)`).** El PDF vuelve a verse entero, diminuto. En «web» se ilumina el nombre del archivo; en «imprimir» las marcas de corte de la hoja se encienden en azul y entra el cristal «FORMATO · A4 · para imprimir».
3. **8,6 s · «letra diminuta».** Una lupa sobre la hoja: la letra ampliada sale borrosa.
4. **9,5 s · «arrastrar de lado a lado».** Pellizco y cuatro arrastres a izquierda y derecha (huella de un dedo). El contador sube con cada gesto, sin saltos.
5. **13,3 s · Línea 3.** Zoom fuerte sobre los principales: la letra se pixela; en «cuánto» la hoja se desliza a la columna de precios, cortada. Contador en 12.
6. **16,6 s · «esa noche ya no cuenta contigo».** La cocina se oscurece, el reloj pasa de 21:14 a 21:32 y en «contigo» el móvil se bloquea (pantalla de bloqueo con la hora) y cae un poco.
7. **19,6 s · Solución (`L(4)`).** El móvil se desbloquea, la hoja A4 vuelve y crece hasta convertirse en la carta dentro de la web (inventada y genérica). En «ampliar» el contador rueda hasta 00 «sin ampliar». Los platos entran uno a uno en «plato a plato», los precios se acercan a su valor en «precios» y los iconos de alérgenos aparecen en «alérgenos».
8. **27,0 s · Cierre.** Velo oscuro, «Comenta WEB…» y tarjeta final del motor.

Enlaces por transformación: la hoja A4 del PDF → la carta de la web; el contador de gestos sube con el problema y vuelve a cero con la solución. Sin cortes secos. Sin web real de Saberium: ninguna de las tres es un restaurante, así que la carta es inventada.

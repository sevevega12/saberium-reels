# 16 · Caso abierto

- **Publicación:** jueves 3 de diciembre de 2026
- **Estado:** guion aprobado por Seve el 30 de noviembre; vídeo montado el 3 de diciembre
- **Problema:** El formulario de presupuesto es tan largo y pide tantos datos que el cliente lo abandona a medias
- **Solución:** Formulario corto: nombre, teléfono y qué necesita; el resto se habla después
- **Gancho:** investigador · **Cuerpo:** lista de N cosas con la más importante al final
- **E de valor:** entretener
- **Metáfora u objeto:** El formulario como escena del crimen: tablero de investigación con tres sospechosos
- **Mundo visual:** Despacho de detective de noche: tablero de corcho, hilo rojo, alfileres de cabeza roja, flexo verde y lluvia en la ventana
- **Pieza protagonista:** Tablero de corcho con hilo rojo y tres fichas de sospechosos que se marcan
- **Formato prestado: vídeos de «casos» de true crime y divulgación (caso abierto, sospechosos, el culpable al final, caso cerrado). Solo se toma la estructura.**
- **Voz (81 palabras):** Caso abierto: alguien empezó a pedirte presupuesto y nunca lo envió. Tres sospechosos: doce campos que rellenar, un botón de enviar escondido abajo y, el más importante, le pedías el DNI antes de contarte nada. Nadie da su DNI a un desconocido por una reforma, así que cerró la página a mitad. La solución: un formulario corto, con nombre, teléfono y qué necesita, y el resto lo hablas tú con él. Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

## Gancho en tres capas

- **Voz:** Caso abierto: alguien empezó a pedirte presupuesto y nunca lo envió.
- **Texto en pantalla:** Caso abierto: un presupuesto sin enviar
- **Imagen del primer fotograma:** Tablero de corcho muy de cerca con un hilo rojo tensándose entre alfileres; en el centro, la ficha «CASO 14» con un formulario a medio rellenar sujeto con un alfiler. El flexo se enciende. Se entiende parado: hay un caso sin resolver.

Ganchos alternativos (por si Seve prefiere otro):
- En mitad de la acción: «A las 19:42 empezó a pedirte presupuesto. A las 19:44 lo dejó.»
- Problema directo: «Tu formulario pide más datos que un banco.»
- Contrario: «Más preguntas en tu formulario no te dan mejores clientes.»

## Guion gráfico (idea)

1. **Primer fotograma:** Tablero de corcho muy de cerca con un hilo rojo tensándose entre alfileres; en el centro, la ficha «CASO 14» con un formulario a medio rellenar sujeto con un alfiler. El flexo se enciende. Se entiende parado: hay un caso sin resolver.
2. Gancho: el hilo rojo se tensa; sello de máquina de escribir «CASO ABIERTO» sobre la ficha del formulario a medias.
3. Problema: tres fichas de sospechosos entran una a una en el tablero, cada una con su número dentro de la escena (nunca contador fijo): 1, la columna de doce campos; 2, el botón de enviar perdido al fondo; 3, el más importante, el campo «DNI», que se queda en el centro.
4. Segundo 9, «el más importante»: el hilo rojo une las tres fichas con la del DNI; zoom lento.
5. Consecuencia: el formulario a medias se arruga y cae del tablero.
6. Solución: sobre la mesa del detective aparece una ficha nueva, limpia, con solo tres casillas (nombre, teléfono, qué necesita) que se rellenan; sello «CASO CERRADO». Todo genérico, sin datos reales.
7. Cierre: el flexo se apaga sobre el tablero; tarjeta final.

## Para Instagram

¿Cuántas casillas tiene tu formulario de presupuesto?

#reformas #negociolocal #presupuesto #paginaweb #autonomos

## Guion gráfico definitivo (montaje, 3 de diciembre)

Voz de 30,2 s ajustada a 34 s (10 tramos de voz, una fila por tramo). «Tres sospechosos» se dice despacio y el motor lo pega al tramo siguiente: `escenas.js` recoloca las palabras de la línea 2 desde el silencio real (7,31–7,66 s de la voz). Un solo sistema: el tablero de corcho del despacho de noche, con la cámara moviéndose por él sin cortes. Primer plano: flexo verde desenfocado arriba a la izquierda; fondo: luz de persiana azulada y lluvia. Rojo = el problema (hilo, sellos, rotulador); azul = la solución (botón, hilo, sello, chincheta).

1. **0 s, `W(1,'Caso')`:** el flexo parpadea y se enciende sobre la ficha «SOLICITUD DE PRESUPUESTO · paso 1 de 3» clavada con un alfiler rojo: «Marta R.» escrito, el resto en blanco y un cursor. **`W(1,'abierto')`:** sello rojo «CASO ABIERTO».
2. **`W(1,'alguien')`:** el teléfono se teclea «612 48» y se para. **`W(1,'envió')`:** una tira de máquina se escribe debajo: «ÚLTIMO CAMBIO 19:44 · SIN ENVIAR».
3. **`W(2,'Tres')`:** la cámara se aleja: el tablero entero; entran tres fichas de sospechosos, una a una.
4. **`W(2,'doce')`:** zoom a la ficha nº 1: doce casillas y un número rojo que sube de 0 a 12; hilo rojo desde la ficha del caso.
5. **`W(2,'botón')`:** paso a la ficha nº 2: una página que baja hasta un botón «Enviar» diminuto al fondo; círculo de rotulador rojo en «abajo».
6. **`W(2,'y,')`:** vuelta al tablero; un hilo une las fichas 1 y 2 y otro baja a la nº 3 en «importante».
7. **`W(2,'le')`:** zoom a la nº 3, «EL PRINCIPAL»: campo «DNI / NIE *», «Obligatorio para continuar», «Paso 1 · antes de saber nada de ti»; círculo rojo en «DNI».
8. **`W(3,'Nadie')`:** alguien teclea «482» en el campo y lo borra en «desconocido»; el hilo rojo se tensa y vibra en «reforma».
9. **`W(3,'así')`:** la cámara vuelve a la ficha del caso; en «cerró» se suelta del alfiler, gira y cae fuera del tablero; queda un trozo de papel roto bajo el alfiler y los hilos rojos se apagan.
10. **`W(4,'La')`:** sube una ficha nueva al mismo alfiler: «PIDE PRESUPUESTO · Tres datos y listo» y botón azul «Enviar». Se rellenan en su palabra: «Marta», «612 384 207», «Reformar el baño».
11. **`W(4,'resto')`:** el botón se pulsa; la cámara se aleja un poco: las fichas de sospechosos se apagan, aparece clavada una foto de una web real de Saberium (thebarberkingdom.com) y en «hablas» una nota amarilla, «Llamar a Marta · mañana, 10:00», unida con hilo azul. **`W(4,'él')`:** sello azul «CASO CERRADO».
12. **Cierre:** el tablero se oscurece bajo la frase de cierre y la tarjeta final del motor.

El texto del tablero se apaga antes de llegar al quinto superior o inferior y a los bordes (escena «zonas»), para que la cámara pueda moverse libre sin poner texto bajo la interfaz de Instagram.

# 12 · A las once de la noche

- **Publicación:** domingo 29 de noviembre de 2026
- **Estado:** guion aprobado por Seve el 24 de noviembre (sin revisión); vídeo montado el 29 de noviembre, control sin errores: vídeo aprobado
- **Problema:** Te escriben fuera de horario y nadie contesta hasta el día siguiente
- **Solución:** Asistente automático en la web que responde al momento: horarios, huecos y cómo reservar
- **Gancho:** en mitad de la acción · **Cuerpo:** tipografía en movimiento
- **E de valor:** emocionar
- **Metáfora u objeto:** Reloj que avanza de las 23:00 a las 10:00 sobre una pregunta sin respuesta
- **Mundo visual:** Local cerrado de noche visto desde dentro, cartel luminoso apagado
- **Pieza protagonista:** Reloj grande de dígitos y una pregunta en letras enormes

## Guion gráfico (idea)

1. **Primer fotograma:** «23:00» enorme y debajo la pregunta «¿Tienes hueco mañana?» ya escrita, con el cursor parpadeando. Sin interfaz de ninguna aplicación real.
2. «Tú dormías»: el reloj corre de 23:00 a 10:00; la pregunta se queda sola, cada hora más pequeña y más tenue (nunca por debajo de lo legible).
3. Segundo 9: la pregunta se tacha sola; «de noche» se queda como palabra enorme.
4. Solución: el reloj vuelve a 23:00 y la respuesta aparece al instante, en tres líneas: horarios, huecos, reservar.
5. Cierre: los dígitos del reloj se recomponen en «WEB».

## Para Instagram

¿Quién contesta en tu negocio a las once de la noche?

#negociolocal #atencionalcliente #pymes #paginaweb

## Guion gráfico definitivo (montaje del 29 de noviembre)

Anclas sacadas de la voz (`out/timing.json`). Voz de 23,2 s repartida en 32,1 s. Mundo: el escaparate de un local cerrado visto desde dentro, con los edificios de enfrente, una farola y coches que pasan; el rótulo de neón «abierto» cuelga apagado en el cristal.

1. **0,0 s · Gancho (`L(1)`).** Primer fotograma: reloj grande de dígitos en 22:59 y, debajo, un panel de cristal «MENSAJE NUEVO · 23:00» con «¿Tienes hue|» escribiéndose. El reloj rueda a 23:00 en `W(1,'once')`; la pregunta termina en `W(1,'hueco')` y pasa a «ENTREGADO · SIN RESPUESTA».
2. **5,2 s · «Tú dormías» (`W(2,'dormías')`).** El reloj corre de 23:00 a 10:00 (minutos con desenfoque de movimiento) y se asienta en `W(2,'diez')`. Las ventanas de enfrente se apagan, el cielo pasa de noche a mañana. La pregunta se queda quieta, más pequeña y más tenue; su estado cuenta «SIN RESPUESTA · 0 H … 11 H».
3. **8,2 s · Las diez.** El neón «abierto» parpadea y se enciende en azul claro: el local abre, tarde.
4. **11,1 s · «resuelto» (`W(3,'resuelto')`).** La pregunta se tacha sola; estado «YA NO HACE FALTA».
5. **12,8 s · «porque quien pregunta de noche» (`W(3,'porque')`).** La pregunta baja y se va; el reloj rebobina de 10:00 a 23:00, vuelve la noche y se apaga el neón. «de noche» entra en letras enormes (Lora cursiva) en `W(3,'noche')` y se subraya en el segundo «noche».
6. **17,9 s · Solución (`L(4)`).** «de noche» se retira, el reloj se encoge y vuela a la cabecera del panel como su hora (23:00). Baja un portátil con la web real de The Barber Kingdom y sube el panel «ASISTENTE DE TU WEB»: la pregunta, y la respuesta al instante en `W(4,'contesta')`. Entran «HORARIO» (`horarios`), tres huecos (`huecos`) y el botón «Reservar a las 10:30» (`reservar`), que se pulsa.
7. **24,3 s · «durmiendo».** La hora del panel pasa a 23:01: ya está contestado y sigue siendo de noche.
8. **26,2 s · Cierre.** Velo oscuro, «Comenta WEB…» y tarjeta final del motor.

Enlaces por transformación: 22:59 → 23:00; reloj que corre → luz de la mañana y neón; reloj que rebobina → vuelve la noche; reloj → hora del panel. Sin cortes secos.

Pieza nueva añadida al motor: `Piezas.RelojGrande` (reloj hh:mm de dígitos que ruedan, con desenfoque cuando corre).

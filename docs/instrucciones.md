# Saberium · Instrucciones del bucle de vídeos

Última actualización: 15 de diciembre de 2026 (sin música generada por Claude y qué se automatiza, al principio del apartado 2; descripciones más largas con modelo aprobado; los vídeos con canción de Instagram los sube Seve desde la app; antes, 14 de diciembre: se aceptan vídeos cortos de 6 a 10 segundos; los clips del gancho pueden salir de bancos de vídeo con licencia libre como Pexels; los análisis de vídeos de referencia van en `claude/analisis-videos-referencia.md`; antes, 11 de diciembre: el proyecto pasa a la cuenta nueva, al proyecto «Saberium»; la voz la hace siempre Seve y se quita el conector de ElevenLabs; se va a probar Metricool en lugar de Windsor; antes, 1 de diciembre: los vídeos se publican sin aprobación de Seve si el control no da errores; antes, 19 de noviembre: añadido lo aprendido del vídeo de estrategias de Robert McKeaveney: pregunta y respuesta, las 3 E, línea base, formatos prestados y republicar ganadores). Recoge todo lo decidido del 16 al 19 de noviembre, incluido el plan de automatización. Quien retome este trabajo, persona o tarea programada, debe leer este documento entero antes de hacer nada.

Hay dos copias idénticas: `claude/saberium-instrucciones.md` en el proyecto «Saberium» y `docs/instrucciones.md` en el repositorio `sevevega12/saberium-reels`. Las tareas programadas leen la del repositorio. Si se cambia una, se cambia la otra en el mismo momento.

## 1. Objetivo

Comprobar si, publicando un reel al día durante un mes, el contenido orgánico de Instagram consigue al menos una conversación real con el dueño de un negocio interesado en una web. Se mide en mensajes y comentarios, no en visitas.

Saberium es un estudio de diseño y desarrollo web (saberium.com). Trabaja la web, el SEO y el GEO (que el negocio salga en las respuestas de inteligencias artificiales como ChatGPT). Los cambios en la web se los hace Saberium al cliente gratis; no se le da un sistema para que la cambie él. Ningún guion puede prometer lo contrario. Cuenta de Instagram: @saberium.studio. Público: dueños adultos de negocios locales de toda España. Idioma: solo español de España.

## 2. Decisiones cerradas

- **Decisión del 22 de diciembre de 2026 (manda sobre lo anterior):** la **tarea de producción genera las voces** con el conector de ElevenLabs, que Seve deja conectado un mes (**hasta el 22 de enero de 2027 incluido**). Solo de guiones ya aprobados y que no tengan voz. Los pasos están en el apartado 4, «Voz». Pasada esa fecha, o si el conector no está, la fila va a «falta voz» y se avisa a Seve.
- **Decisiones del 22 de diciembre de 2026 (mandan sobre todo lo anterior):**
  - **Historias y carruseles: solo inmobiliarias, sin 3D y distintos entre sí.** Normas en `historias/README.md` y `carruseles/README.md`; referencias en `docs/referencias-inmobiliarias.md`.
  - **NUEVO y GRATIS** en todas las publicaciones: «NUEVO: te diseñamos GRATIS la página para captar pisos en tu barrio». En los vídeos, en la descripción y, si cabe, en el último plano. El camino del contacto está en `docs/leads.md`.
  - **Prueba de formatos hasta el 17 de enero:** `docs/prueba-formatos.md`. Quien escribe guiones la lee, elige los formatos que tocan y rellena la tabla de resultados. Un vídeo al día como mucho.
  - **Seve ya no aprueba guiones** (22-12-2026, «no me hagas aprobar guiones»). Quien los escribe los critica, los mejora y los deja en «guion aprobado · sin revisión». Cambia lo que digan otros apartados sobre su aprobación. Lo que se busca: visitas y seguidores.
  - **Todo es solo para inmobiliarias, también los vídeos** (confirmado por Seve). La oferta son cuatro cosas y nada más (leads, diseño conectado al CRM, WhatsApp automatizado, SEO y GEO): `docs/oferta.md`.
  - **Cierre nuevo:** «Comenta PISOS, y te enseñamos gratis cómo quedaría la tuya». Sustituye a «Comenta WEB» en voz, pantalla y descripción de los vídeos nuevos.
  - **Vídeos para que un agente se los mande a otro:** escenas del oficio, con humor o verdad, y la web al final. Dibujo plano. Los vídeos 28 a 32 quedan aplazados.
  - La regla de no repetir problema y sector se relaja: el sector siempre es el mismo; cambian la escena, el objeto y el gancho.
- **Decisiones del 17 de diciembre de 2026 (mandan sobre todo lo anterior):**
  - **Formato principal de los vídeos automáticos: «Si abriera…»** (`docs/formato-si-abriera.md`), sacado del perfil @interwebdesigns (`docs/perfil-interweb.md`). Se habla del negocio del que mira, no de la web. Duran de 38 a 48 segundos, con `formato: si-abriera` en `guion.txt`.
  - **Carrusel cada día** e historias cada día, sin aprobación de Seve.
  - **En cada historia y en cada lámina se tiene que ver que hacemos webs:** logo, «Hacemos webs para negocios locales» y una web en pantalla.
  - **Enseñar resultados:** un día sí y otro no, el carrusel enseña webs terminadas o un antes y después.
- **Decisiones del 16 de diciembre de 2026 (mandan sobre lo anterior):**
  - **El objetivo son los leads:** que el dueño de un negocio escriba. El precio da igual.
  - **Historias cada día, sin aprobación de Seve:** de una a tres fotos sencillas pero brutales, una idea distinta cada día. Todo está en `historias/README.md`.
  - **Carruseles los martes y jueves, sin aprobación de Seve.** Todo está en `carruseles/README.md`.
  - **Descuento:** ninguno. El −20 % se retiró el 22 de diciembre de 2026.
  - **Unos vídeos en 3D y otros no.** Sencillos, pero emocionantes. Ninguno pasa de 90 minutos de montaje.
- **Decisiones del 15 de diciembre de 2026 (mandan sobre lo que diga cualquier otro apartado):**
  - **Ninguna música generada por Claude.** A Seve no le gusta. Los vídeos automáticos llevan solo la voz de Seve; el motor ya no pone música, salvo que Seve deje una pista suya en `musica.mp3`.
  - **«100 % automatizado» = se publica sin ayuda de Seve, salvo la voz.** Claude escribe el guion, Seve lo aprueba, Claude genera la voz (desde el 17 de diciembre), monta y publica con Windsor. Son los vídeos hechos con código, con motion graphics de mucho nivel.
  - **Los demás los sube Seve:** los que llevan canción de Instagram y los grabados deslizando por webs con la mano. No entran en las tareas programadas.
  - **Metricool, solo para métricas.**
  - **Réplicas:** se parte de un vídeo que haya funcionado (encontrado por Claude o pasado por Seve) y se cambia un poco, como C02. Se pueden usar clips del vídeo de referencia si Seve lo pide (cambiado por Seve el 15 de diciembre por la noche; antes estaba prohibido).
- **Ritmo:** un vídeo al día. Nunca más de uno.
- **Duración: de 28 a 35 segundos.** La voz tiene de 70 a 85 palabras contando la frase de cierre. Cinco frases como máximo: gancho, problema, consecuencia, solución y cierre. Lo que puede contar la imagen no lo dice la voz.
- **Excepción: vídeos cortos de 6 a 10 segundos** (Seve, 14 de diciembre de 2026). Sin voz, con música y texto en pantalla: un clip «a punto de» que se corta y tarjetas de texto al ritmo (R05 y R06), o palabras sueltas al ritmo (R08). Las referencias están en `claude/analisis-videos-referencia.md`. Siguen las reglas de Saberium (apartado 11) y la frase de cierre.
- **Los vídeos se publican sin que Seve los apruebe** (decidido por Seve el 1 de diciembre de 2026). Seve aprueba los guiones de la semana; cada vídeo montado pasa solo a «vídeo aprobado» si el control automático no da errores y se publica en su fecha a las 9:50. Se le sigue enviando por si quiere pararlo.
- **Voz:** de mujer, «Sofia - Natural Conversations» de ElevenLabs, el guion entero en un solo MP3. Hace falta un plan de pago (Starter o superior): el gratuito no tiene licencia comercial. Las voces de Higgsfield quedaron descartadas porque sonaban a traducción. Nadie sale en cámara. No se imita la voz de ninguna persona real.
- **Cierre:** «Comenta WEB y te enseñamos gratis cómo quedaría la tuya». Siempre la misma frase, literal, dicha y escrita.
- **Tono:** adulto y serio. Nada infantil: sin objetos con cara, sin colores ni rayos de cómic. Los fondos nunca están vacíos; tienen profundidad.
- **Modelos:** Fable 5.2 escribe los guiones. Opus 5.5 monta los vídeos.
- **Una sola capa:** la sesión que monta el vídeo lo hace ella misma, sin lanzar ni vigilar agentes.
- **Repaso con examen (15 de diciembre de 2026):** un borrador en baja resolución, hasta tres rondas de corrección con `docs/calidad.md` y el render final.
- **Repositorio público** `sevevega12/saberium-reels`: motor, código, voces y vídeos. Seve lo decidió sabiendo que cualquiera puede verlo.
- **Publica Claude** con de 3 a 5 hashtags concretos. **Descripción (Seve, 15 de diciembre de 2026): más larga que una sola pregunta.** Modelo aprobado: una primera línea que engancha con el vídeo (puede llevar un emoji), dos o tres frases que explican qué gana el dueño con una buena web, una pregunta al lector, la frase de cierre «Comenta WEB y te enseñamos gratis cómo quedaría la tuya» y los hashtags. Ejemplo (C02):

  > Ni es mi empresa ni es mi local. Pero la web sí la hice yo. 💻
  >
  > Una buena web hace que el cliente confíe en ti antes de llamarte: se ve bien en el móvil, se entiende a la primera y le deja reservar o escribirte en dos toques.
  >
  > ¿La tuya está a la altura de tu negocio?
  >
  > Comenta WEB y te enseñamos gratis cómo quedaría la tuya.
  >
  > #diseñoweb #paginaweb #negocioslocales #webparanegocios #saberium **Reparto de herramientas (Seve, 11 de diciembre de 2026):** Windsor.ai publica los reels hechos con IA (los del motor, como hasta ahora); Metricool publica los vídeos que no están hechos con IA y llevan música (los humanos, apartado 13) y es la herramienta de los análisis de datos. **Cambio del 15 de diciembre de 2026 (Seve):** los vídeos que llevan una canción conocida de Instagram (cortos, motion y réplicas con música, como C01 y C02) los sube Seve desde la app con la cuenta de Creador, porque la de Empresa no deja usar ese tipo de música y Metricool da error 403 con el catálogo de música. Claude le deja el MP4, la descripción, los hashtags, la canción propuesta y la mejor hora. Metricool queda para estadísticas y para vídeos sin música de Instagram.
- **Los comentarios los responde Seve.** Claude solo los lee y los analiza.
- **Revisión de datos** cada lunes, contra la **línea base** de la cuenta: cada vídeo se compara con la media de los anteriores a la misma edad (por ejemplo, a las 72 horas), no con cifras absolutas. Métrica principal para saber si el vídeo engancha: **tiempo medio de visionado y retención**. Después, envíos y comentarios. El objetivo del mes sigue siendo conversaciones reales.
- Seve no quiere tener que pasar material. Desde el 17 de diciembre tampoco la voz: la genera Claude; desde el 22 de diciembre, en la tarea de producción (ver «Voz» en el apartado 4).
- Se pueden enseñar los proyectos reales: Amperiza, Atlantis Charters y The Barber Kingdom.
- No se depende del ordenador de Seve. Todo vive en la nube, en el proyecto y en el repositorio.
- El reel de prueba del 17 de noviembre se queda en el perfil.

## 3. Regla principal: que ningún vídeo se parezca a otro

- **Cada vídeo cambia el problema, la solución y el concepto,** no solo el gancho.
- **El Registro de vídeos** (`registro.md` en el repositorio) guarda en cada fila el problema, la solución, el tipo de gancho, el tipo de cuerpo, la metáfora u objeto, el lugar o mundo visual, la pieza protagonista y la E de valor (apartado 8).
- **Antes de escribir guiones se comprueba el Registro:** no se repite problema ni metáfora de los últimos 10 vídeos, ni tipo de cuerpo, mundo visual o pieza protagonista de los últimos 3. Si dos guiones de la misma semana se parecen, se cambia uno.
- **Gastados hasta nuevo aviso:** el «se va con el de enfrente» como desenlace, la web lenta como problema principal y la lista de resultados con «Tu negocio» y «El de enfrente».
- **Problemas aún sin usar:** la web no deja reservar o pedir cita; no sale en Google Maps; no da confianza (sin fotos reales ni reseñas); no hay precios ni servicios claros; nadie responde a los mensajes; no explica qué te diferencia; el cliente no encuentra cómo escribir por WhatsApp; no está en su idioma; no sale cuando alguien pregunta a ChatGPT u otra inteligencia artificial; te escriben fuera de horario y nadie contesta; subes cada piso dos veces, a tu programa y a tu web; tu local está impecable y tu web no se le parece; la web la hizo un conocido y nadie le cambia un horario (la solución es que Saberium se lo cambia gratis, nunca un panel para que lo cambie él); las reservas por teléfono se pierden mientras atiendes.
- **Única excepción: republicar un ganador.** Si un vídeo queda claramente por encima de la línea base, se puede rehacer con otro gancho y otra primera escena, manteniendo el resto. Solo con aprobación de Seve, como mucho una vez por vídeo y dejando al menos 10 vídeos entre el original y la nueva versión. En el Registro se marca como «versión de NN».
- **Regla del dolor real (Seve, 30 de noviembre):** cada gancho presenta un problema real de verdad, que le duela a alguien que tiene una empresa y necesita una web, sea para mejorarla o para construirla: clientes, reservas, llamadas o dinero que pierde hoy. Antes de escribir un guion, responder en una frase «¿qué pierde el dueño por esto?»; si la respuesta es un detalle estético o técnico que no le cuesta nada, el guion se descarta.
- **Reglas de guion aprendidas:** la primera frase tiene sujeto claro («Alguien abrió tu web», no «Abrió tu web»). El orden de lo que se cuenta tiene que cuadrar en el tiempo.

## 4. Cómo se trabaja (desde el 15 de diciembre de 2026)

Tres tareas programadas, sin subagentes. Su texto exacto está en `docs/tareas.md`. Se pasan el trabajo por el repositorio: `registro.md`, `docs/calidad.md`, las carpetas `videos/NN-nombre/` y los MP4 de `reels/`. El chat jefe del proyecto las dirige.

**Días:** lunes, miércoles, viernes y domingo se publica un vídeo automático. Martes, jueves y sábado son para los que sube Seve.

1. **Ideas y guiones, los domingos a las 18:20.** Lee las métricas, busca referencias en Instagram desde el ordenador de Seve (solo mirar) y escribe 4 guiones: dos historias y dos réplicas adaptadas.
2. **Producción, cada noche a las 2:10.** Monta el siguiente vídeo con guion aprobado y voz, y le pasa el examen de `docs/calidad.md`. Si lo supera y el control no da errores, queda en «vídeo aprobado».
3. **Publicación, cada día a las 9:50.** Publica con Windsor el vídeo automático de ese día si está en «vídeo aprobado», y avisa a Seve de los comentarios nuevos.

**Cada vídeo, mejor que el anterior (Seve, 15 de diciembre de 2026):** las normas, el examen y el diario de mejoras están en `docs/calidad.md`.

**Estados del Registro:** guion pendiente → guion aprobado → vídeo pendiente → vídeo aprobado → publicado. También: rechazado, aplazado, falta voz. Desde el 1 de diciembre todo guion aprobado se trata como «guion aprobado · sin revisión»: la tarea de producción lo pasa directamente a «vídeo aprobado» cuando el control automático no da errores (se le sigue enviando por si quiere pararlo antes de las 9:50).

**Cómo aprueba Seve:** lo dice en cualquier chat del proyecto («apruebo los guiones», «apruebo el 05», «el 07 cámbialo así…»). Ese chat cambia el estado en `registro.md` y lo sube al repositorio. Si Seve pide cambios en un guion, el chat edita `guion.txt` y deja el estado en «guion aprobado» cuando Seve lo confirme. Si pide cambios en un vídeo, el chat vuelve a montarlo con el motor.

**Voz:** la genera Claude desde el 17 de diciembre de 2026, a petición de Seve, en el chat jefe y con el conector de ElevenLabs (plan Starter). Solo con el guion ya aprobado: voz «Sofia - Natural Conversations» (`eZxqQzb5CuYo3Kl6EXfZ`), modelo `eleven_multilingual_v2`, una toma, sin tocar los ajustes. Se descarga de `elevenlabsusercontent.com`, se guarda como `videos/NN-nombre/voz.mp3`, se comprueba con `motor/timing.py` y con una transcripción, y Seve la escucha. **Desde el 22 de diciembre de 2026 y hasta el 22 de enero de 2027, la genera la tarea de producción** antes de montar: `creative_generate_speech` (una sola toma), `creative_get_flow_run_status` hasta que termine, descarga con curl y `creative_transcribe_audio` para comprobar que dice lo mismo que el guion. Nunca se genera una voz que ya existe ni se repite una generación sin motivo: cada una gasta créditos (unos 260 por guion). Sin voz no se monta: la fila pasa a «falta voz» y se avisa.

## 5. El motor

Está en `motor/` del repositorio. Las instrucciones completas están en `motor/README.md` y el modelo de vídeo, en `videos/00-plantilla/`. El texto para montar un vídeo está en `docs/produccion.md`.

- **Lo que fija:** render a 1080×1920 y 30 fps; tiempos sacados de la voz real; subtítulos palabra a palabra; logo de esquina; frase de cierre literal y tarjeta final; voz a unos -16 LUFS, sin música generada en código; control automático (de 28 a 35 s, o de 6 a 10 s en el formato corto; nada de texto en zonas tapadas, ninguna pantalla en blanco, cierre completo) y hoja de fotogramas. Capturas de las tres webs reales en `assets/webs/`.
- **Lo que no fija:** las escenas, la metáfora, el lugar, la composición y el ritmo. Las piezas (móvil, portátil, paneles de cristal, contadores, reloj, lista que se marca, fondo de mesa) son opcionales. Cuando un vídeo invente una pieza buena, se añade al motor.
- **Tiempos medidos el 18 de noviembre:** borrador en 1,5 minutos y render final en 2,5 minutos para un vídeo de 32 segundos.
- El código del vídeo de la puerta se guarda en `codigo/02-la-puerta/` como ejemplo de escenas muy trabajadas, hecho antes del motor. Del vídeo del lápiz y las tijeras quedan el MP4 y su prompt (`codigo/01-lapiz-y-tijeras/PROMPT.md`).

## 6. Publicación y herramientas (probado)

- Instagram necesita un enlace público al MP4. Se usa el enlace directo del repositorio: `https://raw.githubusercontent.com/sevevega12/saberium-reels/main/reels/AAAA-MM-DD-nombre.mp4`.
- Conector de Instagram: Windsor.ai for Social Media, cuenta `saberium.studio`. Publica reels (`create_video_post`), historias y carruseles, y lee estadísticas y comentarios. No puede editar el perfil.
- Windsor.ai está en periodo de prueba. Si caduca sin plan de pago, se pierde la publicación y la lectura de estadísticas.
- El entorno de Claude no puede descargar ni enviar archivos de Higgsfield.
- Claude no puede escuchar el audio. Si una voz suena natural lo juzga Seve.
- Investigar otras cuentas de Instagram solo es posible con la extensión de Chrome conectada, y solo para mirar.

## 7. Identidad visual

- Colores: azul noche (#04051C), azul eléctrico (#0A22F1), azul claro para resaltar (#9CC8FF) y blanco.
- Tipografía: letra gruesa de palo seco para el texto (Poppins) y cursiva con serifa para la palabra de matiz (Lora). La palabra clave va en una pastilla azul claro. Etiquetas técnicas en letra de máquina.
- Estilo aprobado: técnico y serio. Mesa de trabajo oscura con cuadrícula, haz de luz, contadores con números y paneles de cristal esmerilado. No es obligatorio en cada vídeo: el mundo visual cambia para no repetirse.
- Logo pequeño en la esquina durante todo el vídeo. **Sin barra de progreso ni contador de pasos (01 / 07).**
- Subtítulos palabra a palabra, grandes y con contraste pleno.
- Logo blanco de Saberium en el cierre, sin lemas inventados.
- El texto nunca va en el quinto superior ni en el quinto inferior de la pantalla.
- Ninguna pantalla de móvil vacía o en blanco más de un segundo. La composición ocupa la zona útil entera.

## 8. Reglas para que un vídeo funcione

- Una sola idea por plano y un hilo que acompaña todo el vídeo.
- El primer fotograma ya muestra algo pasando, con un objeto muy de cerca, y se entiende parado.
- El giro se dice y se ve antes del segundo 3. El gancho tiene tres capas: imagen, voz y texto en pantalla.
- No lo cuentes, enséñalo: números que suben o bajan, objetos que hacen cosas.
- Cosas reales: lugares, horas y nombres concretos, webs de verdad.
- Un solo sistema visual de principio a fin. Las escenas se enlazan por transformación, no por corte. Como mucho un corte seco.
- Algo cambia en pantalla cada 2 a 4 segundos.
- La promesa del gancho se cumple en el vídeo, y el objeto del gancho significa algo en el mensaje.
- **Pregunta y respuesta:** el gancho deja una pregunta abierta en la cabeza del espectador (por qué, cuál, qué pasó) y el vídeo no la responde del todo hasta el remate. Si el gancho no abre ninguna pregunta, se reescribe.
- **Las 3 E del valor:** cada guion declara en `notas.md` qué da sobre todo: **enseñar** (algo útil que el dueño puede comprobar en su web hoy), **emocionar** (reconocerse en una situación) o **entretener** (curiosidad, giro, algo que da gusto ver). Los vídeos 01 y 02 fueron de emocionar; hay que equilibrar con vídeos que enseñen.
- **Si hay lista, lo mejor al final:** se anuncia cuántas cosas son y la más importante se guarda para el último lugar, dicha como tal. La numeración va dentro de cada escena, nunca como contador fijo en pantalla.

## 9. Formatos

Se combina cómo empieza el vídeo con cómo se cuenta.

Ganchos: tensión visual, problema directo, en mitad de la acción, idea contraria, espectador nombrado («si tienes una clínica...»), prueba real (solo si se hace de verdad).

Cuerpos: historia con monigote, tipografía en movimiento, conversación en pantalla, comparación en pantalla partida, lista de señales, antes y después con una web real, fallo típico sin nombrar al negocio, demostración paso a paso, punto de vista del cliente buscando en el móvil, lista de N cosas con la más importante al final (por ejemplo, «5 cosas que mira tu cliente en tu web antes de llamarte»).

**Formatos prestados:** cada semana, al menos un guion toma un formato que ya funciona en otro nicho (curiosidades, divulgación, cocina, finanzas…) y le pone un tema de Saberium. Se copia la estructura, nunca el contenido ni la imagen de nadie, y en `notas.md` se apunta de dónde sale.

Pruebas hechas antes del motor: el lápiz que se dobla y las tijeras gustaron mucho (vídeo 01); la conversación de WhatsApp a las 23:07 es la que menos gustó; «Tu web no es fea» y el monigote con dos puertas gustan. Ganchos pendientes de la idea del socio (tu web refleja el cuidado que pones en tu marca): «Nadie juzga tu web. Te juzgan a ti por ella», «Si cuidas tu local pero no tu web…», «Antes de entrar a un negocio, miro su web», «Mira lo que ve tu cliente antes de entrar». Versión inmobiliaria: «Iba a pedirte una visita. Vio tu web y dudó», «Si tu web está descuidada, ¿cómo cuidarás mi piso?», «Si tienes una inmobiliaria, tu escaparate ya no es el cristal».

## 10. Lo aprendido de las referencias

- @resultaaquee: la primera palabra ya es contenido; descripciones de una sola pregunta corta, sin listas de hashtags; lo que más mueve un vídeo es que se envíe a otra persona. Sus temas interesan a todo el mundo y vender webs a muy poca gente, así que sus cifras no son una meta realista.
- Otras referencias (HappyWeb, LeadQualify, Astrom Level, Lynx Studios): letras enormes, un color por sección, pregunta «¿Qué haces? A o B», listas que se marcan, contador en pantalla.
- Vídeo de estrategias de Robert McKeaveney (19 de noviembre; visto sin audio, así que el último punto queda sin confirmar): persona a cámara, 52 segundos, lista de 9 estrategias con «la más importante» al final y una tarjeta nueva arriba en cada punto, cada 3 a 5 segundos. De ahí salen la línea base y el tiempo medio de visionado (apartado 2), la excepción de republicar ganadores (apartado 3), pregunta y respuesta, las 3 E y la lista con lo mejor al final (apartado 8), los formatos prestados (apartado 9) y los reels de prueba (apartado 12).
- Skills de Vyral (sin comprobar): pedir «comenta tal palabra» puede jugar en contra frente a que el vídeo se envíe; los hashtags apenas dan alcance; si se ve la interfaz de otra aplicación, Instagram puede tratar el vídeo como no original.

## 11. Reglas de Saberium que no se saltan

- No se inventan clientes, reseñas, cifras ni resultados.
- No se prometen ventas ni posiciones en Google.
- No se dan precios.
- No se enseña ni se nombra un negocio real sin su permiso. Para la web «mala» se inventa una genérica.
- No se envían mensajes ni se responde a comentarios de forma automática.
- No se publica más de un vídeo al día.

## 12. Pendientes y riesgos

- **ElevenLabs:** la cuenta de Seve tiene que tener plan de pago (el gratuito no tiene licencia comercial).
- **Metricool:** el 11 de diciembre Seve decidió probar Metricool en lugar de Windsor para publicar y leer estadísticas. Está conectado (marca `saberium.studio`, Instagram, hora de Madrid). Hasta que se pruebe, los apartados que nombran Windsor siguen como estaban. Lo que se sabe: programa reels con un enlace público al MP4 y a una hora concreta; lee estadísticas, pero no el texto de los comentarios; no puede borrar publicaciones (se borran en su web); la música de Instagram desde el conector solo funciona con cuenta de empresa conectada a una página de Facebook, y la cuenta está como creador desde el 1 de diciembre; el plan gratuito permite 20 publicaciones al mes, menos que un reel al día.
- **Prueba del 11 de diciembre:** sin página de Facebook, Metricool programa reels sin problema, pero rechaza la música (el catálogo de Instagram da error 403 porque la cuenta no es de empresa ni tiene página). **Decisión de Seve:** crear la página de Facebook y volver a cuenta de empresa para que la música vaya automática.
- **Facebook:** Yannick quiere publicar también en Facebook. Propuesta: al principio nada propio, solo los mismos vídeos que en Instagram, a la vez y con la misma herramienta que los publica; se mira a las 2 o 3 semanas si compensa hacer publicaciones solo para Facebook. Hace falta una página de Facebook de Saberium, vinculada al Instagram y conectada en Windsor y en Metricool.
- **Reels de prueba (Trial reels):** Instagram deja enseñar un reel solo a quien no te sigue y compartirlo con todos si funciona. Sirve para probar dos ganchos del mismo vídeo sin gastar el cupo de un vídeo al día. Hacen falta al menos 1.000 seguidores. Cuando la cuenta llegue, comprobar si Windsor puede publicarlos y proponérselo a Seve.
- **Capturas de móvil:** las de `assets/webs/movil/` tienen defectos de captura. Las de escritorio están limpias.
- Las tareas programadas no dejan elegir el modelo: corren con el que asigne la plataforma, no necesariamente Fable para los guiones.
- El perfil de Instagram tenía el nombre y el enlace vacíos al comprobarlo el 17 de noviembre.

## 13. Vídeos humanos (segundo formato, desde el 1 de diciembre)

Idea de Seve del 30 de noviembre: los vídeos de IA funcionan, pero cansan; se añade por la tarde un segundo vídeo más humano. Referencias y método en `docs/referencias-videos-humanos.md`.

- Seve graba con el móvil un portátil donde se desliza por webs (unas 10 a 15 tomas: 5 de webs malas y 5 de buenas, que se reutilizan entre vídeos). Sin voz, con texto en pantalla y emojis.
- Formato de la primera prueba: web mala, gesto de «no» con el dedo, chasquido y web buena. Web buena: la plantilla Skyline de Framer (https://skyline-estate.framer.website/), sin decir que es nuestra. Más adelante se usan webs de Saberium.
- La música la elige Seve en la app de Instagram; Claude hace el montaje, los textos y la descripción. Por eso estos vídeos los sube Seve desde el móvil, salvo que Metricool permita poner la música (ver apartado 12).
- Método: buscar en Instagram vídeos de diseño web que hayan funcionado en un nicho (por ejemplo «real estate web design»), entender por qué funcionan, hacer 3 réplicas de cada uno cambiando una sola cosa y revisar cada semana qué funciona.
- **Réplicas muy parecidas, no copias (Seve, 11 de diciembre de 2026):** se reproduce lo más fiel posible la estructura, el ritmo, los cortes, el tipo de texto en pantalla, la descripción y los hashtags del vídeo de referencia, con el mismo audio si se puede. Lo que siempre es nuestro: las webs (de Saberium, o plantillas que no se presentan como nuestras), las grabaciones y la redacción de los textos. Los clips del vídeo de referencia solo se usan si Seve lo pide. En `notas.md` se apunta el enlace del vídeo de referencia.
- **Clips del gancho (Seve, 14 de diciembre de 2026):** el clip corto del principio (un huevo que cae, un balón a punto de chutarse, alguien pintando una pista) puede ser de cualquier tema, aunque no tenga que ver con webs. Se saca de bancos de vídeo con licencia libre para uso comercial (Pexels, Pixabay), de una grabación de Seve o de IA. Se eligen clips sin caras reconocibles. En `notas.md` se apunta el enlace del clip.
- **Análisis de referencias:** cada vídeo de referencia tiene un número fijo (R01, R02…) y su análisis en `claude/analisis-videos-referencia.md`, con el ranking de qué replicar primero y las grabaciones pendientes. En `notas.md` y en el Registro se apunta el número R del que sale cada réplica.
- **Música:** el mismo audio del vídeo de referencia, puesto desde Metricool al programar el reel. Solo funciona si la canción está en el catálogo que Instagram deja usar a otras herramientas (un «audio original» de otra cuenta normalmente no lo está) y si la cuenta es de empresa con página de Facebook conectada. Si no se puede, se elige la más parecida del catálogo y se avisa a Seve.
- **Dos tipos de réplica:** las que se pueden hacer enteras con diseño de IA (las monta la tarea de producción con el motor, sin Seve) y las que necesitan una grabación de Seve (su mano deslizando por una web nuestra en el portátil). Seve pasa esas grabaciones en un chat del proyecto, que las guarda en el repositorio.
- **Investigación desde el ordenador de Seve:** una tarea que usa su Chrome con Instagram abierto busca por nicho los reels con más visitas y apunta de cada uno gancho, desarrollo, texto en pantalla, descripción, hashtags, audio y cifras. Solo mira: no da me gusta, no comenta, no sigue a nadie y va despacio. No puede oír el audio, solo ver la imagen y leer el nombre de la canción. Necesita el ordenador encendido con Chrome y la app de Claude abiertos.
- Primer vídeo (1 de diciembre de 2026): mala → buena, montado y entregado a Seve para que lo subiera él. Pendiente: grabaciones mejores (con luz para que se vea la mano y la pantalla entera en el plano) y, para la versión «solo web buena», un deslizamiento largo y lento de unos 25 segundos.

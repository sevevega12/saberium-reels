# 19 · Hasta dónde llegas

- **Publicación:** viernes 18 de diciembre de 2026 (antes, 6 de diciembre)
- **Estado:** guion aprobado por Seve el 30 de noviembre; vídeo montado el 17 de diciembre (control sin errores, 35 sobre 40)
- **Problema:** La web no dice en qué zonas trabaja el negocio y el cliente de fuera no se atreve a llamar
- **Solución:** Web que dice claro, pueblo a pueblo, hasta dónde llega el negocio
- **Gancho:** en mitad de la acción · **Cuerpo:** historia con monigote
- **E de valor:** entretener
- **Metáfora u objeto:** Una bombilla con un valle nevado dentro y un cartel de entrada a un pueblo sin nombre (la idea aprobada era un hito kilométrico)
- **Mundo visual:** Carretera comarcal al atardecer de invierno, campos, postes de luz y un pueblo con el campanario a lo lejos
- **Pieza protagonista:** Bombilla con los pueblos dentro, que se encienden uno a uno (la idea aprobada era un monigote; se cambió porque la bombilla sola se entiende antes y no repite el vídeo 10)
- **Voz (73 palabras):** Alguien vive a quince minutos de ti y necesita un electricista hoy. Entra en tu web, la recorre entera y no encuentra si trabajas en su pueblo o solo en la ciudad. Y como no quiere hacerte perder el tiempo, ni siquiera te llama para preguntarlo. Una web que dice claro, pueblo a pueblo, hasta dónde llegas, para que te llame sin dudar. Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

## Gancho en tres capas

- **Voz:** Alguien vive a quince minutos de ti y necesita un electricista hoy.
- **Texto en pantalla:** «Alguien vive a quince minutos de ti», ya puesto en el fotograma 0. La pregunta del cliente («¿Llegáis hasta aquí?») se escribe después en el cartel en blanco.
- **Imagen del primer fotograma:** Una bombilla enorme colgada de un cable azul, balanceándose y parpadeando. Dentro, donde iría el vacío, hay un valle nevado con tres pueblos, un campanario y una carretera. Se entiende parado: ahí vive alguien y la luz le falla.

Ganchos alternativos (por si Seve prefiere otro):
- Problema directo: «Tu web no dice hasta dónde llegas.»
- Espectador nombrado: «Si trabajas en varios pueblos, tu web tiene que nombrarlos.»
- Tensión visual: «Quince minutos de ti. Y no sabe si vas.»

## Qué se arregla del vídeo anterior y qué mejora (17-12-2026)

- **Puntos flojos del 20 que arregla:** todo pasaba en el mismo mostrador; aquí hay tres lugares (la bombilla, la carretera y el cartel) con tres luces distintas. El primer tercio va rápido: la luz se va en «hoy» y en dos segundos se recorren más de cien metros de carretera. Lo que va rápido lleva desenfoque de movimiento de verdad, calculado en 3D.
- **Mejora nueva:** una sola idea que se abre y se cierra. Entramos en la bombilla apagada, lo que hay dentro es la web, y al salir la bombilla se enciende. La luz cuenta el problema (se apaga, los faros se van) y la solución (pueblo a pueblo).
- **Método nuevo:** la bombilla se calcula una vez por cada estado de luz y la página mezcla los estados, así el parpadeo y los encendidos son luz real y no cuestan horas de render. Solo la carretera se calcula fotograma a fotograma.

## Guion gráfico montado

| Voz | Qué se ve | Cómo enlaza |
|---|---|---|
| Alguien vive a quince minutos de ti y necesita un electricista | La bombilla se balancea y parpadea cada vez peor | Ya está pasando en el fotograma 0 |
| hoy | Fogonazo y se apaga. El valle se queda a oscuras | La cámara entra por el vidrio hacia la carretera |
| Entra en tu web, la recorre entera | Se encienden unos faros. La web es una carretera: pasan los carteles «Inicio», «Servicios» y «Contacto», con la barra de tunegocio.es | La misma carretera, ahora a ras de suelo |
| y no encuentra si trabajas en su pueblo | Frenazo delante de un cartel de entrada a un pueblo, en blanco | — |
| Y como no quiere hacerte perder el tiempo | En el cartel se escribe «¿Llegáis hasta aquí?» y se borra letra a letra | — |
| ni siquiera te llama | Los faros giran y se van. El cartel se queda a oscuras | Barrido de luz |
| Una web que dice claro | Vuelve la luz, también en las casas: «Valdelumbre. Sí, llegamos» | El mismo cartel |
| pueblo a pueblo, hasta dónde llegas | El cartel se encoge hasta ser la etiqueta del primer pueblo. La ruta se dibuja y se encienden Valdelumbre, Peñalume y Castrofaro | El valle es el de la bombilla |
| para que te llame | La etiqueta se convierte en una llamada: «Valdelumbre te está llamando» | El cartel sigue siendo el mismo |
| sin dudar | La bombilla entera se enciende | Rima con el principio |
| Comenta WEB… | La bombilla sube y alumbra el texto | El objeto no desaparece |

Los nombres de los pueblos son inventados. No se enseña ninguna web real.

## Cómo se vuelve a montar

`pip install bpy` (Python 3.13). Después, desde `3d/`: `./render.sh` (unos 45 minutos con 2 núcleos; se puede cortar y reanudar) . Desde la raíz, `python3 motor/build.py videos/19-hasta-donde-llegas final`. Las imágenes van en `work/` y no se suben.

## Para Instagram

Se le ha ido la luz a quince minutos de tu taller. Entra en tu web y no sabe si llegas hasta su pueblo. 💡

Si tu web dice claro en qué pueblos trabajas, el cliente no tiene que adivinarlo ni llamar para preguntar: ve el suyo, sabe que vas y te llama. Vale para electricistas, fontaneros, reformas y cualquiera que trabaje fuera de su local.

¿Dice la tuya hasta dónde llegas?

Comenta WEB y te enseñamos gratis cómo quedaría la tuya.

#electricista #autonomos #reformas #negociolocal #paginaweb

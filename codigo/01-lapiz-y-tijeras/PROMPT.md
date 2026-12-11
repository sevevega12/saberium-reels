# Prompt 01 · El lápiz y las tijeras (probado, buen resultado)

Estado: usado el 17 de noviembre de 2026 en otro chat, con el MP3 de la voz adjunto. Resultado: `saberium-reel-lapiz.mp4`, 51 segundos, 1080×1920, con voz y música. A Seve le gustó mucho. Este es el prompt exacto que se usó; no se toca. Las mejoras van a la plantilla (`claude/prompt-maestro-reel.md`).

Cómo se usó: pegar el bloque entero en Claude Code o en un chat nuevo del proyecto y adjuntar solo el MP3 de la voz (ElevenLabs, "Sofia - Natural Conversations", 40 segundos).

```
ROLE
You are a senior motion designer and creative director. Work fully autonomously:
plan, build, render, review your own output and iterate. Do not ask me questions;
make the best call and note your decisions at the end.

CONTEXT
Saberium is a web design and development studio in Spain (saberium.com,
Instagram @saberium.studio). It builds custom websites for local businesses:
own design, connection to the tools the business already uses, local SEO and an
automatic WhatsApp assistant. Real projects we are allowed to show: Amperiza
(real estate), Atlantis Charters (bookings) and The Barber Kingdom (branding).

We are testing whether one organic Reel per day can start at least one real
conversation with a business owner. The viewer is an ADULT owner of a local
business in Spain who does not know us, is scrolling with the sound off and
decides in under three seconds. Tone: serious, clear, crafted. Never childish:
no objects with faces, no cartoon colours, no comic speed lines.

If you can read this project's documents, read `claude/saberium-instrucciones.md`
first. It lists what was already tried and rejected, and it overrides this prompt.

FILES YOU NEED
Attached to this chat:
- One MP3: the final voice-over. Female Spanish voice, about 40 seconds, the
  whole script below read in order, with short pauses between phrases.
Public repository: https://github.com/sevevega12/saberium-reels
- assets/logo-blanco.png   Saberium logo, white on transparent, for the end card.
- assets/icono-blanco.png  The mark alone.
Clone the repository to get the logo. If you cannot reach it, set the wordmark
"Saberium" in a bold geometric sans in white and say so in the summary.
No reference videos are attached; the craft level is described below.

GOAL
Create a 45-55 second vertical Reel that communicates EXACTLY ONE idea:

1. Before a customer walks into your business, they look at your website, and
   they judge how you will treat them by how you treat that website.

Hook type: visual tension. Body type: step-by-step demo with real sites.
Viewer's sector: any local business.

VOICE-OVER SCRIPT (Spanish; this is what the attached MP3 says, and the source
for the captions)
1. Fíjate bien en la punta de este lápiz.
2. Ahora que tengo tu atención, te explico por qué tu negocio no está captando
   suficientes clientes.
3. La punta es lo único del lápiz que toca el papel. Y en tu negocio, lo primero
   que toca al cliente ya no es tu puerta. Es tu web.
4. Antes de llamarte, te busca en el móvil. Y si tu web tarda en cargar, es
   igual que otras cien, o lleva años sin tocarse, piensa que así le vas a
   tratar a él.
5. No te lo dice. Simplemente se va con el de enfrente. Y tu trabajo, por bueno
   que sea, no llega a verlo.
6. Una web cuidada dice lo contrario: que cuidas los detalles antes de que
   entre por tu puerta.
7. Comenta WEB, y te enseñamos gratis cómo quedaría la tuya.

STRUCTURE (suggested, improve it if you can; final timings follow the voice)
- 0-4s    Hook: extreme close-up of a perfectly sharpened pencil tip. A pair of
          steel scissors closes on it, slowly and relentlessly, while the camera
          pushes in. A counter "DISTANCIA AL CORTE" drops from 14,0 mm to
          0,2 mm. The first frame already shows the blades around the tip, one
          blade in front of the pencil and one behind it, so it is obvious the
          tip is about to be cut. The blades stop a hair before cutting. They
          never cut.
- 4-9s    Freeze. "Ahora que tengo tu atención…" lands as the main title.
- 9-17s   The scissors withdraw. The pencil lowers and its tip touches a sheet
          of paper: one dot. The sheet becomes a phone showing a website. The
          object now means something: the tip is the first point of contact.
- 17-28s  Three failures on that phone, one after another, each with its own
          counter: a load time climbing in seconds, the same template
          multiplying to ×100, a "last updated" year rolling back.
- 28-35s  A search result list. A finger hesitates over "Tu negocio" and taps
          "El de enfrente". The viewer's own work stays unseen.
- 35-45s  Payoff: the pencil draws a new site and it resolves into REAL captures
          of Saberium's work, scrolling inside the phone. A three-item checklist
          ticks: "Carga al instante", "Diseño propio", "Siempre al día".
- last 5s The pencil writes "WEB" by hand. "Comenta WEB y te enseñamos gratis
          cómo quedaría la tuya". Saberium end card.

MANDATORY MOTION ELEMENTS (all five, each one must carry meaning, not decoration)
[ ] One continuous macro camera move with real depth of field: the push-in on
    the pencil tip. Background blur grows as the camera closes in.
[ ] Number goes down, then up: the distance to the cut (tension), then load
    time, template count and years without updates (the three failures).
[ ] Shape becomes other shape: one chain that links the whole story.
    Pencil tip -> graphite dot -> sheet of paper -> phone -> browser page ->
    handwritten "WEB".
[ ] Real screen material inside a device: live captures of real Saberium sites
    in a phone with glass, reflection and a soft screen glow.
[ ] Kinetic captions: word by word, current word highlighted, synced to the
    voice. The title "Ahora que tengo tu atención…" animates with weight.

REAL-WORLD MATERIAL (this is what separates our best video from the rest)
The video must contain real things, not only colours and abstract shapes:
- Capture the live sites of Amperiza, Atlantis Charters and The Barber Kingdom
  at phone width (find them through saberium.com) and use those captures, with
  real scrolling, in the payoff. If you cannot reach them, say so in the summary
  and build the closest honest alternative; do not fake their content.
- The pencil is a brand object: lacquered in Saberium blue, with "SABERIUM"
  stamped in gold foil. It must look like a real pencil: hexagonal facets,
  wood grain, graphite shine. Generate or render it; do not draw it flat.
- The scissors are real steel: bevelled edge, reflections, a moving glint.
- The desk is a real place: dark work surface, cutting-mat grid, a ruler and a
  sheet of paper out of focus, dust in a beam of light.
- Interface text in Spanish with believable details: a search for
  "negocio cerca de mí", results "Tu negocio · A 300 m · Abierto" and
  "El de enfrente · A 350 m · Abierto", a footer "© 2016 · Todos los derechos
  reservados".
- For the "bad" website invent a clearly generic one. Never use or resemble a
  real business's site.
- No grey placeholder boxes where an image should be.

CRAFT LEVEL TO MATCH (described here; there are no reference videos to watch)
Two finished pieces set the bar. Match their craft, not their look.

What our best Reel does ("El de enfrente"):
- It tells one small story with a concrete place and time: a street at night,
  a clock reading 23:00, a morning notification at 09:02.
- It shows a real client website inside a phone, never a wireframe.
- Captions appear word by word. The key word sits in a light-blue pill and the
  nuance word is set in italic serif. White bold sans for everything else.
- Each scene lasts three to five seconds and carries one thought.

What an agency-grade showreel does:
- One visual system from the first frame to the last: one palette, one type
  family, one kind of panel, one way of moving. Nothing looks borrowed.
- Scenes hand off by transformation, not by cutting: an element of one scene
  grows, slides or morphs into the subject of the next.
- A small persistent header and a progress marker tell the viewer where they
  are in the piece.
- Interface panels are frosted glass: real background blur, a thin light edge,
  a soft shadow. They float in front of the scene with slight parallax.
- Numbers ease towards their final value and settle; they never jump.
- Type enters line by line from behind a mask, with weight contrast between
  the lead-in line and the punch line.
- Motion is fast out and slow in, about half a second per move, followed by a
  hold of at least 1,2 seconds so the text can be read.
- Sound hits land exactly on the transitions.

VISUAL IDENTITY
Night blue (#04051C), electric blue (#0A22F1), light blue for highlights
(#9CC8FF), white. Bold sans for text, italic serif for the nuance word, key word
inside a light-blue pill. Technical labels in a monospaced face. Backgrounds
always have depth: foreground, subject and background. Never an empty or flat
background.

LANGUAGE
All on-screen text in Spanish (Spain), short and natural, informal "tú".
Maximum ~7 words per screen. Proper accents. Decimal comma (0,2 mm).

ASSETS AND HONESTY RULES
- No invented clients, reviews, figures or results. Numbers inside the demo
  (distance, load time, template count, year) are illustrative interface values.
- No promises of sales or Google positions. No prices.
- Do not name or show a real business without permission; only the three
  projects listed above.
- Do not reproduce other companies' logos or official interface artwork; draw
  a clean generic search screen.
- Never show another app's interface or a watermark in a screen capture.
- Do not imitate a real person's voice. Do not generate a new voice-over: the
  attached MP3 is the only voice.
- Do not publish anything and do not spend paid credits.

TECHNICAL SPEC
- 1080x1920, 30 fps, 45-55 s, MP4 (H.264, yuv420p), under 50 MB.
- Render deterministically from code: frame-by-frame capture, then encode with
  ffmpeg. No screen recording of the animation, no dropped frames.
- Instagram safe zones: no text or key element in the top fifth or the bottom
  fifth of the frame. The first frame's key content sits in the upper two
  thirds, because the profile grid crops to 3:4.
- Word-by-word captions with the current word highlighted. Must be fully
  understandable with the sound off.
- Voice: the attached MP3 is the final voice-over. Analyse it first: find the
  start and end of every script line and, if you can, of every word
  (transcription with word timestamps; otherwise detect the silences between
  phrases). The recording is about 40 s and the video is longer, so you may
  cut the audio at its natural pauses and move the phrases apart to give the
  scenes room: for example, silence while the blades close in the hook, a beat
  on the freeze, air before the call to action. Only cut inside silences, with
  a short fade on each side. Never change speed or pitch, never reorder or drop
  words. Build the timeline from the voice: every scene change and every
  caption word follows the audio, not the suggested timings above. Mix the
  voice into the final file, clearly above the music, and normalise it to
  about -16 LUFS.
- Export a JSON with the final start and end time of every line.
- Add an original soundtrack synthesized in code: a low, tense bed that rises
  during the hook and stops dead at the freeze, then a soft modern pulse with
  hits on the transitions. Keep it well under the voice. No copyrighted music.
  If the music fails, deliver the cut with voice only.
- Something changes on screen every 2 to 4 seconds. At most one hard cut in the
  whole video; every other transition must have a reason.

PROCESS (show what you can really do)
1. Analyse the voice file and write a shot-by-shot storyboard with timings
   taken from it before coding.
2. Build the scenes, render a low-res draft, extract frames and look at them.
3. Critique your own draft like a creative director: legibility, pacing, dead
   time, weak transitions, empty backgrounds, captions out of sync with the
   voice, anything that looks like a template or like a children's cartoon.
   Fix it.
4. Do at least two full review-and-improve passes before the final render.
5. Deliver: the final MP4, a contact sheet of key frames, the timing JSON, the
   Instagram caption (one short question) with 3 to 5 specific hashtags, and a
   5-line summary of creative decisions plus anything you could not achieve or
   could not verify.

QUALITY BAR
Treat this as a paid pitch for a real client where a large contract depends on
it. Every second must earn its place. Prefer one confident visual system over
many effects. If something is merely "fine", redo it.
```

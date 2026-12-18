// =====================================================================
//  26 · Si abriera una peluquería canina
//  Coco, un caniche con tanto pelo que no tiene ojos, llena la pantalla con una etiqueta de «12 €»
//  colgada de la oreja. Se sacude y la etiqueta sale volando. Después: la fila de espera, un 3 de pelo,
//  el antes y el después que acaba en la web, el pelo que crece seis semanas hasta el mensaje,
//  la reserva de noche y los cortes que se repiten toda la vida del perro. Cierra con la chapa «WEB».
//  Imagen 3D (Blender, Cycles) en 3d/coco.py: 3d/img/largo.png y 3d/img/guapo.png. Lo demás, código.
// =====================================================================
Reel.config({ ctaTop: 800, grain: true });

const T = {
  euro: W(1, 'euro').start, espera: W(1, 'tendría').start - .3, lista: W(1, 'lista').start,
  tres: L(2).start - .35, cosas: W(2, 'cosas').start,
  uno: L(3).start - .2, guapo: W(3, 'guapo').start, web: W(3, 'web').start, antes: W(3, 'antes').start,
  despues: W(3, 'después').start, anuncio: W(3, 'anuncio').start,
  dos: L(4).start - .45, seis: W(4, 'seis').start, mensaje: W(4, 'mensaje').start, coco: W(4, 'Coco').start,
  guardo: W(4, 'guardo').start, fin4: L(4).end,
  tres3: L(5).start - .45, reserven: W(5, 'reserven').start, t2: W(5, 'tres', 1).start, toques: W(5, 'toques').start,
  once: W(5, 'once').start, noche: W(5, 'noche').start, duermo: W(5, 'duermo').start, fin5: L(5).end,
  corte: L(6).start - .45, dura: W(6, 'dura').start, cliente: W(6, 'cliente').start, vida: W(6, 'vida').start, fin6: L(6).end,
  tienes: L(7).start - .35, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));

const IMG = n => '../3d/img/' + n + '.png';
// the dog image is 1080 x 1350; its feet sit at (540, PIE) of the image
const PIE = 1350;

// ---------------------------------------------------------------- the grooming room: wall, shelf, table
Reel.scene({
  name: 'sala', z: 1,
  build(r) {
    this.w1 = el('div', 'pared p-alba', r); this.w2 = el('div', 'pared p-azul', r); this.w3 = el('div', 'pared p-noche', r);
    this.luz = el('div', 'ventanal', r);
    const est = this.est = el('div', 'estante', r);
    el('div', 'balda', est);
    [['#1447ea', 70, 150], ['#ffffff', 60, 118], ['#ff7a59', 54, 170], ['#9CC8FF', 66, 132], ['#ffd27a', 48, 98], ['#1c1430', 58, 150]]
      .forEach(([c, w, h], i) => css(el('div', 'bote', est), { left: 40 + i * 92 + 'px', bottom: '40px', width: w + 'px', height: h + 'px', background: `linear-gradient(90deg,${c},${c} 55%,rgba(0,0,0,.18))` }));
    this.esp = el('div', 'espejo', r);
    this.reloj = el('div', 'relojpared', r, '<b>23:04</b>');
  },
  update(t) {
    const azul = inout(t, T.dos + .1, T.tres3 - .1, .5, .5), noche = inout(t, T.tres3 - .05, T.corte - .05, .5, .55);
    this.w2.style.opacity = azul; this.w3.style.opacity = noche;
    this.luz.style.opacity = 1 - noche * .85;
    this.reloj.style.opacity = noche;
    const z = 1 + .03 * Math.sin(t * .4);
    this.est.style.transform = `translateX(${-12 * t}px)`;
    this.esp.style.transform = `translateX(${-8 * t}px) scale(${z})`;
  }
});

Reel.scene({
  name: 'mesa', z: 15,
  build(r) { this.m = el('div', 'mesa', r); el('div', 'borde', this.m); el('div', 'brilloMesa', this.m); },
  update(t) { this.m.style.transform = `translateY(${t > T.tienes - .1 ? E.io(seg(t, T.tienes, T.tienes + .7)) * 160 : 0}px)`; }
});

// ---------------------------------------------------------------- Coco
function Perro(parent, cls = '') {
  const g = el('div', 'perro ' + cls, parent);
  const a = el('img', 'pl', g); a.src = IMG('largo');
  const b = el('img', 'pg', g); b.src = IMG('guapo');
  return { g, a, b };
}
const pose = (o, x, y, s, rot = 0, extra = '') => { o.g.style.transform = `translate(${x - 540}px,${y - PIE}px) scale(${s}) rotate(${rot}deg) ${extra}`; };

Reel.scene({
  name: 'coco', z: 10,
  build(r) {
    this.c = Perro(r);
    // price tag hanging from the ear
    this.tag = el('div', 'etiq', this.c.g); el('i', 'hilo', this.tag); el('div', 'cart txt', this.tag, '12 €');
    // tag WEB for the end, hanging from the collar
    this.tw = el('div', 'etiq web', this.c.g); el('i', 'hilo', this.tw); el('div', 'cart txt', this.tw, 'WEB');
    // the blade of the cut (before / after)
    this.corte = el('div', 'cuchilla', r);
    this.lab = el('div', 'labs', r, '<span class="lb txt">Antes</span><span class="lb des txt">Después</span>');
    this.snip = el('div', 'snip', r);
  },
  st(t) {
    // returns x, y (feet), scale, rotation, g (0 long hair -> 1 groomed), opacity, blur
    let x = 540, y = 1340, s = 1.16 + .04 * E.io(seg(t, 0, T.euro)), rot = 0, g = 0, op = 1, bl = 0, cut = 1;
    if (t >= T.euro) { const d = t - T.euro; rot = 6 * Math.sin(d * 34) * Math.exp(-d * 4.2); s += .02 * Math.sin(d * 30) * Math.exp(-d * 5); }
    // the waiting line: Coco goes to the front
    const k1 = E.io(seg(t, T.espera, T.espera + .7));
    x = lerp(x, 250, k1); y = lerp(y, 1360, k1); s = lerp(s, .52, k1);
    // three things: everyone leaves to the left
    const k2 = E.in(seg(t, T.tres, T.tres + .45)); x -= k2 * 900;
    if (t >= T.tres + .5) {
      // one: Coco comes up from the table, big, long hair; the blade reveals the groomed half
      const k3 = E.expo(seg(t, T.uno + .1, T.uno + .8));
      x = 540; y = lerp(2700, 1350, k3); s = .98 + .02 * Math.sin(t * 1.3); rot = 0; g = 0;
      cut = 1 - E.io(seg(t, T.guapo - .2, T.guapo + .45)) * .5;
      // into the web: it shrinks toward the phone screen and fades
      const k4 = E.io(seg(t, T.web - .05, T.web + .45));
      s = lerp(s, .42, k4); y = lerp(y, 1100, k4); op = 1 - E.in(seg(t, T.web + .15, T.web + .45));
    }
    if (t >= T.dos - .2) {
      // two: groomed Coco on blue; the hair grows six weeks
      const k5 = E.expo(seg(t, T.dos, T.dos + .7));
      x = 540; y = lerp(1500, 1350, k5); s = lerp(.75, .98, k5); op = k5; cut = 1; bl = 0; rot = 0;
      g = 1 - E.io(seg(t, T.dos + .55, T.seis + .55));
      s += .05 * (1 - g);
      // the message: Coco steps back to the left, out of focus
      const k6 = E.io(seg(t, T.mensaje - .35, T.mensaje + .35));
      x = lerp(x, 250, k6); s = lerp(s, .62, k6); y = lerp(y, 1330, k6); bl = 5 * k6;
      op *= 1 - E.io(seg(t, T.tres3 - .2, T.tres3 + .2));
    }
    if (t >= T.corte - .25) {
      // the cut lasts six weeks: groom, grow, cut, again and again
      const k7 = E.expo(seg(t, T.corte, T.corte + .6));
      x = 540; y = 1345; s = lerp(.8, .96, k7) + .06 * seg(t, T.cliente, T.fin6); op = k7; bl = 0; rot = 0; cut = 1;
      const per = t < T.cliente ? 1.5 : Math.max(.42, 1.2 - .5 * (t - T.cliente));
      const ph = t < T.dura ? 0 : ((t - T.dura) / per) % 1;
      g = 1 - E.io2(seg(ph, 0, .78)); if (ph > .9) g = 1;
      if (t > T.fin6) g = 1;
    }
    if (t >= T.tienes - .1) {
      const k8 = E.expo(seg(t, T.tienes, T.tienes + .7));
      x = 540; y = lerp(1345, 1560, k8); s = lerp(.96, 1.3, k8) + .02 * Math.sin(t * 1.1); g = 1; op = 1; rot = 0; cut = 1;
    }
    return { x, y, s, rot, g, op, bl, cut };
  },
  update(t) {
    const p = this.st(t);
    for (const o of [this.c]) {
      o.a.style.opacity = 1; o.b.style.opacity = p.g;
      o.g.style.opacity = p.op;
      o.g.style.filter = p.bl ? `blur(${p.bl}px)` : '';
    }
    pose(this.c, p.x, p.y, p.s, p.rot);
    // before / after: the groomed image shows only to the right of the blade
    const cutX = p.cut;                     // 1 = no cut; .5 = half
    if (t > T.uno && t < T.dos - .2 && cutX < 1) {
      this.c.b.style.opacity = 1; this.c.b.style.clipPath = `inset(0 0 0 ${cutX * 100}%)`;
    } else { this.c.b.style.clipPath = ''; }
    const bladeOn = t > T.guapo - .25 && t < T.web + .2;
    this.corte.style.display = bladeOn ? 'block' : 'none';
    if (bladeOn) {
      // screen x of the blade: image x (cutX*1080) mapped through the dog pose
      const sx = p.x + (cutX * 1080 - 540) * p.s;
      css(this.corte, { left: sx - 6 + 'px', opacity: p.op * inout(t, T.guapo - .25, T.web, .15, .2) });
    }
    this.lab.style.opacity = inout(t, T.guapo + .35, T.web - .05, .3, .25);
    this.lab.style.transform = `translateY(${(1 - E.expo(seg(t, T.guapo + .35, T.guapo + .8))) * 40}px)`;
    // the 12 € tag swings from the ear and flies away at «euro»
    const sw = 9 * Math.sin(t * 2.7) + 3 * Math.sin(t * 5.1);
    const fl = E.in(seg(t, T.euro + .05, T.euro + .75));
    this.tag.style.display = t < T.euro + .8 ? 'block' : 'none'; this.tag.style.opacity = 1 - seg(t, T.euro + .2, T.euro + .42);
    this.tag.style.transform = `translate(${fl * 650}px,${-fl * 260 + fl * fl * 120}px) rotate(${sw * (1 - fl) + fl * 140}deg)`;
    // WEB tag on the collar at the end
    const kw = E.back(seg(t, T.tienes + .25, T.tienes + .75));
    this.tw.style.display = t > T.tienes + .2 ? 'block' : 'none'; this.tw.style.opacity = 1 - seg(t, T.cta - .35, T.cta);
    this.tw.style.transform = `scale(${kw}) rotate(${6 * Math.sin(t * 2.4) * Math.exp(-(t - T.tienes) * .4)}deg)`;
    // snip flash at each cut (corte section)
    let fx = 0;
    if (t > T.dura && t < T.fin6 + .1) {
      const per = t < T.cliente ? 1.5 : Math.max(.42, 1.2 - .5 * (t - T.cliente));
      const ph = ((t - T.dura) / per) % 1; fx = ph > .78 && ph < .95 ? 1 - Math.abs((ph - .86) / .08) : 0;
    }
    this.snip.style.opacity = clamp(fx) * .9;
  }
});

// ---------------------------------------------------------------- the waiting line (shaggy dogs behind Coco)
Reel.scene({
  name: 'fila', z: 8,
  build(r) {
    this.d = [[500, 1340, .46, 1, 'f1'], [720, 1340, .40, 2.2, 'f2'], [900, 1340, .35, 3.4, 'f3'], [1050, 1340, .31, 4.6, 'f4'], [1160, 1340, .28, 5.6, 'f2']]
      .map(([x, y, s, b, f]) => ({ x, y, s, b, o: Perro(r, f) }));
  },
  update(t, r) {
    const on = t > T.espera && t < T.tres + .6; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const out = E.in(seg(t, T.tres + .05, T.tres + .5));
    this.d.forEach((q, i) => {
      const k = E.expo(seg(t, T.espera + .25 + i * .12, T.espera + .75 + i * .12));
      const hop = Math.abs(Math.sin(clamp((t - T.espera - .25 - i * .12) * 7, 0, Math.PI))) * 30;
      q.o.b.style.opacity = 0; q.o.g.style.opacity = k;
      q.o.g.style.filter = `blur(${q.b}px)`;
      pose(q.o, q.x - out * 1300 + (1 - k) * 260, q.y - hop, q.s * (.8 + .2 * k));
    });
  }
});

// ---------------------------------------------------------------- the number: a 3 made of fur, then the gold badge
Reel.scene({
  name: 'numero', z: 20,
  build(r) {
    this.big = el('div', 'tres txt', r, '3');
    this.chapa = el('div', 'chapa txt', r, '<b>1</b>');
  },
  update(t) {
    const k = E.back(seg(t, T.tres + .25, T.tres + .8)), out = E.io(seg(t, T.uno - .15, T.uno + .35));
    const on = t > T.tres + .2 && t < T.uno + .4; this.big.style.display = on ? 'block' : 'none';
    if (on) {
      // the 3 flies into the badge position (top right)
      const x = lerp(0, 400, out), y = lerp(0, -350, out), s = lerp(.55 + .45 * k, .16, out);
      this.big.style.transform = `translate(${x}px,${y}px) scale(${s}) rotate(${(1 - k) * -14 + 2 * Math.sin(t * 2)}deg)`;
      this.big.style.opacity = 1 - E.in(seg(t, T.uno + .15, T.uno + .4));
    }
    const n = t < T.dos ? 1 : t < T.tres3 ? 2 : 3;
    const onC = t > T.uno + .15 && t < T.corte - .1; this.chapa.style.display = onC ? 'block' : 'none';
    if (onC) {
      this.chapa.querySelector('b').textContent = n;
      const sw = [T.uno + .15, T.dos, T.tres3].reduce((a, b) => t >= b ? b : a, 0);
      const pk = E.back(seg(t, sw, sw + .45));
      this.chapa.style.transform = `scale(${.6 + .4 * pk}) rotate(${(1 - pk) * 40 + 5 * Math.sin(t * 2.2)}deg)`;
      this.chapa.style.opacity = 1 - seg(t, T.corte - .4, T.corte - .1);
    }
  }
});

// ---------------------------------------------------------------- weeks counter (two) and years counter (end)
Reel.scene({
  name: 'contadores', z: 22,
  build(r) {
    this.sem = el('div', 'semana', r, '<span class="sl txt">semana</span><div class="sn txt"><div class="rr"></div></div>');
    const rr = this.sem.querySelector('.rr'); for (let i = 1; i <= 6; i++) el('div', 'rn', rr, String(i));
    this.rr = rr;
    this.anio = el('div', 'anio', r, '<div class="an txt"><div class="ar"></div></div>');
    this.ar = this.anio.querySelector('.ar'); for (let y = 2026; y <= 2040; y++) el('div', 'ay', this.ar, String(y));
  },
  update(t) {
    const kS = inout(t, T.dos + .45, T.mensaje - .35, .4, .3);
    this.sem.style.opacity = kS; this.sem.style.transform = `translateY(${(1 - E.expo(seg(t, T.dos + .45, T.dos + .9))) * -60}px)`;
    const v = 5 * E.io(seg(t, T.dos + .7, T.seis + .55));               // 0..5 -> week 1..6
    this.rr.style.transform = `translateY(${-v * 190}px)`;
    const kA = inout(t, T.corte + .2, T.tienes - .1, .5, .3);
    this.anio.style.opacity = kA; this.anio.style.transform = `translateY(${(1 - E.expo(seg(t, T.corte + .2, T.corte + .8))) * -60}px)`;
    const yv = 14 * E.io2(seg(t, T.cliente - .1, T.fin6 + .2));
    this.ar.style.transform = `translateY(${-yv * 170}px)`;
  }
});

// ---------------------------------------------------------------- the phone: web (one), message (two), booking at night (three)
Reel.scene({
  name: 'movil', z: 30,
  build(r) {
    const m = this.m = el('div', 'movil', r); el('div', 'brillo', m);
    const s = this.s = el('div', 'pant', m);
    // status bar
    this.bar = el('div', 'barra', s, '<b class="hora">10:12</b><i class="isl"></i><span class="bat"></span>');
    // 1 · the web with before / after
    const w = this.web = el('div', 'p1', s);
    w.innerHTML = `<div class="nav"><b>Trufa</b><span>Pedir cita</span></div>
      <div class="h1 txt">Así entran.<br><i>Así salen.</i></div>
      <div class="ba"><img class="i1" src="${IMG('largo')}"><div class="cl"><img class="i2" src="${IMG('guapo')}"></div><div class="lin"></div>
      <span class="ta">Antes</span><span class="td">Después</span></div>
      <div class="cap2">Coco · caniche · corte de verano</div>
      <div class="gal"></div>`;
    const gal = w.querySelector('.gal');
    this.tiles = ['#ffb74a', '#9CC8FF', '#ff8f6b', '#ffd27a', '#c9b6ff', '#8fe0c2'].map((c, i) => {
      const d = el('div', 'tile', gal); d.style.background = c; const im = el('img', '', d); im.src = IMG(i % 2 ? 'largo' : 'guapo');
      im.style.filter = ['', 'hue-rotate(-10deg) brightness(.85)', 'sepia(.5) brightness(.9)', 'brightness(1.05)', 'grayscale(.6) brightness(1.1)', 'sepia(.25)'][i];
      return d;
    });
    // 2 · the message
    const c = this.chat = el('div', 'p2', s);
    c.innerHTML = `<div class="ch"><u style="background-image:url(${IMG('guapo')})"></u><div><b>Trufa</b><small>Peluquería canina</small></div></div>
      <div class="dia">6 semanas desde su último corte</div>`;
    this.b1 = el('div', 'bb txt', c, 'A Coco ya no se le ven los ojos');
    this.b2 = el('div', 'bb txt', c, '¿Le guardo hueco el martes a las 16:30?');
    this.b3 = el('div', 'bb yo txt', c, '¡Sí, por favor!');
    this.dots = el('div', 'bb dots', c, '<i></i><i></i><i></i>');
    const ft = el('div', 'foto', c); el('img', '', ft).src = IMG('guapo');
    css(this.b1, { top: '380px' }); css(this.b2, { top: '505px' }); css(this.b3, { top: '640px' });
    // 3 · booking
    const k = this.book = el('div', 'p3', s);
    k.innerHTML = `<div class="nav"><b>Trufa</b><span>Reserva</span></div><div class="h1 txt">¿Cuándo traes<br><i>a Coco?</i></div>
      <div class="lab">Tamaño</div><div class="g3"><b>Mini</b><b class="o o1">Mediano</b><b>Grande</b></div>
      <div class="lab">Día</div><div class="g3"><b>Lun 28</b><b class="o o2">Mar 29</b><b>Mié 30</b></div>
      <div class="lab">Hora</div><div class="g3"><b>10:00</b><b>11:30</b><b class="o o3">16:30</b></div>
      <div class="ok txt">Reservar</div>`;
    [...k.querySelectorAll('.lab')].forEach((e, i) => e.style.top = 290 + i * 150 + 'px');
    [...k.querySelectorAll('.g3')].forEach((e, i) => e.style.top = 324 + i * 150 + 'px');
    this.opts = [...k.querySelectorAll('.o')]; this.okb = k.querySelector('.ok');
    this.done = el('div', 'hecho', s, `<div class="tick"></div><div class="ht txt">Cita reservada</div><div class="hs txt">Coco · martes 29 · 16:30</div>`);
    this.tap = el('div', 'toque', s);
    this.noti = el('div', 'noti txt', s, '<b>Nueva cita</b> Coco · mar 29 · 16:30');
  },
  update(t, r) {
    const on = t > T.web - .3 && t < T.corte + .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    // where the phone is
    let x = 540, y = 300, rot = 0, s = 1, ry = 0;
    const kIn = E.expo(seg(t, T.web - .15, T.web + .5));
    y = lerp(1400, 300, kIn); s = lerp(1.25, 1, kIn); ry = 10 * Math.sin(t * .8);
    const kOut1 = E.in(seg(t, T.anuncio + .55, T.dos + .25));
    const kIn2 = E.expo(seg(t, T.mensaje - .4, T.mensaje + .3));
    if (t > T.anuncio + .5 && t < T.mensaje - .4) { x = 540 - kOut1 * 1300; rot = kOut1 * -8; }
    if (t >= T.mensaje - .4) { x = lerp(1500, 620, kIn2); y = 300; rot = (1 - kIn2) * 12; ry = -8 + 3 * Math.sin(t * .9); }
    const kMid = E.io(seg(t, T.tres3 - .2, T.tres3 + .5));
    if (t >= T.tres3 - .2) { x = lerp(620, 540, kMid); y = 300; ry = lerp(-8, 0, kMid) + 4 * Math.sin(t * .7); }
    const kOut3 = E.in(seg(t, T.corte - .35, T.corte + .15));
    if (t >= T.corte - .35) { x = 540 + kOut3 * 1300; rot = kOut3 * 8; }
    this.m.style.transform = `translate(${x - 540}px,${y - 300}px) perspective(1800px) rotateY(${ry}deg) rotate(${rot}deg) scale(${s})`;
    // which screen
    const scr = t < T.dos ? 1 : t < T.tres3 ? 2 : 3;
    this.web.style.display = scr === 1 ? 'block' : 'none';
    this.chat.style.display = scr === 2 ? 'block' : 'none';
    this.book.style.display = scr === 3 ? 'block' : 'none';
    this.s.classList.toggle('osc', scr === 3);
    this.bar.querySelector('.hora').textContent = scr === 3 ? '23:04' : scr === 2 ? '10:12' : '11:40';
    // 1 · before / after slider and the gallery filling
    if (scr === 1) {
      const sl = .5 + .28 * Math.sin(clamp((t - T.antes + .2) / 1.4) * Math.PI * 2) * (t > T.antes - .2 ? 1 : 0);
      this.web.querySelector('.cl').style.clipPath = `inset(0 0 0 ${sl * 100}%)`;
      this.web.querySelector('.lin').style.left = sl * 100 + '%';
      this.tiles.forEach((d, i) => { const kk = E.back(seg(t, T.anuncio - .55 + i * .12, T.anuncio - .2 + i * .12)); d.style.transform = `scale(${kk})`; d.style.opacity = kk > .02 ? 1 : 0; });
    }
    // 2 · bubbles with typing dots before each
    if (scr === 2) {
      const ap = (b, t0) => { const k = E.back(seg(t, t0, t0 + .35)); b.style.opacity = k > .01 ? 1 : 0; b.style.transform = `scale(${.6 + .4 * k})`; };
      ap(this.b1, T.coco - .1); ap(this.b2, T.guardo - .1); ap(this.b3, T.fin4 - .3);
      const typing = (t > T.mensaje && t < T.coco - .1) || (t > T.coco + .9 && t < T.guardo - .1);
      this.dots.style.opacity = typing ? 1 : 0;
      this.dots.style.top = (t < T.coco ? 380 : 505) + 'px';
      [...this.dots.children].forEach((d, i) => d.style.transform = `translateY(${-8 * Math.max(0, Math.sin(t * 9 - i * .9))}px)`);
    }
    // 3 · three taps, then booked
    let tx = -100, ty = -100, tk = 0;
    if (scr === 3) {
      const taps = [T.reserven, T.t2, T.toques, T.noche - .1];
      this.opts.forEach((o, i) => o.classList.toggle('s', t > taps[i] + .08));
      this.okb.classList.toggle('s', t > taps[3] + .08);
      taps.forEach((tp, i) => {
        if (t > tp - .05 && t < tp + .5) {
          const b = i < 3 ? this.opts[i] : this.okb;
          tx = b.offsetLeft + b.offsetWidth / 2; ty = b.offsetTop + b.offsetHeight / 2; tk = seg(t, tp - .05, tp + .5);
        }
      });
      const kd = E.expo(seg(t, T.noche + .35, T.noche + .85));
      this.done.style.opacity = kd; this.done.style.transform = `scale(${.9 + .1 * kd})`;
      this.done.querySelector('.tick').style.transform = `scale(${E.back(seg(t, T.noche + .5, T.noche + .95))})`;
    } else this.done.style.opacity = 0;
    css(this.tap, { left: tx - 60 + 'px', top: ty - 60 + 'px', opacity: tk ? (1 - tk) : 0, transform: `scale(${.4 + tk * 1.1})` });
    // owner's notification while asleep
    const kn = inout(t, T.duermo - .15, T.corte - .5, .45, .3);
    this.noti.style.opacity = kn; this.noti.style.transform = `translateY(${(1 - E.expo(seg(t, T.duermo - .15, T.duermo + .4))) * -120}px)`;
  }
});

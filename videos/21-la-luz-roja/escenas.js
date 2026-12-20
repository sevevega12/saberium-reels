// =====================================================================
//  21 · La luz roja
//  Un castillo de cuento inventado (no es el de Disney), al anochecer, calculado en 3D dos veces: con la
//  baliza roja apagada y encendida. Una cinta métrica sube hasta «60 m»; la baliza se enciende y tiñe la
//  piedra; cruza un avión. El castillo se apaga y solo queda el rojo, que llena la pantalla. Del rojo sale
//  un móvil con una web antigua y la misma baliza encima. «Tu trabajo»: el castillo bonito, que se
//  desenfoca cuando vuelve el móvil. «A tu altura»: barrido azul, la web nueva y la baliza apagada.
//  Imagen 3D (Blender, Cycles) en 3d/castillo.py: 3d/img/. Lo demás, código.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  castillo: W(1, 'castillo').start, sesenta: W(1, 'sesenta').start, metros: W(1, 'metros').end,
  roja: W(1, 'roja').start, chocaran: W(1, 'chocaran').start, aviones: W(1, 'aviones').start, fin1: L(1).end,
  nadie: W(2, 'nadie').start, solo: W(2, 'Solo').start, luz: W(2, 'luz').start, fin2: L(2).end,
  web: L(3).start, antigua: W(3, 'antigua').start, negocio: W(3, 'negocio').start, fin3: L(3).end,
  tu: L(4).start, pero: W(4, 'pero').start, ve: W(4, 'Ve').start, fin4: L(4).end,
  nos: L(5).start, altura: W(5, 'altura').start, rapida: W(5, 'rápida').start, clara: W(5, 'clara').start, movil: W(5, 'móvil').start, fin5: L(5).end,
  cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const IMG = n => '../3d/img/' + n + '.png';
// beacon position in the castle image, in 1080x1920 base pixels
const BX = 540, BY = 643;

// camera over the castle: the base point (cx, cy) goes to screen (fx, fy) at scale s
function camCastle(t) {
  let s, cx, cy, fx = 540, fy = 760;
  // hook: tight on the spire, slow push out while the tape climbs
  const a = E.io(seg(t, 0, T.roja));
  s = lerp(1.75, 1.55, a); cx = BX; cy = lerp(BY + 160, BY + 190, a);
  // «para que no chocaran los aviones»: opens to the whole castle
  const b = E.io(seg(t, T.chocaran - .5, T.aviones + .4));
  s = lerp(s, 1.0, b); cx = lerp(cx, 540, b); cy = lerp(cy, 960, b); fy = lerp(fy, 960, b);
  // «nadie miraría el castillo»: slow drift in
  const c = E.io(seg(t, T.nadie, T.luz));
  s *= 1 + .12 * c; cy = lerp(cy, BY + 120, c * .5);
  // «Solo la luz»: dive into the beacon
  const d = E.in(seg(t, T.luz - .1, T.fin2 + .35));
  s *= 1 + 9 * d; cx = lerp(cx, BX, d); cy = lerp(cy, BY, d); fx = lerp(fx, 540, d); fy = lerp(fy, 820, d);
  return { s, cx, cy, fx, fy };
}
const place = (e, c) => { e.style.transform = `translate(${c.fx - c.cx * c.s}px,${c.fy - c.cy * c.s}px) scale(${c.s})`; };
const toScreen = (c, x, y) => [c.fx + (x - c.cx) * c.s, c.fy + (y - c.cy) * c.s];

// ---------------------------------------------------------------- the castle (two light states)
Reel.scene({
  name: 'castillo', z: 1,
  build(r) {
    this.g = el('div', 'cast', r);
    this.off = el('img', '', this.g); this.off.src = IMG('off_125');
    this.on = el('img', '', this.g); this.on.src = IMG('on_125');
    this.glow = el('div', 'glow', r);
    this.halo = el('div', 'halo', r);
    el('div', 'pie', r);
  },
  update(t, r) {
    const on = t < T.web + .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const c = camCastle(t); place(this.g, c);
    const flash = t < .55 ? 1 : 0;                      // first frame: the light is on (thumbnail), then a test blink off
    const lit = Math.max(flash, E.io(seg(t, T.roja - .05, T.roja + .3)));
    this.on.style.opacity = lit;
    const dark = E.io(seg(t, T.nadie - .1, T.nadie + .9));
    this.g.style.filter = `brightness(${1 - .68 * dark}) saturate(${1 - .75 * dark})`;
    const [x, y] = toScreen(c, BX, BY);
    const pulse = .82 + .18 * Math.sin(t * 5.2);
    const gs = (.75 + .25 * Math.min(c.s, 3)) * (1 + .5 * dark);
    this.glow.style.opacity = lit * pulse;
    this.glow.style.transform = `translate(${x - 300}px,${y - 300}px) scale(${gs})`;
    // «Solo la luz»: the red fills the screen
    const fill = E.in(seg(t, T.luz + .1, T.fin2 + .4));
    this.halo.style.opacity = fill;
  }
});

// ---------------------------------------------------------------- the measuring tape next to the tower (hook)
Reel.scene({
  name: 'cinta', z: 5,
  build(r) {
    this.g = el('div', 'cinta', r);
    this.band = el('div', 'band', this.g);
    for (let i = 0; i < 40; i++) el('i', i % 5 ? '' : 'big', this.band).style.top = i * 40 + 'px';
    this.tag = el('div', 'tag txt', this.g, '<span><b>0</b> m</span>');
  },
  update(t, r) {
    const on = t < T.chocaran; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const c = camCastle(t);
    const [, yTop] = toScreen(c, BX, BY - 10);
    const k = E.out(seg(t, 0, T.metros + .1));
    const m = Math.round(lerp(41, 60, k));
    this.tag.querySelector('b').textContent = m;
    const y = lerp(1180, yTop, k);
    const out = E.in(seg(t, T.chocaran - .6, T.chocaran));
    this.g.style.opacity = 1 - out;
    this.band.style.transform = `translateY(${y}px)`;
    this.band.style.height = 1920 + 'px';
    this.tag.style.transform = `translate(0,${y - 40}px) scale(${1 + .08 * (m === 60 ? Math.max(0, 1 - (t - T.metros) * 3) : 0)})`;
    this.tag.classList.toggle('max', m === 60);
  }
});

// ---------------------------------------------------------------- the plane crossing the sky
Reel.scene({
  name: 'avion', z: 3,
  build(r) {
    this.g = el('div', 'avion', r);
    const i = el('img', '', this.g); i.src = IMG('avion_100');
    this.l1 = el('div', 'lz roja', this.g); this.l2 = el('div', 'lz verde', this.g); this.l3 = el('div', 'lz blanca', this.g);
  },
  update(t, r) {
    const t0 = T.chocaran - .3, t1 = T.fin1 + 1.4;
    const on = t > t0 && t < t1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const k = seg(t, t0, t1);
    const x = lerp(1150, -600, k), y = lerp(430, 330, k);
    this.g.style.transform = `translate(${x}px,${y}px) rotate(-4deg) scale(${lerp(.55, .75, k)})`;
    this.l3.style.opacity = (Math.sin(t * 14) > .6) ? 1 : .1;
    this.l1.style.opacity = this.l2.style.opacity = .7 + .3 * Math.sin(t * 3);
  }
});

// ---------------------------------------------------------------- the phone: old web with the beacon, then the good web
Reel.scene({
  name: 'movil', z: 20,
  build(r) {
    this.fondo = el('div', 'fondo', r);
    this.fi = el('img', '', this.fondo); this.fi.src = IMG('off_125');
    this.red = el('div', 'rojo', r);
    this.g = el('div', 'mov', r);
    this.glow = el('div', 'glow2', this.g);
    this.mala = el('img', '', this.g); this.mala.src = IMG('mala_100');
    this.buena = el('img', 'buena', this.g); this.buena.src = IMG('buena_100');
    this.tinte = el('div', 'tinte', this.g);
    this.barr = el('div', 'barrido', this.g);
    this.lab = el('div', 'lab txt', r, 'Tu trabajo');
    this.chips = ['Rápida', 'Clara', 'Para el móvil'].map((s, i) => css(el('div', 'chip txt', r, s), { top: 520 + i * 150 + 'px' }));
    this.sombra = el('div', 'suelo', r);
  },
  update(t, r) {
    const on = t > T.fin2 - .1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    // red screen that shrinks into the phone's beacon
    const kIn = E.expo(seg(t, T.web - .25, T.web + .55));
    this.red.style.opacity = 1 - E.io(seg(t, T.web - .1, T.web + .5));
    // the castle behind: blurred and dark with the phone; sharp and bright on «Tú trabajas bien»
    const work = inout(t, T.tu - .15, T.ve - .25, .45, .4);
    const blurBack = E.io(seg(t, T.pero, T.ve));
    const blur = lerp(16, 0, work * (1 - blurBack * .7)) + blurBack * work * 4;
    const night = t > T.nos ? E.io(seg(t, T.altura - .2, T.altura + .6)) : 0;
    this.fondo.style.filter = `blur(${blur}px) brightness(${lerp(.38, 1, Math.max(work, night * .75))})`;
    const fs = lerp(1.25, 1.6, work) - .1 * night;
    this.fondo.style.transform = `translate(${540 - 540 * fs}px,${lerp(900 - 960 * fs, 820 - 1010 * fs, work)}px) scale(${fs})`;
    this.fondo.style.opacity = E.io(seg(t, T.web - .1, T.web + .5));
    // phone movement
    let x = 0, y = -20, s = lerp(1.3, 1, kIn), rot = lerp(-6, -2, kIn);
    s *= 1 + .07 * E.io(seg(t, T.web + .5, T.fin3)) * (1 - work);
    y -= 70 * E.io(seg(t, T.nos, T.altura + .2));
    const away = work * (1 - E.expo(seg(t, T.ve - .25, T.ve + .35)));
    y += away * 1500; rot += away * 8;
    const side = E.io(seg(t, T.altura + .2, T.rapida - .1));
    x += side * 190; s -= side * .14; rot = lerp(rot, 3, side);
    const ctaOut = E.in(seg(t, T.cta - .3, T.cta + .4)); y += ctaOut * 1400;
    s *= 1 + .01 * Math.sin(t * 1.3);
    this.g.style.opacity = 1 - E.io(seg(away, .15, .5));
    this.g.style.transform = `translate(${x}px,${y}px) rotate(${rot + .8 * Math.sin(t * .9)}deg) scale(${s})`;
    // the sweep: old web -> good web, the beacon goes out
    const sw = E.io(seg(t, T.altura - .15, T.altura + .55));
    this.buena.style.clipPath = `inset(0 0 ${100 - sw * 100}% 0)`;
    this.barr.style.opacity = sw > 0 && sw < 1 ? 1 : 0; this.barr.style.top = (sw * 100) + '%';
    this.glow.style.opacity = (1 - sw) * (1 - away) * (.8 + .2 * Math.sin(t * 5.2));
    this.mala.style.opacity = 1 - E.io(seg(t, T.altura + .35, T.altura + .7));
    this.tinte.style.opacity = E.io(seg(t, T.antigua, T.negocio + .3)) * (1 - sw) * (.75 + .25 * Math.sin(t * 5.2));
    // label «Tu trabajo»
    const kl = E.back(seg(t, T.tu + .1, T.tu + .45)) * (1 - E.in(seg(t, T.pero + .3, T.pero + .6)));
    this.lab.style.opacity = kl > .01 ? 1 : 0; this.lab.style.transform = `scale(${.6 + .4 * kl})`;
    // three chips
    [T.rapida, T.clara, T.movil].forEach((t0, i) => {
      const k = E.back(seg(t, t0 - .1, t0 + .25)), o = E.in(seg(t, T.cta - .35, T.cta + .1));
      const ch = this.chips[i]; ch.style.opacity = (k > .01 ? 1 : 0) * (1 - o); ch.style.transform = `translateX(${(1 - k) * -260}px) scale(${.8 + .2 * k})`;
    });
    this.sombra.style.opacity = 1 - ctaOut;
  }
});

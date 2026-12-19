// =====================================================================
//  27 · Si abriera un centro de uñas
//  Un bote de esmalte rojo, enorme, vibra como un móvil: lleva un globo «99+» en el tapón y le salen
//  burbujas «¿precio?». Se sacude y las burbujas salen volando. Cinco botes de colores son la semana
//  llena. Un 3 lacado. Uno: la web «Nácar» muy de cerca, con cada diseño, su foto y su precio, y un toque
//  que lo elige. Dos: una moneda de 10 € cae en el botón de la señal y la cita queda confirmada.
//  Tres: una uña gigante crece tres semanas y deja ver el hueco del relleno; entra el mensaje.
//  Las manos ocupadas: las preguntas llegan y la web contesta sola. Cierra con el bote y «WEB» en la etiqueta.
//  Imagen 3D (Blender, Cycles) en carruseles/motor/esmalte.py (v-bote y v-web): 3d/img/. Lo demás, código.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  precio: W(1, 'precio').start, mas: W(1, 'más').start, tendria: W(1, 'tendría').start, agenda: W(1, 'agenda').start, llena: W(1, 'llena').start,
  tres: L(2).start - .3, cosas: W(2, 'cosas').start,
  uno: L(3).start - .25, diseno: W(3, 'diseño').start, web: W(3, 'web').start, foto: W(3, 'foto').start, precio3: W(3, 'precio').start,
  decididas: W(3, 'decididas').start, fin3: L(3).end,
  dos: L(4).start - .35, senal: W(4, 'señal').start, reservar: W(4, 'reservar').start, diez: W(4, 'diez').start, viene: W(4, 'viene').start, fin4: L(4).end,
  tres3: L(5).start - .35, semanas: W(5, 'semanas').start, mensaje: W(5, 'mensaje').start, una: W(5, 'uña').start, relleno: W(5, 'relleno').start,
  jueves: W(5, 'jueves').start, fin5: L(5).end,
  manos: L(6).start - .3, ocupadas: W(6, 'ocupadas').start, conteste: W(6, 'conteste').start, fin6: L(6).end,
  tienes: L(7).start - .3, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const IMG = n => '../3d/img/' + n + '.png';

// ---------------------------------------------------------------- the room: coloured wall + lacquered vanity top (changes per idea)
const FONDOS = [ // [wall center, wall edge, table top, table front]
  ['#ffd9d2', '#e79a9a', '#5a1424', '#2a0710'],   // gancho, rosa empolvado
  ['#fbe7d9', '#d9b49a', '#3b2416', '#1a0e08'],   // uno, nude
  ['#b04a78', '#4a0f2c', '#1d0612', '#0b0207'],   // dos, ciruela
  ['#ffe0c8', '#f09a72', '#6a1a2a', '#2c0812'],   // tres, melocotón
  ['#e23a52', '#7a0c20', '#2a0610', '#100205'],   // final, cereza
];
Reel.scene({
  name: 'sala', z: 1,
  build(r) {
    this.p = FONDOS.map(([a, b, c, d], i) => {
      const w = el('div', 'pared', r); w.style.background = `radial-gradient(ellipse 75% 48% at 52% 36%,${a},${b} 100%)`;
      const m = el('div', 'tocador', w); m.style.background = `linear-gradient(180deg,${c},${d} 38%,#040108)`;
      el('div', 'filo', m); el('div', 'reflejo', m);
      return w;
    });
    this.luz = el('div', 'ventanal', r);
    // blurred shelf of bottles far behind
    const est = this.est = el('div', 'estante', r);
    [['#c81e3c', 64, 120], ['#f2b8c0', 56, 104], ['#8c6cc4', 60, 132], ['#e9c46a', 50, 96], ['#ffffff', 58, 116], ['#2a1720', 54, 128], ['#ff8f7a', 60, 110]]
      .forEach(([c, w, h], i) => css(el('div', 'bote', est), { left: 30 + i * 96 + 'px', bottom: '30px', width: w + 'px', height: h + 'px', background: `linear-gradient(90deg,${c},${c} 55%,rgba(0,0,0,.22))` }));
  },
  update(t) {
    const cuts = [-1, T.uno - .1, T.dos - .1, T.tres3 - .1, T.manos - .1, 99];
    const idx = [0, 1, 2, 3, 4];
    this.p.forEach((w, i) => { w.style.opacity = i === 0 ? 1 : E.io(seg(t, cuts[i], cuts[i] + .45)); });
    this.est.style.transform = `translateX(${-14 * t}px)`;
    this.luz.style.opacity = .8 + .2 * Math.sin(t * .5);
  }
});

// the front edge of the vanity: the phone and the finger come up from behind it, so the captions sit on lacquer
Reel.scene({
  name: 'frente', z: 32,
  build(r) {
    this.p = [1, 2, 3].map(i => { const [, , a, b] = FONDOS[i]; const m = el('div', 'frente', r); m.style.background = `linear-gradient(180deg,${a},${b} 30%,#040108)`; el('div', 'filo', m); return m; });
  },
  update(t, r) {
    const on = t > T.uno - .4 && t < T.manos + .1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const k = E.io(seg(t, T.uno - .4, T.uno)) * (1 - E.io(seg(t, T.manos - .3, T.manos + .1)));
    const cuts = [-1, T.dos - .1, T.tres3 - .1];
    this.p.forEach((m, i) => { m.style.opacity = i === 0 ? 1 : E.io(seg(t, cuts[i], cuts[i] + .45)); m.style.transform = `translateY(${(1 - k) * 700}px)`; });
  }
});

// ---------------------------------------------------------------- the polish bottle (3D render with alpha)
function Bote(parent, img = 'v-bote', filt = '') {
  const g = el('div', 'botei', parent);
  const sh = el('div', 'sombra', g);
  const i = el('img', '', g); i.src = IMG(img); if (filt) i.style.filter = filt;
  return { g, i, sh };
}
// the bottle image is 1080x1350; its base sits around (540, 1180) of the image
const BASE = 1180;
const pon = (b, x, y, s, rot = 0, op = 1) => { b.g.style.transform = `translate(${x - 540}px,${y - BASE}px) scale(${s}) rotate(${rot}deg)`; b.g.style.opacity = op; };

Reel.scene({
  name: 'bote', z: 10,
  build(r) {
    this.b = Bote(r);
    this.w = Bote(r, 'v-web'); this.w.g.style.opacity = 0;
    this.badge = el('div', 'badge', r, '99+');
  },
  update(t) {
    let x = 540, y = 1330, s = 1.02, rot = 0, op = 1;
    // vibrating like a phone until «más», then a big shake that throws the bubbles out
    if (t < T.mas) { const v = Math.sin(t * 70) * (Math.sin(t * 6) > -.2 ? 1 : .2); rot = 2.2 * v; x += 5 * v; s += .012 * Math.sin(t * 2); }
    else { const d = t - T.mas; rot = -14 * Math.sin(d * 13) * Math.exp(-d * 4.5); }
    // the week: it shrinks to the middle of a row of five
    const k1 = E.io(seg(t, T.tendria - .25, T.tendria + .45));
    s = lerp(s, .38, k1); y = lerp(y, 1290, k1); x = lerp(x, 540, k1);
    // three things: drops away
    const k2 = E.in(seg(t, T.tres - .1, T.tres + .35)); y += k2 * 1100;
    if (t > T.tres + .4) op = 0;
    // hands busy: it comes back, big, to the left, while the web answers
    if (t > T.manos - .3) {
      const k3 = E.expo(seg(t, T.manos - .2, T.manos + .6)); op = 1;
      x = lerp(540, 330, k3); y = lerp(2300, 1330, k3); s = .82 + .02 * Math.sin(t * 1.5); rot = -4 + 2 * Math.sin(t * 1.2);
    }
    pon(this.b, x, y, s, rot, op);
    // the end: WEB on the label
    const kw = E.expo(seg(t, T.tienes - .15, T.tienes + .55));
    if (t > T.tienes - .2) {
      pon(this.b, lerp(330, 540, kw), 1330, lerp(.84, 1.06, kw), lerp(-4, 0, kw) + 1.5 * Math.sin(t * 1.4), 1 - kw);
      pon(this.w, lerp(330, 540, kw), 1330, lerp(.84, 1.06, kw) + .01 * Math.sin(t * 1.1), lerp(-4, 0, kw) + 1.5 * Math.sin(t * 1.4), kw);
    }
    // the 99+ badge on the cap during the hook (cap top is around image y 210 → screen)
    const kb = t < T.mas ? 1 : 1 - E.in(seg(t, T.mas, T.mas + .25));
    const bs = 1 + .08 * Math.max(0, Math.sin(t * 9));
    this.badge.style.opacity = kb; this.badge.style.transform = `translate(${x - 540 + 130 * s}px,${(y - BASE) + 0}px) scale(${bs * (.6 + .4 * kb)}) rotate(${rot}deg)`;
  }
});

// ---------------------------------------------------------------- the hook bubbles «¿precio?»
const BURBUJAS = [
  ['¿Precio?', 90, 470, -6], ['precio??', 640, 520, 5], ['Holaa, ¿precio?', 120, 760, 4], ['¿Cuánto cuesta?', 560, 830, -4],
  ['info precio', 660, 1080, 6], ['¿precio porfa?', 70, 1040, -5], ['¿Y las francesas?', 520, 640, 3], ['¿Precio?', 280, 600, -2]
];
Reel.scene({
  name: 'burbujas', z: 20,
  build(r) { this.b = BURBUJAS.map(([s]) => el('div', 'bur txt', r, s)); },
  update(t) {
    this.b.forEach((d, i) => {
      const [, x, y, rot] = BURBUJAS[i];
      const t0 = -1.3 + i * .3, k = E.back(seg(t, t0, t0 + .35));
      const out = E.in(seg(t, T.mas + .02 + i * .025, T.mas + .45 + i * .025));
      const dx = (x < 400 ? -1 : 1) * 1000 * out, dy = 0;
      d.style.opacity = (k > .02 ? 1 : 0) * (1 - out);
      d.style.transform = `translate(${x + dx}px,${y + dy + 6 * Math.sin(t * 2 + i)}px) scale(${.5 + .5 * k}) rotate(${rot + out * 40 * (x < 400 ? -1 : 1)}deg)`;
    });
  }
});

// ---------------------------------------------------------------- the week: five bottles, five days, full
const SEMANA = [['LUN', 'hue-rotate(-18deg) saturate(.55) brightness(1.55)'], ['MAR', 'hue-rotate(250deg) saturate(.8) brightness(1.15)'], ['MIÉ', ''],
  ['JUE', 'sepia(1) saturate(2.2) hue-rotate(5deg) brightness(1.15)'], ['VIE', 'grayscale(1) brightness(2.2) contrast(.8)']];
Reel.scene({
  name: 'semana', z: 9,
  build(r) {
    this.bs = SEMANA.map(([d, f], i) => i === 2 ? null : Bote(r, 'v-bote', f));
    this.dias = SEMANA.map(([d]) => { const e = el('div', 'dia txt', r, `<b>${d}</b><span>Completo</span>`); return e; });
  },
  update(t, r) {
    const on = t > T.tendria - .3 && t < T.tres + .5; r.style.display = on ? 'block' : 'none';
    if (!on) return;
    const k2 = E.in(seg(t, T.tres - .1, T.tres + .35));
    SEMANA.forEach((_, i) => {
      const x = 540 + (i - 2) * 205, t0 = T.tendria - .1 + Math.abs(i - 2) * .12;
      const k = E.expo(seg(t, t0, t0 + .5));
      if (this.bs[i]) pon(this.bs[i], x, 1290 + (1 - k) * 700 + k2 * 1100, .38, (i - 2) * 1.5, 1);
      const kd = E.back(seg(t, T.agenda - .2 + i * .13, T.agenda + .15 + i * .13));
      const kc = E.back(seg(t, T.llena - .15 + i * .07, T.llena + .2 + i * .07));
      const d = this.dias[i];
      d.style.opacity = (kd > .02 ? 1 : 0) * (1 - k2);
      d.style.transform = `translate(${x - 90}px,${650 + (1 - kd) * 60 - k2 * 200}px) scale(${.7 + .3 * kd})`;
      d.querySelector('span').style.transform = `scale(${kc}) rotate(-8deg)`;
      d.querySelector('span').style.opacity = kc > .02 ? 1 : 0;
    });
  }
});

// ---------------------------------------------------------------- the lacquered 3 and the number badge
Reel.scene({
  name: 'numero', z: 45,
  build(r) {
    this.n3 = el('div', 'tres3', r, '3');
    this.chapa = el('div', 'chapa txt', r, '<b>1</b>');
  },
  update(t) {
    const k = E.back(seg(t, T.tres - .05, T.tres + .45)), out = E.in(seg(t, T.uno - .1, T.uno + .3));
    this.n3.style.opacity = (k > .01 ? 1 : 0) * (1 - out);
    this.n3.style.transform = `scale(${.4 + .6 * k + .04 * seg(t, T.tres, T.uno) + out * .8}) rotate(${(1 - k) * -20 + 2 * Math.sin(t * 2)}deg)`;
    const n = t < T.dos ? 1 : t < T.tres3 ? 2 : 3;
    const t0 = n === 1 ? T.uno : n === 2 ? T.dos : T.tres3;
    const on = t > T.uno - .05 && t < T.manos - .1;
    const pk = E.back(seg(t, t0, t0 + .4));
    this.chapa.style.display = on ? 'block' : 'none';
    this.chapa.querySelector('b').textContent = n;
    this.chapa.style.transform = `scale(${.6 + .4 * pk}) rotate(${(1 - pk) * 40 + 5 * Math.sin(t * 2.2)}deg)`;
    this.chapa.style.opacity = 1 - seg(t, T.manos - .4, T.manos - .1);
  }
});

// ---------------------------------------------------------------- one: the web, very close
const DISENOS = [
  ['Rojo cereza', '18 €', '#f3d9d6', 'linear-gradient(160deg,#e23a52,#9e1229)'],
  ['Francesa', '22 €', '#eadfd6', 'linear-gradient(#fff 0 28%,#f4d6cf 28%)'],
  ['Acrílico largo', '35 €', '#e2dcef', 'linear-gradient(150deg,#d9c8f2,#8c6cc4 55%,#e9dcff)'],
  ['Dorado de fiesta', '25 €', '#f5e7cf', 'linear-gradient(160deg,#f3d98a,#b8862b)'],
];
const dedos = (p) => [96, 118, 110, 88].map(h => `<s style="height:${h * 1.4}px"><u style="background:${p}"></u></s>`).join('');
Reel.scene({
  name: 'movil', z: 30,
  build(r) {
    const m = this.m = el('div', 'movil', r);
    const s = this.s = el('div', 'pant', m);
    this.bar = el('div', 'barra', s, '<b class="hora">11:40</b><i class="isl"></i><span class="bat"></span>');
    // web «Nácar»: everything inside .cont scrolls
    const c = this.cont = el('div', 'cont', s);
    c.innerHTML = `<div class="nav"><b>Nácar</b><span>Reservar</span></div><div class="h1 txt">Elige tu diseño.<br><i>Ya ves el precio.</i></div>`;
    this.cards = DISENOS.map(([n, p, bg, pol], i) => {
      const d = el('div', 'card', c); css(d, { left: 34 + (i % 2) * 378 + 'px', top: 400 + Math.floor(i / 2) * 420 + 'px' });
      d.innerHTML = `<div class="foto" style="background:${bg}">${dedos(pol)}</div><div class="nom txt">${n}</div><div class="pre txt">${p}</div><div class="sel txt">Elegido</div>`;
      return d;
    });
    this.reserva = el('div', 'cta1', s, ''); this.reserva.style.display = 'none';
    // two: the deposit screen
    const k = this.sen = el('div', 'p2', s);
    k.innerHTML = `<div class="nav"><b>Nácar</b><span>Tu cita</span></div><div class="h1 txt">Jueves, 17:30<br><i>Rojo cereza</i></div>
      <div class="fila txt"><span>Señal para reservar</span><b>10 €</b></div><div class="nota txt">Se descuenta del precio el día de la cita.</div>
      <div class="pagar txt">Dejar señal y reservar</div><div class="ok txt"><i></i>Cita confirmada</div>`;
    this.tap = el('div', 'toque', s);
  },
  update(t, r) {
    const on = t > T.uno - .3 && t < T.tres3 + .3; r.style.display = on ? 'block' : 'none'; if (!on) return;
    let x = 0, y = 0, rot = 0, ry = 6 * Math.sin(t * .8);
    const kIn = E.expo(seg(t, T.uno - .2, T.uno + .55));
    y = (1 - kIn) * 1500; rot = (1 - kIn) * 10;
    const kOut = E.in(seg(t, T.tres3 - .3, T.tres3 + .15)); x = -kOut * 1300; rot -= kOut * 10;
    // between one and two it turns around on itself
    const flip = seg(t, T.dos - .2, T.dos + .3); ry += Math.sin(flip * Math.PI) * 70;
    this.m.style.transform = `translate(${x}px,${y}px) perspective(2200px) rotateY(${ry}deg) rotate(${rot - 3}deg)`;
    const two = t > T.dos + .05;
    this.cont.style.display = two ? 'none' : 'block'; this.sen.style.display = two ? 'block' : 'none';
    let tx = -200, ty = -200, tk = 0;
    if (!two) {
      // scroll from the headline down to the designs on «foto»
      const sc = E.io(seg(t, T.web - .1, T.foto + .1)) * 330;
      this.cont.style.transform = `translateY(${-sc}px)`; this.cont.querySelector('.h1').style.opacity = 1 - seg(sc, 40, 160);
      this.cards.forEach((d, i) => {
        const k = E.back(seg(t, T.web - .2 + i * .1, T.web + .2 + i * .1)); d.style.transform = `scale(${.75 + .25 * k})`; d.style.opacity = k > .02 ? 1 : 0;
        const kp = E.back(seg(t, T.precio3 - .15 + i * .08, T.precio3 + .2 + i * .08)); const pr = d.querySelector('.pre'); pr.style.transform = `scale(${.4 + .6 * kp})`; pr.style.opacity = kp > .02 ? 1 : 0;
      });
      // the tap on the red one: «decididas»
      const kt = seg(t, T.decididas - .45, T.decididas + .1);
      tx = 212; ty = 270; tk = Math.sin(kt * Math.PI);
      const sel = E.back(seg(t, T.decididas - .05, T.decididas + .3));
      this.cards[0].classList.toggle('on', t > T.decididas - .05);
      this.cards[0].querySelector('.sel').style.transform = `scale(${sel})`;
      
    } else {
      // the coin lands on the deposit button, then confirmed
      const pg = this.sen.querySelector('.pagar'), ok = this.sen.querySelector('.ok');
      const pay = t > T.diez + .45;
      pg.classList.toggle('pagado', pay); pg.textContent = pay ? 'Señal dejada · 10 €' : 'Dejar señal y reservar';
      const ko = E.back(seg(t, T.viene - .15, T.viene + .25));
      ok.style.opacity = ko > .02 ? 1 : 0; ok.style.transform = `scale(${.5 + .5 * ko})`; this.sen.querySelector('.nota').style.opacity = 1 - seg(t, T.viene - .3, T.viene - .1);
    }
    css(this.tap, { left: tx - 60 + 'px', top: ty - 60 + 'px', opacity: tk, transform: `scale(${.6 + .6 * (1 - tk)})` });
  }
});

// ---------------------------------------------------------------- two: the 10 € coin
Reel.scene({
  name: 'moneda', z: 40,
  build(r) { this.c = el('div', 'moneda', r, '<b>10 €</b>'); },
  update(t) {
    const t0 = T.senal - .1, t1 = T.diez + .45;
    const on = t > t0 && t < t1 + .35; this.c.style.display = on ? 'block' : 'none'; if (!on) return;
    // falls in, spins, hangs over the button, then drops into it
    const ki = E.expo(seg(t, t0, t0 + .7)), kd = E.in(seg(t, t1 - .35, t1));
    const y = lerp(-400, 930, ki) + kd * 185, s = 1 - kd * .5;
    const spin = 35 * Math.sin((t - t0) * 7) * (1 - ki * .6);
    this.c.style.transform = `translate(540px,${y}px) translate(-50%,-50%) perspective(900px) rotateY(${spin}deg) scale(${s})`;
    this.c.style.opacity = 1 - seg(t, t1 - .05, t1 + .2);
  }
});

// ---------------------------------------------------------------- three: the nail grows for three weeks
Reel.scene({
  name: 'una', z: 12,
  build(r) {
    const g = this.g = el('div', 'dedo', r);
    el('div', 'piel', g); const u = this.u = el('div', 'una', g); this.esm = el('div', 'esm', u); el('div', 'luz', u);
    this.hueco = el('div', 'hueco txt', r, 'el hueco del relleno');
    this.sem = el('div', 'semana txt', r, 'Semana <b>1</b>');
    this.chat = el('div', 'chat', r);
    this.m1 = el('div', 'msg txt', this.chat, 'Esa uña ya pide relleno.');
    this.m2 = el('div', 'msg txt', this.chat, '¿Jueves a las cinco?');
    this.m3 = el('div', 'msg yo txt', this.chat, '¡Sí! Allí estoy');
    this.cab = el('div', 'cab txt', this.chat, '<u></u><b>Nácar</b><span>ahora</span>');
  },
  update(t, r) {
    const on = t > T.tres3 - .2 && t < T.manos + .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const kIn = E.expo(seg(t, T.tres3 - .05, T.tres3 + .6)), kOut = E.in(seg(t, T.manos - .25, T.manos + .15));
    // grows during «a las tres semanas»
    const gr = E.io(seg(t, T.tres3 + .35, T.mensaje - .1));
    const wk = Math.min(3, 1 + Math.floor(gr * 2.99));
    this.sem.querySelector('b').textContent = wk;
    this.sem.style.opacity = inout(t, T.tres3 + .2, T.mensaje + .2, .3, .3);
    this.esm.style.transform = `translateY(${-gr * 70}px)`;
    this.u.style.height = 300 + gr * 70 + 'px';
    const msg = E.io(seg(t, T.mensaje - .2, T.mensaje + .4));
    const y = (1 - kIn) * 1200 + kOut * -1400 - msg * 230;
    this.g.style.transform = `translate(0,${y}px) rotate(${-8 + 2 * Math.sin(t * .9)}deg) scale(${1 - msg * .22})`;
    const kh = inout(t, T.semanas + .1, T.mensaje - .45, .35, .25);
    this.hueco.style.opacity = kh; this.hueco.style.transform = `translate(0,${y + (1 - kh) * 30}px)`;
    // the message: header, two bubbles and the reply
    const ap = (b, t0) => { const k = E.back(seg(t, t0, t0 + .35)); b.style.opacity = k > .01 ? 1 : 0; b.style.transform = `scale(${.6 + .4 * k})`; };
    ap(this.cab, T.mensaje - .05); ap(this.m1, T.una - .15); ap(this.m2, T.jueves - .15); ap(this.m3, T.fin5 + .15);
    this.chat.style.opacity = 1 - kOut;
  }
});

// ---------------------------------------------------------------- hands busy: questions come in, the web answers
const PREG = [['¿Precio?', 'Aquí tienes cada diseño con su precio', 430], ['¿Hueco el sábado?', 'Sábado: 10:30 y 12:00 libres. Reserva aquí', 700], ['precio francesa??', 'Francesa: 22 €. Reserva en 3 toques', 970]];
Reel.scene({
  name: 'contesta', z: 35,
  build(r) {
    this.p = PREG.map(([q, a, y]) => {
      const g = el('div', 'par', r); css(g, { top: y + 'px' });
      return { g, q: el('div', 'bur q txt', g, q), a: el('div', 'resp txt', g, `<b>Web de Nácar</b>${a}`) };
    });
  },
  update(t, r) {
    const on = t > T.manos && t < T.tienes + .1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const out = E.in(seg(t, T.tienes - .25, T.tienes + .1));
    this.p.forEach((o, i) => {
      const tq = T.manos + .25 + i * .45, ta = Math.max(T.conteste - .25, tq + .5) + i * .25;
      const kq = E.back(seg(t, tq, tq + .35)), ka = E.back(seg(t, ta, ta + .35));
      o.q.style.opacity = kq > .01 ? 1 : 0; o.q.style.transform = `translateX(${(1 - kq) * 300}px) scale(${.7 + .3 * kq})`;
      o.a.style.opacity = ka > .01 ? 1 : 0; o.a.style.transform = `translateX(${(1 - ka) * 200}px) scale(${.7 + .3 * ka})`;
      o.g.style.transform = `translateY(${out * -900}px)`; o.g.style.opacity = 1 - out;
    });
  }
});

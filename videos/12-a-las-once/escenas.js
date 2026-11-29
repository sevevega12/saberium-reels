// =====================================================================
//  12 · A las once de la noche
//  Mundo: un local cerrado de noche visto desde dentro. El escaparate da a la
//  calle; el rótulo de neón «abierto» cuelga apagado (lo vemos del revés).
//  Pieza protagonista: reloj grande de dígitos que ruedan (Piezas.RelojGrande)
//  y una pregunta que se queda sola. Cuerpo: tipografía en movimiento.
// =====================================================================

const A = {
  once: W(1, 'once').start,
  pregunto: W(1, 'preguntó').start,
  hueco: W(1, 'hueco').start,
  dormias: W(2, 'dormías').start,
  mensaje: W(2, 'mensaje').start,
  ahi: W(2, 'ahí').start,
  diez: W(2, 'diez').start,
  entonces: W(3, 'entonces').start,
  resuelto: W(3, 'resuelto').start,
  porque: W(3, 'porque').start,
  noche1: W(3, 'noche').start,
  quiere: W(3, 'quiere').start,
  noche2: W(3, 'noche', 1).start,
  asist: W(4, 'asistente').start,
  web: W(4, 'web').start,
  contesta: W(4, 'contesta').start,
  momento: W(4, 'momento').start,
  horarios: W(4, 'horarios').start,
  huecos: W(4, 'huecos').start,
  reservar: W(4, 'reservar').start,
  aunque: W(4, 'aunque').start,
  durmiendo: W(4, 'durmiendo').start,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- the clock: minutes since midnight of the 28th, as a function of time ----------
const H23 = 23 * 60, H10 = 34 * 60;             // 23:00 and 10:00 of the next day
const RUN0 = A.dormias + 0.1, RUN1 = A.diez + 0.15;
const BACK0 = A.porque - 0.05, BACK1 = A.noche1 - 0.12;
function clockAt(t) {
  let v = lerp(H23 - 1, H23, E.out5(seg(t, A.once - 0.1, A.once + 0.35)));
  v = lerp(v, H10, E.io(seg(t, RUN0, RUN1)));
  v = lerp(v, H23, E.io(seg(t, BACK0, BACK1)));
  v = lerp(v, H23 + 1, E.out5(seg(t, A.durmiendo, A.durmiendo + 0.45)));
  return v;
}
// morning light: 0 at night, 1 at ten in the morning
const dayAt = t => { const h = clockAt(t) / 60; return E.io2(clamp((h - 29.5) / 4.5)); };
const neonAt = t => (clockAt(t) >= H10 - 3 ? 1 : 0) * (1 - seg(t, BACK0, BACK0 + 0.15));

// ---------- music and sound marks ----------
Reel.section(0, RUN0 - 0.1, 'tension');
Reel.section(RUN0 - 0.1, A.porque - 0.1, 'pulso');
Reel.section(A.porque - 0.1, A.asist - 0.5, 'calma');
Reel.section(A.asist - 0.5, CTA.end + 0.35, 'claro');
Reel.hit(A.once, 'tick');
Reel.hit(A.hueco + 0.35, 'click');
Reel.hit(RUN0, 'whoosh');
Reel.hit(A.diez + 0.1, 'thud', 0.9);
Reel.hit(A.diez + 0.25, 'pluck', 0.7);
Reel.hit(A.resuelto + 0.05, 'knock');
Reel.hit(BACK0, 'whoosh_rev');
Reel.hit(A.noche1, 'hit', 0.8);
Reel.hit(A.asist - 0.45, 'rise', 0.7);
Reel.hit(A.contesta + 0.05, 'click');
[A.horarios, A.huecos, A.reservar].forEach(t => Reel.hit(t, 'tick'));
Reel.hit(A.durmiendo, 'tick', 0.6);

// ---------- the room: closed shop at night, seen from inside ----------
let R = {};
Reel.scene({
  name: 'local', z: 1,
  build(root) {
    const r = rng(1212);
    R.room = el('div', 'room', root);
    R.sky = el('div', 'sky', R.room);
    // the buildings across the street, with lit windows that go out by morning
    R.blds = el('div', 'blds', R.room); R.lit = [];
    [[0, 260, 300], [250, 340, 230], [560, 200, 280], [780, 300, 320]].forEach(([x, w, top]) => {
      const b = el('div', 'bld', R.blds); css(b, { left: x + 'px', width: w + 'px', top: top + 'px', height: 900 - top + 'px' });
      for (let yy = 30; yy < 900 - top - 60; yy += 70) for (let xx = 24; xx < w - 40; xx += 58) {
        if (r() < 0.32) { const wn = el('i', 'wn', b); css(wn, { left: xx + 'px', top: yy + 'px' }); wn.dataset.k = r(); R.lit.push(wn); }
      }
    });
    R.lamp = el('div', 'lamp', R.room); el('div', 'pole', R.room);
    R.street = el('div', 'street', R.room);
    R.cars = []; for (let i = 0; i < 6; i++) { const c = el('i', 'carl', R.room); c.dataset.k = i; R.cars.push(c); }
    // the shop front frame (window mullions) and the interior around it
    R.inside = el('div', 'inside', R.room);
    ['f1', 'f2', 'f3', 'f4', 'f5'].forEach(c => el('div', 'frame ' + c, R.room));
    R.refl = el('div', 'refl', R.room);
    // the neon sign hangs in the window, switched off until ten
    R.neon = el('div', 'neon', R.room, 'abierto');
    R.chain1 = el('i', 'chain c1', R.room); R.chain2 = el('i', 'chain c2', R.room);
    R.floor = el('div', 'floor', R.room);
    R.beam = el('div', 'beam', R.room);
    R.chair = el('div', 'chair', R.room); el('div', 'chair2', R.room);
    R.counter = el('div', 'counter', R.room);
  },
  update(t) {
    const dk = dayAt(t), nk = neonAt(t);
    R.room.style.transform = `translate(${Math.sin(t * .23) * 10}px,${Math.cos(t * .17) * 7}px) scale(${1.03 + 0.025 * seg(t, 0, 32)})`;
    R.sky.style.background = `linear-gradient(180deg, rgb(${lerp(6, 120, dk)},${lerp(10, 150, dk)},${lerp(44, 205, dk)}), rgb(${lerp(10, 190, dk)},${lerp(18, 205, dk)},${lerp(70, 235, dk)}))`;
    R.blds.style.filter = `blur(5px) brightness(${lerp(0.55, 1.25, dk)})`;
    R.lit.forEach(w => { const k = +w.dataset.k; w.style.opacity = (1 - clamp(dk * 1.6 - k * 0.6)) * (0.55 + 0.45 * k); });
    R.lamp.style.opacity = 1 - dk * 0.9;
    R.street.style.opacity = 0.9 - dk * 0.3;
    R.cars.forEach((c, i) => {
      const p = ((t * 0.16 + i * 0.37) % 1);
      c.style.left = (i % 2 ? 1100 - p * 1300 : -200 + p * 1300) + 'px';
      c.style.opacity = (1 - dk) * 0.8 * Math.sin(p * Math.PI);
    });
    R.inside.style.opacity = 1 - dk * 0.35;
    R.beam.style.opacity = 0.25 + dk * 0.55;
    R.floor.style.filter = `brightness(${1 + dk * 0.7})`;
    // the sign: dark glass tube, then lit in light blue at ten
    const flick = nk * (t < A.diez + 0.6 ? (Math.sin(t * 61) > -0.2 ? 1 : 0.3) : 1);
    R.neon.style.color = flick > 0.5 ? '#dff0ff' : 'rgba(120,130,170,.35)';
    R.neon.style.textShadow = flick > 0.5 ? '0 0 8px #9CC8FF,0 0 26px #9CC8FF,0 0 60px rgba(10,34,241,.9)' : '0 2px 0 rgba(0,0,0,.6)';
  }
});

// ---------- the big clock ----------
let clock;
Reel.scene({
  name: 'reloj', z: 20,
  build(root) { clock = Piezas.RelojGrande(root, { x: 175, y: 452, size: 236 }); },
  update(t) {
    const v = clockAt(t), vp = clockAt(t - 1 / 30);
    // in the answer, the clock shrinks and flies into the panel's header as its timestamp
    const fly = E.io(seg(t, A.asist - 0.5, A.asist + 0.25));
    const out = E.in2(seg(t, A.cta - 0.55, A.cta - 0.1));
    clock.update(v, Math.abs(v - vp) * 30, t);
    clock.el.style.opacity = (1 - E.in2(seg(t, A.asist - 0.1, A.asist + 0.3))) * (1 - out);
    clock.el.style.transform = `translate(${fly * 371}px,${fly * 251}px) scale(${1 - fly * 0.88})`;
    clock.el.style.filter = `drop-shadow(0 0 ${30 + 30 * (1 - dayAt(t))}px rgba(156,200,255,${0.55 - 0.3 * dayAt(t)}))`;
  }
});

// ---------- the question: typed at 23:00, left alone all night, crossed out ----------
const Q = '¿Tienes hueco mañana?';
let card = {};
Reel.scene({
  name: 'pregunta', z: 25,
  build(root) {
    card.el = el('div', 'qcard glass', root);
    const hd = el('div', 'hd', card.el); el('i', 'dot', hd); card.lab = el('div', 'lab txt', hd, 'MENSAJE NUEVO · 23:00');
    card.q = el('div', 'q txt', card.el); card.caret = el('i', 'caret', card.el);
    card.strike = el('i', 'strike', card.el);
    card.st = el('div', 'st txt', card.el, '');
  },
  update(t) {
    const run = E.io(seg(t, RUN0, RUN1));
    const leave = E.in2(seg(t, A.porque - 0.1, A.porque + 0.45));
    const back0 = E.expo(seg(t, -1, 0));
    card.el.style.opacity = (1 - leave) * (1 - 0.32 * run);
    card.el.style.transform = `translateY(${leave * 260}px) scale(${(1 - 0.16 * run) * (1 - 0.06 * leave)})`;
    // typing: already mid-word on the first frame
    const n = Math.round(lerp(9, Q.length, clamp(seg(t, 0, A.hueco + 0.25))));
    card.q.textContent = Q.slice(0, n);
    const sent = t > A.hueco + 0.35;
    card.caret.style.opacity = sent ? 0 : (Math.floor(t * 2.4) % 2 ? 0.15 : 1);
    card.caret.style.left = 46 + card.q.offsetWidth + 6 + 'px';
    // status: delivered, then the hours without answer count up with the clock
    const hrs = Math.max(0, Math.floor((clockAt(t) - H23) / 60 + 0.02));
    let st = '';
    if (t > A.hueco + 0.35) st = 'ENTREGADO · SIN RESPUESTA';
    if (t > RUN0) st = `SIN RESPUESTA · ${hrs} H`;
    if (t > A.resuelto + 0.4) st = 'YA NO HACE FALTA';
    card.st.textContent = st;
    card.st.style.opacity = st ? 1 : 0;
    card.st.style.color = t > A.resuelto + 0.4 ? '#ffffff' : '#9CC8FF';
    card.lab.style.opacity = 0.9;
    // crossed out by itself on "resuelto"
    const sk = E.io(seg(t, A.resuelto - 0.05, A.resuelto + 0.5));
    card.strike.style.width = sk * (card.q.offsetWidth + 20) + 'px';
    card.q.style.opacity = 1 - 0.45 * sk;
  }
});

// ---------- kinetic type: «de noche» ----------
let big = {};
Reel.scene({
  name: 'denoche', z: 30,
  build(root) {
    big.el = el('div', 'big txt', root); big.el.dataset.text = 'de noche';
    big.w1 = el('span', 'b1', big.el, 'de'); big.w2 = el('span', 'b2', big.el, 'noche');
    big.line = el('i', 'uline', root);
  },
  update(t) {
    const k1 = E.expo(seg(t, A.noche1 - 0.25, A.noche1 + 0.35));
    const k2 = E.expo(seg(t, A.noche1 - 0.05, A.noche1 + 0.55));
    const out = E.io(seg(t, A.asist - 0.9, A.asist - 0.2));
    big.el.style.opacity = clamp(k1 * 1.2) * (1 - out);
    big.w1.style.transform = `translateY(${(1 - k1) * 80}px)`;
    big.w2.style.transform = `translateY(${(1 - k2) * 120}px)`;
    big.w1.style.opacity = k1; big.w2.style.opacity = k2;
    // second «de noche»: the word settles and an underline draws under it
    const pu = Math.exp(-6 * Math.max(0, t - A.noche2)) * (t > A.noche2 ? 1 : 0);
    big.el.style.transform = `scale(${(1 + 0.05 * pu) * (1 - 0.25 * out)}) translateY(${-out * 120}px)`;
    const lk = E.io(seg(t, A.noche2 - 0.05, A.noche2 + 0.5));
    big.line.style.width = lk * 560 + 'px'; big.line.style.opacity = 1 - out;
  }
});

// ---------- the answer: your web replies at 23:00, while you sleep ----------
let P = {}, lap;
Reel.scene({
  name: 'respuesta', z: 40,
  build(root) {
    lap = Piezas.Portatil(root, { x: 240, y: 418, w: 600, web: 'barber' });
    el('div', 'lapglow', root).style.zIndex = -1;
    P.el = el('div', 'apanel glass', root);
    const hd = el('div', 'hd', P.el); el('i', 'dot', hd);
    el('div', 'lab txt', hd, 'ASISTENTE DE TU WEB');
    P.time = el('div', 'time txt', hd, '23:00');
    P.q = el('div', 'bq txt', P.el, Q);
    P.a = el('div', 'ba txt', P.el, 'Sí, mañana hay hueco.');
    P.r1 = el('div', 'row r1 txt', P.el, '<b>HORARIO</b><span>Lun a sáb · 10:00 a 20:00</span>');
    P.r2 = el('div', 'row r2 txt', P.el, '<b>HUECOS</b>');
    P.chips = ['10:30', '12:00', '17:15'].map(h => el('span', 'chipH', P.r2, h));
    P.btn = el('div', 'btn txt', P.el, 'Reservar a las 10:30');
  },
  update(t) {
    const lk = E.expo(seg(t, A.asist - 0.1, A.asist + 0.6));
    const pk = E.expo(seg(t, A.asist - 0.35, A.asist + 0.45));
    const out = E.in2(seg(t, A.cta - 0.6, A.cta - 0.1));
    lap.el.style.opacity = lk * (1 - out);
    lap.el.style.transform = `translateY(${(1 - lk) * -120}px) scale(${0.94 + 0.06 * lk})`;
    lap.img.style.transform = `scale(${1.02 + 0.05 * seg(t, A.asist, A.cta)})`;
    P.el.style.opacity = pk * (1 - out);
    P.el.style.transform = `translateY(${(1 - pk) * 220}px)`;
    // the timestamp: 23:00, and it ticks to 23:01 while you sleep
    P.time.textContent = t > A.durmiendo + 0.2 ? '23:01' : '23:00';
    P.time.style.opacity = E.out(seg(t, A.asist + 0.05, A.asist + 0.35));
    const qk = E.expo(seg(t, A.web - 0.2, A.web + 0.3));
    P.q.style.opacity = qk; P.q.style.transform = `translateY(${(1 - qk) * 30}px)`;
    const ak = E.back(seg(t, A.contesta, A.contesta + 0.35));
    P.a.style.opacity = clamp(ak); P.a.style.transform = `scale(${0.85 + 0.15 * clamp(ak)})`;
    const r1 = E.expo(seg(t, A.horarios - 0.05, A.horarios + 0.35));
    P.r1.style.opacity = r1; P.r1.style.transform = `translateX(${(1 - r1) * -40}px)`;
    const r2 = E.expo(seg(t, A.huecos - 0.05, A.huecos + 0.35));
    P.r2.style.opacity = r2; P.r2.style.transform = `translateX(${(1 - r2) * -40}px)`;
    P.chips.forEach((c, i) => { const k = E.back(seg(t, A.huecos + 0.05 + i * 0.12, A.huecos + 0.4 + i * 0.12)); c.style.transform = `scale(${clamp(k, 0, 1.2)})`; });
    P.chips[0].classList.toggle('on', t > A.reservar + 0.15);
    const bk = E.expo(seg(t, A.reservar - 0.05, A.reservar + 0.35));
    const press = Math.exp(-8 * Math.max(0, t - A.reservar - 0.4)) * (t > A.reservar + 0.4 ? 1 : 0);
    P.btn.style.opacity = bk; P.btn.style.transform = `translateY(${(1 - bk) * 30}px) scale(${1 - 0.05 * press})`;
    // while you sleep: the room dims a little more and the panel keeps its light
    P.el.style.filter = `brightness(${1 + 0.08 * inout(t, A.durmiendo, A.cta, .4, .3)})`;
  }
});

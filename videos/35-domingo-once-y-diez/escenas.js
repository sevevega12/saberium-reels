// =====================================================================
//  35 · Domingo, once y diez de la noche (formato B · historia)
//  Calle de noche con tres agencias cerradas y un reloj gigante en el cielo. El reloj se encoge,
//  entra la fachada: una ventana encendida, dos siluetas y un «SE VENDE» en el cristal.
//  El móvil sale de la ventana y el mensaje vuela a las tres persianas. Un calendario de hojas
//  pasa a lunes y martes y vuelve al domingo: la tercera contesta en el acto. Sus tres preguntas,
//  enormes. El chat se encoge hasta el ordenador de una oficina vacía: era su WhatsApp.
//  Lunes de día: llama la primera, y un sello «2ª» cae sobre la llamada. Sin 3D: todo en código.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });
Reel.noCaptions(4);

const T = {
  una: W(1, 'una').start, noche: W(1, 'noche').start, piso: W(1, 'piso').start,
  L2: L(2).start, tres: W(2, 'tres').start,
  L3: L(3).start, lunes: W(3, 'lunes').start, martes: W(3, 'martes').start,
  L4: L(4).start, tercera: W(4, 'tercera').start, acto: W(4, 'acto').start,
  q1: W(4, 'en', 1).start, q2: W(4, 'cuántos').start, q3: W(4, 'a', 1).start, man: W(4, 'mañana').start,
  L5: L(5).start, nadie: W(5, 'nadie').start, wa: W(5, 'whatsapp').start,
  L6: L(6).start, llama: W(6, 'llama').start, ya: W(6, 'y').start, segunda: W(6, 'segunda').start,
  cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const FLY = T.tres + .35;                      // the three messages leave the phone
const LAND = FLY + .9;                         // and land on the three shutters
const day = t => inout(t, T.L6 - .2, T.cta - .7, .3, .6);
const casa = (s, c = '#fff') => `<svg width="${s}" height="${s}" viewBox="0 0 60 60"><path d="M8 28 L30 8 L52 28 V52 H36 V38 H24 V52 H8 Z" fill="${c}"/></svg>`;
const tel = (s, c = '#fff') => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="${c}"/></svg>`;
const AG = [['Fincas Norte', '#c0392b'], ['Casa Plaza', '#2c6fbf'], ['Puerta Sur', '#1f9d5c']];
const SX = [190, 540, 890];                   // shutter centres (x) in the street

// ---------------------------------------------------------------- sky: night, day for Monday, night again for the close
let C;
Reel.scene({
  name: 'cielo', z: 1,
  build(r) {
    el('div', 'full noche', r); const d = el('div', 'full dia', r);
    const g = rng(35); const st = [];
    for (let i = 0; i < 70; i++) st.push(css(el('div', 'estrella', r), { left: g() * 1080 + 'px', top: 60 + g() * 900 + 'px', transform: `scale(${.6 + g() * 1.2})` }));
    const lu = el('div', 'luna', r);
    C = { d, st, lu };
  },
  update(t) {
    const D = day(t); C.d.style.opacity = D;
    C.st.forEach((s, i) => s.style.opacity = (1 - D) * (.45 + .45 * Math.sin(t * 1.7 + i * 2.1)));
    C.lu.style.opacity = 1 - D; C.lu.style.transform = `translateY(${-t * 3}px)`;
  }
});

// ---------------------------------------------------------------- the street with three agencies
let S;
Reel.scene({
  name: 'calle', z: 5,
  build(r) {
    const c = el('div', 'calle', r);
    el('div', 'cornisa', c); el('div', 'muro', c); el('div', 'asfalto', c); el('div', 'acera', c); el('div', 'reflejo', c);
    const shops = AG.map(([n, col], i) => {
      const s = css(el('div', 'tienda', c), { left: 30 + i * 350 + 'px' });
      const ro = css(el('div', 'rotulo txt', s, n), { background: col });
      const h = el('div', 'hueco', s); const d = el('div', 'dentro', h);
      el('div', 'cuadro', d); el('div', 'pc', d); el('div', 'mesa', d); css(el('div', 'pata', d), { left: '52px' }); css(el('div', 'pata', d), { left: '236px' });
      const p = el('div', 'persiana', h);
      const so = el('div', 'sobre', s, '<i>1</i>'); css(so, { top: '150px' });
      const ch = el('div', 'chapa txt', s, `<span>${['Lunes 12:30', 'Martes 10:15', '23:10 ✓'][i]}</span>`); css(ch, { top: '250px' });
      return { s, ro, p, so, ch };
    });
    const sn = el('div', 'sombraN', c); const fa = el('div', 'farola', c);
    S = { c, shops, sn, fa };
  },
  update(t) {
    const D = day(t);
    // camera: low in the hook, out of frame for the façade, back for the calendar, zoom into the third, Monday wide
    let y = 940 + 1000 * E.io(seg(t, T.una - .1, T.una + .6));
    const back = E.out(seg(t, FLY - .45, FLY - .05));
    if (t > FLY - .45) y = 700 + 60 * (1 - back);
    let sc = 1 + 1.5 * E.io(seg(t, T.acto - .15, T.acto + .55));
    let blur = 6 * seg(t, T.acto + .2, T.acto + .7);
    if (t > T.L6 - .2) { y = 700; sc = 1; blur = 0; }
    y += Math.sin(t * .6) * 4;
    S.c.style.top = y + 'px'; S.c.style.transform = `scale(${sc})`;
    S.c.style.filter = blur > .3 ? `blur(${blur}px) brightness(${1 - .04 * blur})` : 'none';
    S.c.style.opacity = t > FLY - .45 ? back : 1;
    const bg = t > T.acto + .25 && t < T.L6 - .2;
    S.shops.forEach(q => q.ro.className = bg ? 'rotulo' : 'rotulo txt');
    S.c.parentNode.style.display = (t > T.una + .2 && t < FLY - .45) || (t > T.L5 + .5 && t < T.L6 - .25) ? 'none' : 'block';
    S.sn.style.opacity = 1 - D; S.fa.style.opacity = (1 - D) * (.9 + .1 * Math.sin(t * 9));
    const up = [
      Math.max(.42 * E.io(seg(t, T.lunes, T.lunes + .5)) * (t < T.L5 ? 1 : 0), D),
      Math.max(.42 * E.io(seg(t, T.martes, T.martes + .5)) * (t < T.L5 ? 1 : 0), D),
      D];
    const rw = t > T.tercera - .2 && t < T.L6 - .2 ? 1 - E.io(seg(t, T.tercera - .2, T.tercera + .3)) : 1;   // rewind to Sunday: the first two close again
    S.shops.forEach((q, i) => {
      q.p.style.transform = `translateY(${-(i < 2 ? up[i] * (t > T.L6 - .2 ? 1 : rw) : up[i]) * 100}%)`;
      const land = E.back(seg(t, LAND - .05, LAND + .35));
      q.so.style.opacity = t > LAND - .05 && t < T.L5 ? 1 : 0; q.so.style.transform = `scale(${clamp(land, 0, 1.2)})`;
      const tc = [T.lunes + .3, T.martes + .3, T.tercera + .1][i];
      const ck = E.back(seg(t, tc, tc + .4));
      const hide = i < 2 ? 1 - E.io(seg(t, T.tercera - .2, T.tercera + .2)) : 1;
      q.ch.style.opacity = t > tc && t < T.L5 ? hide : 0; q.ch.style.transform = `scale(${clamp(ck, 0, 1.2) * (i === 2 ? 1.25 : 1)})`;
      if (i === 2) q.ch.querySelector('span').style.cssText = 'background:#25b365;color:#fff';
      const glow = i === 2 ? Math.max(seg(t, T.tercera - .1, T.tercera + .3) * (t < T.L5 + .5 ? 1 : 0), t > T.cta - .8 ? E.io(seg(t, T.cta - .8, T.cta)) : 0) : 0;
      q.ro.style.boxShadow = glow ? `0 0 ${60 * glow}px ${16 * glow}px rgba(60,230,140,${.75 * glow}),inset 0 3px 0 rgba(255,255,255,.35)` : '';
      q.ro.style.background = glow > .5 ? '#2bd174' : AG[i][1];
      q.s.style.filter = `drop-shadow(10px 14px 14px rgba(0,0,0,.35)) brightness(${i === 2 || D > .5 || t < T.tercera ? 1 : .8})`;
    });
  }
});

// ---------------------------------------------------------------- the giant clock: hook, then a corner, then Monday noon
let R;
Reel.scene({
  name: 'reloj', z: 23,
  build(r) {
    const k = el('div', 'reloj', r);
    for (let i = 0; i < 60; i++) css(el('div', 'mk', k), { transform: `rotate(${i * 6}deg)`, height: i % 5 ? '14px' : '34px', width: i % 5 ? '4px' : '9px', left: i % 5 ? '298px' : '295.5px', opacity: i % 5 ? .55 : 1 });
    [['12', 255, 70], ['3', 470, 270], ['6', 255, 470], ['9', 40, 270]].forEach(([n, x, y]) => css(el('div', 'num', k, n), { left: x + 'px', top: y + 'px' }));
    const dia = el('div', 'dia', k, 'DOM');
    const h = el('div', 'ag h', k), m = el('div', 'ag m', k), s = el('div', 'ag s', k); el('div', 'eje', k);
    R = { k, h, m, s, dia };
  },
  update(t, r) {
    const mon = t > T.L6 - .2;
    // position: centre (hook) -> top-left corner -> becomes the calendar; Monday: on the left of the phone
    const a = E.io(seg(t, T.una - .1, T.una + .6));
    let cx = lerp(540, 205, a), cy = lerp(640, 545, a), sc = lerp(1, .34, a);
    let op = 1 - seg(t, T.L3 - .35, T.L3 - .05);
    if (mon) { cx = 185; cy = 720; sc = .34 + .02 * Math.sin(t * 2); op = E.io(seg(t, T.L6 - .2, T.L6 + .3)) * (1 - seg(t, T.cta - .6, T.cta - .2)); }
    const ofi = t > T.L5 - .4 && t < T.L6 - .2;
    if (ofi) { cx = 170; cy = 700; sc = .28; op = E.io(seg(t, T.L5 - .2, T.L5 + .4)); }
    R.k.style.filter = ofi ? 'brightness(.5) saturate(.7)' : 'none';
    r.style.display = op > .01 ? 'block' : 'none';
    R.k.style.left = cx - 300 + 'px'; R.k.style.top = cy - 300 + 'px';
    R.k.style.transform = `scale(${sc * (1 + .02 * Math.sin(t * 1.4))}) rotate(${Math.sin(t * .9) * 1.2}deg)`; R.k.style.opacity = op;
    let M = 23 * 60 + 10, sec = Math.floor(t) * 6;
    if (mon) { M = 12 * 60 + 30 + (t - T.L6) * 2; sec = (Math.floor(t * 2) * 6) % 360; }
    R.dia.textContent = mon ? 'LUN' : 'DOM';
    R.m.style.transform = `rotate(${(M % 60) * 6}deg)`; R.h.style.transform = `rotate(${(M / 60) * 30}deg)`;
    const tick = (t % 1) < .08 ? (t % 1) / .08 : 1;
    R.s.style.transform = `rotate(${sec - 6 + 6 * E.back(tick)}deg)`;
  }
});

// ---------------------------------------------------------------- the façade: a lit window, two silhouettes, SE VENDE
let F;
Reel.scene({
  name: 'fachada', z: 6,
  build(r) {
    const f = el('div', 'fachada', r);
    const g = rng(7);
    for (let rr = 0; rr < 6; rr++) for (let c = 0; c < 4; c++) {
      const x = 60 + c * 255, y = 60 + rr * 290;
      if (x > 200 && x < 800 && y > 250 && y < 960) continue;
      css(el('div', 'vent' + (g() < .22 ? ' on' : ''), f), { left: x + 'px', top: y + 'px' });
    }
    const w = el('div', 'grande', f); el('div', 'lamp', w);
    css(el('div', 'cort', w), { left: '0' }); css(el('div', 'cort', w), { left: '410px' });
    const s1 = el('div', 'silu', w), s2 = el('div', 'silu', w); [s1, s2].forEach(s => { el('div', 'cab', s); el('div', 'hom', s); });
    css(s1, { left: '120px', top: '300px' }); css(s2, { left: '240px', top: '284px', transform: 'scale(1.08)' });
    const bm = el('div', 'brillomov', w);
    const sv = el('div', 'sevende txt', f, 'SE VENDE');
    F = { f, w, s1, s2, bm, sv };
  },
  update(t, r) {
    const on = t > T.una - .2 && t < T.L2 + .7; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const up = E.io(seg(t, T.una - .1, T.una + .6));
    const zoom = E.in2(seg(t, T.L2 - .25, T.L2 + .45));
    const y = lerp(1920, 300, up) - 30 * seg(t, T.una, T.L2);
    F.f.style.top = y + 'px';
    F.f.style.transformOrigin = '540px 640px';
    F.f.style.transform = `scale(${1 + .06 * seg(t, T.una, T.L2) + 2.2 * zoom})`;
    F.f.style.opacity = 1 - seg(zoom, .6, 1);
    F.s1.style.transform = `rotate(${Math.sin(t * 1.3) * 2}deg)`; F.s2.style.transform = `scale(1.08) rotate(${-3 + Math.sin(t * 1.1 + 1) * 2}deg)`;
    F.bm.style.opacity = .6 + .4 * Math.sin(t * 6);
    const k = seg(t, T.piso - .05, T.piso + .3);
    F.sv.style.left = '390px'; F.sv.style.top = '420px';
    F.sv.style.opacity = (t > T.piso - .05 ? 1 : 0) * (1 - seg(zoom, .12, .35));
    F.sv.style.transform = `rotate(${-6 + 4 * (1 - E.out(k))}deg) scale(${1 + 1.4 * (1 - E.out(k))})`;
  }
});

// ---------------------------------------------------------------- the phone: one message to three agencies
let P;
Reel.scene({
  name: 'movil', z: 20,
  build(r) {
    const m = el('div', 'movil', r); const s = el('div', 'pant', m); el('div', 'isla', m); el('div', 'brillo', m);
    const d = el('div', 'nm', s);
    el('div', 'cab', d); el('div', 't txt', d, 'Nuevo mensaje');
    el('div', 'para txt', d, 'Para: ' + AG.map(a => `<b>${a[0]}</b>`).join(''));
    const b = el('div', 'burb txt', d, '<span class="rel">Hola. Queremos vender nuestro piso. ¿Nos llamáis?</span><small>23:10</small>');
    const kb = el('div', 'teclado', d); ['qwertyuiop', 'asdfghjklñ', 'zxcvbnm'].forEach((row, ri) => [...row].forEach((ch, ci) => css(el('div', 'tecla', kb, ch), { left: 6 + ci * 45.6 + (ri === 2 ? 68 : 0) + 'px', top: 16 + ri * 76 + 'px' })));
    css(el('div', 'tecla', kb, ''), { left: '110px', top: '244px', width: '244px' }); css(el('div', 'tecla az', kb, '➤'), { left: '362px', top: '244px', width: '90px' });
    P = { m, b, txt: b.querySelector('span'), full: 'Hola. Queremos vender nuestro piso. ¿Nos llamáis?' };
  },
  update(t, r) {
    const on = t > T.L2 - .3 && t < FLY + .7; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const g = E.expo(seg(t, T.L2 - .25, T.L2 + .45));
    const out = E.in2(seg(t, FLY + .05, FLY + .6));
    const cx = 540, cy = lerp(940, 820, g), sc = lerp(.18, .84, g) * (1 - .75 * out);
    P.m.style.left = cx - 250 + 'px'; P.m.style.top = cy - 510 + 'px';
    P.m.style.transform = `scale(${sc}) rotate(${lerp(-8, -2, g) + 6 * out}deg)`; P.m.style.opacity = 1 - seg(out, .5, 1);
    const n = Math.round(P.full.length * seg(t, T.L2 + .1, T.tres - .05));
    P.txt.textContent = P.full.slice(0, Math.max(1, n));
    P.b.style.opacity = t > T.L2 + .05 ? 1 : 0;
    P.cam = { cx, cy, sc };
  }
});
// the three copies of the message fly to the three shutters
let V;
Reel.scene({
  name: 'vuelo', z: 24,
  build(r) { V = [0, 1, 2].map(() => el('div', 'burb txt', r, 'Hola. Queremos vender nuestro piso. ¿Nos llamáis?<small>23:10</small>')); V.forEach(b => css(b, { width: '370px', left: 0, top: 0 })); },
  update(t, r) {
    const on = t > T.tres - .05 && t < LAND + .1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const c = P.cam || { cx: 540, cy: 900, sc: .82 };
    const sx = c.cx + (60 + 18 + 185 - 250) * c.sc, sy = c.cy + (330 + 18 + 90 - 510) * c.sc;
    V.forEach((b, i) => {
      const split = E.back(seg(t, T.tres - .05, T.tres + .3));
      const k = E.io(seg(t, FLY + i * .06, LAND - .1 + i * .03));
      const x0 = sx + (i - 1) * 60 * split, y0 = sy - (i - 1) * 16 * split;
      const tx = SX[i], ty = 700 + 100 + 150 + 18;
      const x = lerp(x0, tx, k), y = lerp(y0, ty, k) - Math.sin(k * Math.PI) * 260;
      const s = lerp(c.sc, .16, k);
      b.style.left = x - 185 + 'px'; b.style.top = y - 90 + 'px';
      b.style.transform = `scale(${s}) rotate(${(i - 1) * 8 * split + (i - 1) * 20 * Math.sin(k * Math.PI)}deg)`;
      b.style.opacity = 1 - seg(k, .9, 1);
    });
  }
});

// ---------------------------------------------------------------- the calendar: Sunday -> Monday -> Tuesday -> back to Sunday
let K;
const HOJAS = [['DOMINGO', '23:10'], ['LUNES', '12:30'], ['MARTES', '10:15'], ['LUNES', '12:30'], ['DOMINGO', '23:10']];
Reel.scene({
  name: 'calendario', z: 14,
  build(r) {
    const c = el('div', 'cal', r); el('div', 'ani', c); el('div', 'ani b', c);
    const h0 = el('div', 'hoja txt', c), h1 = el('div', 'hoja txt', c); el('div', 'linea', c);
    K = { c, h0, h1 };
  },
  update(t, r) {
    const on = t > T.L3 - .45 && t < T.acto + .6; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const sw = [-1, T.lunes - .15, T.martes - .15, T.tercera - .2, T.tercera + .02];
    let i = 0; sw.forEach((s, j) => { if (t >= s) i = j; });
    const k = E.out(seg(t, sw[i], sw[i] + (i >= 3 ? .18 : .35)));
    const fill = (h, q) => { const [d, hh] = HOJAS[q]; h.innerHTML = `${d} <em>${hh}</em>`; };
    fill(K.h0, Math.max(0, i - 1)); fill(K.h1, i); K.h0.style.opacity = k < 1 ? 1 : 0;
    K.h1.style.transform = `rotateX(${(1 - k) * 90}deg)`; K.h1.style.background = i === 4 ? `linear-gradient(#e4f7ea,#cfeedb)` : 'linear-gradient(#fffdf8,#ece6da)';
    K.h1.style.borderRadius = '30px';
    // grows out of the shrinking clock in the corner
    const g = E.expo(seg(t, T.L3 - .45, T.L3 + .15));
    const cx = lerp(205, 540, g), cy = lerp(545, 520, g), sc = lerp(.2, 1, g) * (1 - .25 * E.io(seg(t, T.acto - .1, T.acto + .4)));
    K.c.style.left = cx - 350 + 'px'; K.c.style.top = cy - 100 + 'px';
    K.c.style.transform = `scale(${sc}) rotate(${-2 + Math.sin(t * 1.2)}deg)`;
    K.c.style.opacity = 1 - seg(t, T.acto + .1, T.acto + .5);
  }
});
// «La tercera, en el acto:» written by the scene (line 4 has no running captions: its questions are the chat)
Reel.scene({
  name: 'etiqueta', z: 91,
  build(r) { this.l = el('div', 'etq txt', r, 'La tercera, en el acto:'); css(this.l, { top: '1330px' }); },
  update(t, r) {
    const lk = E.expo(seg(t, T.L4 - .1, T.L4 + .3)); r.style.display = t > T.L4 - .1 && t < T.q1 ? 'block' : 'none';
    this.l.style.opacity = lk * (1 - seg(t, T.q1 - .25, T.q1 - .05)); this.l.style.transform = `translateY(${(1 - lk) * 40}px)`;
  }
});

// ---------------------------------------------------------------- the third agency's chat, huge; then it shrinks into an empty office's screen
let H;
Reel.scene({
  name: 'chat', z: 26,
  build(r) {
    const c = el('div', 'chat', r);
    const cab = el('div', 'cab', c); el('div', 'av', cab, casa(58));
    el('div', 'n txt', cab, 'Puerta Sur'); const e = el('div', 'e txt', cab, 'en línea');
    el('div', 'burb yo txt', c, 'Hola. Queremos vender nuestro piso. ¿Nos llamáis?<small>23:10 ✓✓</small>');
    const Q = [['¿En qué calle está?', '23:10', 330], ['¿Cuántos metros tiene?', '23:10', 470], ['¿A qué hora os<br>llamamos mañana?', '23:11', 610]]
      .map(([q, h, y]) => css(el('div', 'preg txt', c, `${q}<small>${h}</small>`), { top: y + 'px' }));
    const dots = el('div', 'puntos', c); [0, 1, 2].forEach(i => css(el('i', '', dots), { left: 28 + i * 36 + 'px' }));
    H = { c, e, Q, dots };
  },
  update(t, r) {
    const on = t > T.acto - .15 && t < T.L6 - .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const g = E.expo(seg(t, T.acto - .1, T.acto + .45));
    const sh = E.io(seg(t, T.L5 - .35, T.L5 + .45));
    // from the third sign, to centre, to the office monitor
    const x0 = 890, y0 = 760;
    let cx = lerp(x0, 540, g), cy = lerp(y0, 900, g), sc = lerp(.12, 1, g);
    cx = lerp(cx, 540, sh); cy = lerp(cy, 850, sh); sc = lerp(sc, .451, sh);
    H.c.style.left = cx - 470 + 'px'; H.c.style.top = cy - 430 + 'px';
    H.c.style.transform = `scale(${sc}) rotate(${(1 - g) * 6 + (1 - sh) * Math.sin(t * .8) * .6}deg)`;
    H.c.style.boxShadow = sh > .5 ? 'none' : '';
    H.c.style.borderRadius = lerp(54, 18, sh) + 'px';
    const qs = [T.q1, T.q2, T.q3];
    H.Q.forEach((q, i) => {
      const k = E.back(seg(t, qs[i] - .12, qs[i] + .25));
      q.style.opacity = t > qs[i] - .12 ? 1 : 0; q.style.transform = `scale(${clamp(k, 0, 1.15)})`;
    });
    // typing dots before each question
    let dy = -1; qs.forEach((q, i) => { if (t > q - .5 && t < q - .12) dy = [330, 470, 610][i]; });
    if (t > T.acto + .1 && t < T.q1 - .12) dy = 330;
    H.dots.style.display = dy > 0 ? 'block' : 'none'; H.dots.style.top = dy + 'px';
    [...H.dots.children].forEach((d, i) => d.style.transform = `translateY(${-8 * Math.max(0, Math.sin(t * 12 - i))}px)`);
    H.e.textContent = dy > 0 ? 'escribiendo…' : 'en línea';
    // in the office: a new line arrives on its own when it says WhatsApp
    H.c.style.filter = t > T.L5 + .4 ? `brightness(${1 + .25 * inout(t, T.wa - .1, T.L6, .3, .3)})` : 'none';
  }
});

// ---------------------------------------------------------------- the empty office, lights off
let O;
Reel.scene({
  name: 'oficina', z: 22,
  build(r) {
    const o = el('div', 'full ofi', r);
    el('div', 'suelo', o); el('div', 'zocalo', o);
    const v = el('div', 'ventana', o); for (let i = 0; i < 13; i++) css(el('div', 'lama', v), { top: 10 + i * 39 + 'px', transform: `scaleY(${.55})` });
    const rayo = el('div', 'rayo', o);
    el('div', 'mesa2', o);
    el('div', 'flexo', o, '<svg width="120" height="130" viewBox="0 0 120 130"><path d="M20 128h70M50 128L40 70L90 30" stroke="#3a4060" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M78 14l34 26-18 20-32-24z" fill="#4a5070"/></svg>');
    el('div', 'planta', o, '<svg width="150" height="160" viewBox="0 0 150 160"><path d="M40 160h70l10-60H30z" fill="#3a2a22"/><path d="M75 100C60 60 30 50 10 40c30 0 55 20 65 60zM75 100C80 50 100 20 130 10c-20 30-40 60-55 90zM75 100C70 70 72 30 80 0c8 40 2 70-5 100z" fill="#1d4a3a"/></svg>');
    const glow = el('div', 'brilloPC', o);
    el('div', 'marco', o); el('div', 'apagado', o); el('div', 'pie', o); el('div', 'base', o);
    el('div', 'mesa', o); css(el('div', 'pata', o), { left: '230px' }); css(el('div', 'pata', o), { left: '828px' });
    const s = el('div', 'silla', o); el('div', 'resp', s); el('div', 'asi', s); el('div', 'col', s); el('div', 'pat', s);
    const pl = el('div', 'pastilla txt', r, `<span>${tel(44)}Contesta solo, a cualquier hora</span>`); css(pl, { top: '470px' });
    O = { o, rayo, glow, s, pl };
  },
  update(t, r) {
    const on = t > T.L5 - .4 && t < T.L6 - .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const a = E.io(seg(t, T.L5 - .4, T.L5 + .3));
    O.o.style.opacity = a; O.o.style.transform = `scale(${1.12 - .12 * a + .03 * seg(t, T.L5, T.L6)})`;
    O.rayo.style.opacity = .8 + .2 * Math.sin(t * 7);
    // «nadie»: the empty chair turns a little on its own
    const n = seg(t, T.nadie - .1, T.nadie + 1.2);
    O.s.style.transform = `scaleX(${1 - .18 * Math.sin(n * Math.PI) })`;
    const w = E.out(seg(t, T.wa - .1, T.wa + .4));
    O.glow.style.opacity = .35 + .65 * w + .1 * Math.sin(t * 5) * w;
    O.pl.style.opacity = w; O.pl.style.transform = `translateY(${(1 - w) * 30}px) scale(${.9 + .1 * clamp(E.back(seg(t, T.wa - .1, T.wa + .4)), 0, 1.1)})`;
  }
});

// ---------------------------------------------------------------- Monday noon: the first one calls, and it is already second
let Q;
Reel.scene({
  name: 'llamada', z: 28,
  build(r) {
    const m = el('div', 'movil', r); const s = el('div', 'pant', m); el('div', 'isla', m); el('div', 'brillo', m);
    const d = el('div', 'full llam', s); css(d, { width: '464px', height: '984px' });
    const ondas = [0, 1, 2].map(() => el('div', 'onda', d));
    el('div', 'av', d, casa(120)); el('div', 'n txt', d, 'Fincas Norte'); el('div', 'e txt', d, 'llamando…');
    css(el('div', 'bt', d, ''), { left: '70px', background: '#e5372c' }); css(el('div', 'bt', d, ''), { left: '284px', background: '#2fbf63' });
    const av = el('div', 'aviso txt', r, `<b>Puerta Sur · llamada hecha ✓</b>Visita a vuestro piso: martes, 17:00`); el('div', 'av', av, casa(60));
    const se = el('div', 'sello txt', r, '2ª');
    Q = { m, ondas, av, se };
  },
  update(t, r) {
    const on = t > T.L6 - .25 && t < T.cta + .2; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const g = E.expo(seg(t, T.L6 - .2, T.L6 + .4)), out = E.in2(seg(t, T.cta - .5, T.cta + .1));
    let cx = 640, cy = lerp(1150, 975, g), sc = .7 * (1 - .6 * out);
    const ring = t > T.llama - .1 ? Math.max(0, Math.sin((t - T.llama) * 3)) : 0;
    const rot = 2 * Math.sin(t * 90) * ring;
    Q.m.style.left = cx - 250 + 'px'; Q.m.style.top = cy - 510 + 'px';
    Q.m.style.transform = `scale(${sc}) rotate(${rot + 1.5}deg)`; Q.m.style.opacity = seg(g, 0, .4) * (1 - seg(out, .3, .8));
    Q.ondas.forEach((o, i) => { const p = ((t * .9) + i / 3) % 1; o.style.transform = `scale(${1 + p * .9})`; o.style.opacity = (1 - p) * .8; });
    const a = E.expo(seg(t, T.ya - .1, T.ya + .35));
    Q.av.style.transform = `translateY(${(1 - a) * 40}px) scale(${.9 + .1 * a})`; Q.av.style.opacity = a * (1 - out);
    const k = seg(t, T.segunda - .08, T.segunda + .2);
    Q.se.style.display = t > T.segunda - .08 ? 'block' : 'none';
    Q.se.style.left = cx - 165 - 10 + 'px'; Q.se.style.top = cy - 115 + 150 + 'px';
    Q.se.style.transform = `rotate(-12deg) scale(${(1 + 1.6 * (1 - E.out(k))) * (1 - out)})`; Q.se.style.opacity = E.out(seg(k, 0, .4));
  }
});

// ---------------------------------------------------------------- NUEVO / GRATIS under the end card
Reel.scene({
  name: 'oferta', z: 97,
  build(r) { this.o = el('div', 'oferta txt', r, '<b>NUEVO</b> · te diseñamos <b>GRATIS</b><br>la página para captar pisos en tu barrio'); },
  update(t) {
    const e0 = Reel.anchors.end0; const k = E.expo(seg(t, e0 + .6, e0 + 1.2));
    this.o.style.opacity = k; this.o.style.transform = `translateY(${(1 - k) * 30}px)`;
  }
});

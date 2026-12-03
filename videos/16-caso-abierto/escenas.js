// =====================================================================
//  16 · Caso abierto
//  Mundo: despacho de detective de noche. Tablero de corcho con marco de madera,
//  alfileres de cabeza roja, hilo rojo, flexo verde en primer plano (desenfocado)
//  y la luz de la persiana con lluvia cruzando el tablero.
//  Pieza protagonista: tablero de corcho con hilo rojo y tres fichas de sospechosos.
//  Sistema de color: rojo = el problema (hilo, sellos, rotulador); azul = la solución.
// =====================================================================

// ---------- 0. "Tres sospechosos:" is said slowly and the motor glues it to the next
// stretch of voice. Real silence (measured): 7.31–7.66 s of the source (+0.44 s on the
// timeline). The words of line 2 are laid again from the real start of "doce".
(function fixLine2() {
  const ln = TM.lines.find(l => l.id === 2); if (!ln) return;
  const ws = ln.words, iD = ws.findIndex(w => /^doce/i.test(w.w));
  if (iD < 1) return;
  const a0 = ws[0].start, aEst = ws[iD].start, b = ln.end, realD = 8.10;
  const mapA = v => a0 + (v - a0) * (7.75 - a0) / (aEst - a0);
  const mapB = v => realD + (v - aEst) * (b - realD) / (b - aEst);
  ws.forEach((w, i) => {
    const f = i < iD ? mapA : mapB;
    w.start = +f(w.start).toFixed(3); w.end = +f(w.end).toFixed(3);
  });
})();

// ---------- 1. anchors ----------
const A = {
  caso: W(1, 'Caso').start, abierto: W(1, 'abierto').start,
  alguien: W(1, 'alguien').start, presu: W(1, 'presupuesto').start,
  nunca: W(1, 'nunca').start, envio: W(1, 'envió').start,
  tres: W(2, 'Tres').start, doce: W(2, 'doce').start, rellenar: W(2, 'rellenar').start,
  boton: W(2, 'botón').start, escondido: W(2, 'escondido').start, abajo: W(2, 'abajo').start,
  y2: W(2, 'y,').start, importante: W(2, 'importante').start,
  le: W(2, 'le').start, dni: W(2, 'DNI').start, nada: W(2, 'nada').start,
  nadie: W(3, 'Nadie').start, desco: W(3, 'desconocido').start, reforma: W(3, 'reforma').start,
  asi: W(3, 'así').start, cerro: W(3, 'cerró').start, mitad: W(3, 'mitad').start,
  sol: W(4, 'La').start, corto: W(4, 'corto').start, nombre: W(4, 'nombre').start,
  tel: W(4, 'teléfono').start, que: W(4, 'qué').start, resto: W(4, 'resto').start,
  hablas: W(4, 'hablas').start, el4: W(4, 'él').start,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- 2. music and sound marks ----------
Reel.section(0, A.tres - 0.2, 'tension');
Reel.section(A.tres - 0.2, A.sol - 0.2, 'pulso');
Reel.section(A.sol - 0.2, CTA.end + 0.35, 'claro');
Reel.hit(0.05, 'click', 0.9);                 // the lamp switches on
Reel.hit(A.abierto + 0.08, 'thud', 1.1);      // rubber stamp
[0, 1, 2, 3, 4].forEach(i => Reel.hit(A.envio + 0.25 + i * 0.09, 'tick', 0.45));   // typewriter strip
Reel.hit(A.tres - 0.25, 'whoosh');
Reel.hit(A.doce, 'knock'); Reel.hit(A.boton, 'knock');
Reel.hit(A.y2 - 0.1, 'whoosh_rev');
Reel.hit(A.le - 0.05, 'knock', 1.1); Reel.hit(A.dni, 'hit', 0.8);
Reel.hit(A.reforma, 'pluck', 0.7);
Reel.hit(A.cerro, 'whoosh_rev');
Reel.hit(A.sol - 0.05, 'hit'); Reel.hit(A.corto, 'thud', 0.8);
[A.nombre, A.tel, A.que].forEach(t => Reel.hit(t, 'tick', 0.7));
Reel.hit(A.hablas, 'pluck');
Reel.hit(A.el4, 'thud', 1.0);
Reel.hit(A.cta - 0.3, 'rise');

// ---------- 3. world (cork board) and camera ----------
// World coordinates: 1080 x 2100. Board inside the frame: x 30..1050, y 150..1950.
const P = {
  form: { x: 540, y: 560, w: 520, h: 640 },
  s1: { x: 262, y: 1150, w: 400, h: 470, r: -3 },
  s2: { x: 818, y: 1150, w: 400, h: 470, r: 2.5 },
  s3: { x: 540, y: 1665, w: 470, h: 480, r: -1 },
};
// [time, scale, world x, world y, screen x, screen y]
const CAM = [
  [-9, 1.22, 540, 610, 540, 800],
  [A.tres - 0.15, 0.5, 540, 1050, 540, 880],
  [A.doce - 0.2, 1.05, P.s1.x, P.s1.y, 540, 800],
  [A.boton - 0.25, 1.05, P.s2.x, P.s2.y, 540, 800],
  [A.y2 - 0.15, 0.5, 540, 1050, 540, 880],
  [A.le - 0.2, 1.1, P.s3.x, P.s3.y - 20, 540, 780],
  [A.asi - 0.35, 1.0, 540, 610, 540, 800],
  [A.resto - 0.25, 0.86, 560, 640, 540, 790],
];
function cam(t) {
  let s = CAM[0][1], wx = CAM[0][2], wy = CAM[0][3], sx = CAM[0][4], sy = CAM[0][5];
  for (let i = 1; i < CAM.length; i++) {
    const k = E.io(seg(t, CAM[i][0], CAM[i][0] + 1.0));
    s = lerp(s, CAM[i][1], k); wx = lerp(wx, CAM[i][2], k); wy = lerp(wy, CAM[i][3], k);
    sx = lerp(sx, CAM[i][4], k); sy = lerp(sy, CAM[i][5], k);
  }
  // slow handheld drift
  sx += Math.sin(t * 0.37) * 6; sy += Math.cos(t * 0.29) * 5;
  return { s, x: sx - wx * s, y: sy - wy * s };
}

function pin(parent, x, y, cls = '') { const p = el('div', 'pin ' + cls, parent); css(p, { left: x - 17 + 'px', top: y - 17 + 'px' }); el('i', 'ph', p); return p; }
function card(parent, p, cls) {
  const c = el('div', 'card ' + (cls || ''), parent);
  css(c, { left: p.x - p.w / 2 + 'px', top: p.y - p.h / 2 + 'px', width: p.w + 'px', height: p.h + 'px' });
  return c;
}
// typed text that grows letter by letter
function typed(node, txt, t, t0, cps = 16) {
  const n = clamp(Math.floor((t - t0) * cps), 0, txt.length);
  node.textContent = t < t0 ? '' : txt.slice(0, n);
}

let world, threadSvg, threads = {}, form, formFields = {}, stampA, strip, tornCorner,
  s1, s1Rows = [], s1Num, s2, s2Page, s2Btn, s2Ring, s3, s3Input, s3Typed, s3Cursor, s3Ring,
  nform, nf = {}, nBtn, stampB, note, polar, lampPool, formPin;

Reel.scene({
  name: 'tablero', z: 1,
  build(root) {
    el('div', 'wall', root);
    world = el('div', 'world', root);
    el('div', 'frame', world); const cork = el('div', 'cork', world);
    // cork texture: specks
    const r = rng(16);
    for (let i = 0; i < 260; i++) {
      const d = el('i', 'speck', cork); const s = 2 + r() * 6;
      css(d, { left: r() * 1010 + 'px', top: r() * 1790 + 'px', width: s + 'px', height: s * (0.6 + r() * 0.8) + 'px', opacity: 0.25 + r() * 0.5 });
    }
    // old pin holes and a couple of faded notes behind (depth, not text)
    [[120, 300, -6], [930, 260, 5], [960, 620, -3], [90, 640, 4]].forEach(([x, y, a], i) => {
      const n = el('div', 'oldnote', world); css(n, { left: x - 70 + 'px', top: y - 60 + 'px', transform: `rotate(${a}deg)` });
      el('i', 'scrib', n); pin(world, x, y - 50, 'dim');
    });

    // ---- threads (SVG in world coordinates) ----
    threadSvg = el('div', 'threads', world);
    threadSvg.innerHTML = '<svg width="1080" height="2100" viewBox="0 0 1080 2100"></svg>';
    const svg = threadSvg.querySelector('svg');
    const mk = (id, x1, y1, x2, y2, sag, color) => {
      const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
      const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 + sag;
      p.setAttribute('d', `M${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`);
      p.setAttribute('fill', 'none'); p.setAttribute('stroke', color); p.setAttribute('stroke-width', '5');
      p.setAttribute('stroke-linecap', 'round');
      p.setAttribute('filter', 'drop-shadow(3px 6px 3px rgba(0,0,0,.55))');
      svg.appendChild(p); const L0 = p.getTotalLength();
      p.style.strokeDasharray = L0; p.style.strokeDashoffset = L0;
      threads[id] = { p, L: L0, x1, y1, x2, y2, sag };
    };
    const FP = { x: P.form.x, y: P.form.y - P.form.h / 2 + 30 };
    mk('t1', FP.x, FP.y + 560, P.s1.x, P.s1.y - P.s1.h / 2 + 26, 40, '#C3141E');
    mk('t2', FP.x, FP.y + 560, P.s2.x, P.s2.y - P.s2.h / 2 + 26, 40, '#C3141E');
    mk('t3', FP.x, FP.y + 560, P.s3.x, P.s3.y - P.s3.h / 2 + 26, 30, '#C3141E');
    mk('t12', P.s1.x, P.s1.y - P.s1.h / 2 + 26, P.s2.x, P.s2.y - P.s2.h / 2 + 26, 120, '#C3141E');
    mk('b1', FP.x, FP.y + 560, 878, 790, 30, '#9CC8FF');
    mk('b2', FP.x, FP.y + 560, 218, 805, 30, '#9CC8FF');

    // ---- the open case: half-filled quote request ----
    form = card(world, P.form, 'paper form');
    el('div', 'fhd txt', form, 'SOLICITUD DE PRESUPUESTO');
    el('div', 'fsub txt', form, 'Reforma · paso 1 de 3');
    const rows = [['Nombre', 'nom'], ['Teléfono', 'tel'], ['Correo', ''], ['Dirección', ''], ['Código postal', ''], ['Metros', '']];
    rows.forEach(([lab, k], i) => {
      const rw = el('div', 'frow', form); css(rw, { top: 150 + i * 72 + 'px' });
      el('div', 'flab txt', rw, lab); const v = el('div', 'fval txt', rw, '');
      el('i', 'fline', rw);
      if (k) formFields[k] = v;
    });
    formFields.cur = el('i', 'fcur', form);
    stampA = el('div', 'stamp red txt', form, 'CASO ABIERTO');
    strip = el('div', 'strip txt', world, 'ÚLTIMO CAMBIO 19:44 · SIN ENVIAR');
    css(strip, { left: P.form.x - 250 + 'px', top: P.form.y + P.form.h / 2 - 30 + 'px' });
    tornCorner = el('div', 'torn', world); css(tornCorner, { left: P.form.x - 40 + 'px', top: P.form.y - P.form.h / 2 - 2 + 'px' });
    formPin = pin(world, P.form.x, P.form.y - P.form.h / 2 + 30);

    // ---- suspect 1: twelve fields ----
    s1 = card(world, P.s1, 'paper sus');
    el('div', 'shd txt', s1, 'SOSPECHOSO Nº 1');
    const lab = ['Nombre', 'Apellidos', 'Correo', 'Teléfono', 'Dirección', 'Código postal', 'Ciudad', 'Tipo de obra', 'Metros', 'Presupuesto', 'Plazo', '¿Cómo nos conociste?'];
    lab.forEach((l, i) => {
      const rw = el('div', 's1row', s1); css(rw, { top: 84 + i * 25 + 'px' });
      el('div', 's1lab txt', rw, l); el('i', 's1box', rw); s1Rows.push(rw);
    });
    const big = el('div', 's1big', s1); s1Num = el('div', 'num txt', big, '0'); el('div', 'unit txt', big, 'CAMPOS');
    pin(world, P.s1.x, P.s1.y - P.s1.h / 2 + 26);

    // ---- suspect 2: the send button hidden at the bottom ----
    s2 = card(world, P.s2, 'paper sus');
    el('div', 'shd txt', s2, 'SOSPECHOSO Nº 2');
    const win = el('div', 's2win', s2);
    s2Page = el('div', 's2page', win);
    for (let i = 0; i < 26; i++) { const g = el('i', 's2ln', s2Page); css(g, { top: 20 + i * 42 + 'px', width: (i % 4 === 0 ? 120 : 180 + (i * 37) % 80) + 'px' }); }
    s2Btn = el('div', 's2btn txt', s2Page, 'Enviar');
    s2Ring = el('div', 'ring', s2);
    s2Ring.innerHTML = '<svg width="200" height="120" viewBox="0 0 200 120"><path d="M28 70 C 20 30, 120 14, 172 40 C 200 58, 170 104, 96 106 C 40 108, 14 86, 34 56" fill="none" stroke="#D7262E" stroke-width="7" stroke-linecap="round"/></svg>';
    el('div', 's2tag txt', s2, 'Al final de la página');
    pin(world, P.s2.x, P.s2.y - P.s2.h / 2 + 26);

    // ---- suspect 3: ID number before anything ----
    s3 = card(world, P.s3, 'paper sus main');
    el('div', 'shd txt', s3, 'SOSPECHOSO Nº 3');
    el('div', 's3kick txt', s3, 'EL PRINCIPAL');
    el('div', 's3lab txt', s3, 'DNI / NIE <b>*</b>');
    s3Input = el('div', 's3in', s3); s3Typed = el('span', 's3typed txt', s3Input, ''); s3Cursor = el('i', 's3cur', s3Input);
    el('div', 's3note txt', s3, 'Obligatorio para continuar');
    el('div', 's3when txt', s3, 'Paso 1 · antes de saber nada de ti');
    s3Ring = el('div', 'ring big', s3);
    s3Ring.innerHTML = '<svg width="440" height="170" viewBox="0 0 440 170"><path d="M40 96 C 20 40, 260 10, 400 50 C 450 72, 400 150, 210 156 C 80 160, 18 130, 52 78" fill="none" stroke="#D7262E" stroke-width="8" stroke-linecap="round"/></svg>';
    pin(world, P.s3.x, P.s3.y - P.s3.h / 2 + 26, 'big');

    // ---- the solution: a short form pinned in the same place ----
    nform = card(world, P.form, 'paper form clean');
    el('div', 'fhd txt', nform, 'PIDE PRESUPUESTO');
    el('div', 'fsub blue txt', nform, 'Tres datos y listo');
    [['Nombre', 'nom'], ['Teléfono', 'tel'], ['¿Qué necesitas?', 'que']].forEach(([lab, k], i) => {
      const rw = el('div', 'nrow', nform); css(rw, { top: 150 + i * 118 + 'px' });
      el('div', 'nlab txt', rw, lab); const bx = el('div', 'nbox', rw); nf[k] = el('div', 'nval txt', bx, '');
      nf[k + 'B'] = bx;
    });
    nBtn = el('div', 'nbtn txt', nform, 'Enviar');
    stampB = el('div', 'stamp blue txt', nform, 'CASO CERRADO');
    // sticky note: the call is yours
    note = el('div', 'note', world); css(note, { left: 878 - 125 + 'px', top: 790 - 20 + 'px' });
    el('div', 'nt1 txt', note, 'Llamar a Marta');
    el('div', 'nt2 txt', note, 'mañana, 10:00');
    el('div', 'nt3 txt', note, 'baño · medidas');
    pin(note, 125, 22, 'blue');
    // a real Saberium website, pinned as evidence
    polar = el('div', 'polar', world); css(polar, { left: 218 - 170 + 'px', top: 805 - 20 + 'px' });
    const ph = el('div', 'pimg', polar); el('img', '', ph).src = ASSET('webs/escritorio/the-barber-kingdom.jpg');
    el('div', 'pcap txt', polar, 'thebarberkingdom.com');
    pin(polar, 170, 18, 'blue');

    // warm pool of the lamp on the board (screen space, over the world)
    lampPool = el('div', 'pool', root);
  },
  update(t) {
    const c = cam(t);
    world.style.transform = `translate(${c.x}px,${c.y}px) scale(${c.s})`;

    // lamp switches on in the first frames (flicker), the pool breathes a little
    const on = t < 0.12 ? 0.35 : (t < 0.2 ? 0.7 : (t < 0.26 ? 0.5 : 1));
    lampPool.style.opacity = on * (0.95 + 0.05 * Math.sin(t * 2.1));

    // ---- open case ----
    typed(formFields.nom, 'Marta R.', t, -1);
    // the phone number is typed and stops halfway, on "presupuesto"
    typed(formFields.tel, '612 48', t, A.alguien + 0.2, 7);
    const typing = t > A.alguien + 0.2 && t < A.alguien + 1.1;
    formFields.cur.style.opacity = typing || Math.floor(t * 2.2) % 2 === 0 ? 1 : 0;
    formFields.cur.style.left = 196 + Math.min(6, Math.max(0, Math.floor((t - A.alguien - 0.2) * 7))) * 22 + 'px';
    const sk = clamp(E.back(seg(t, A.abierto, A.abierto + 0.28)));
    stampA._op = seg(t, A.abierto - 0.02, A.abierto + 0.06);
    stampA.style.transform = `rotate(-9deg) scale(${2.2 - 1.2 * sk})`;
    const stK = E.expo(seg(t, A.envio + 0.15, A.envio + 0.6));
    strip.style.transform = `rotate(1.5deg) translateY(${(1 - stK) * 30}px)`;
    strip.textContent = 'ÚLTIMO CAMBIO 19:44 · SIN ENVIAR'.slice(0, Math.floor(clamp((t - A.envio - 0.15) * 40, 0, 40)));

    // the form tears off its pin on "cerró" and falls out of the board
    const fall = seg(t, A.cerro, A.cerro + 1.1);
    const tilt = E.io(seg(t, A.cerro - 0.25, A.cerro + 0.15));
    form.style.transformOrigin = '50% 30px';
    form.style.transform = `translateY(${E.in(fall) * 1700}px) rotate(${tilt * 7 + E.in2(fall) * 38}deg) scale(${1 - fall * 0.15}, ${1 - fall * 0.3})`;
    form.style.opacity = 1 - seg(t, A.cerro + 0.8, A.cerro + 1.1);
    strip._op = stK * (1 - seg(t, A.cerro - 0.1, A.cerro + 0.2));
    tornCorner.style.opacity = seg(t, A.cerro + 0.05, A.cerro + 0.15) * (1 - seg(t, A.corto - 0.1, A.corto));

    // ---- suspects come in one by one ----
    const inK = (t0) => E.expo(seg(t, t0, t0 + 0.55));
    const showCard = (cEl, p, t0, dimT) => {
      const k = inK(t0);
      const d = dimT ? E.io(seg(t, dimT, dimT + 0.6)) : 0;
      cEl.style.opacity = k * (1 - 0.6 * d);
      cEl.style.transform = `translateY(${(1 - k) * -60}px) rotate(${p.r + (1 - k) * 8}deg) scale(${1 + (1 - k) * 0.1})`;
      cEl.style.filter = d > 0.01 ? `grayscale(${d * 0.8}) blur(${d * 1.5}px)` : '';
    };
    showCard(s1, P.s1, A.tres + 0.25, A.resto - 0.3);
    showCard(s2, P.s2, A.tres + 0.45, A.resto - 0.3);
    showCard(s3, P.s3, A.tres + 0.65, A.resto - 0.3);
    // suspect 1: the twelve rows and the counter (approaches its value and settles)
    s1Rows.forEach((rw, i) => { const k = E.out(seg(t, A.doce + i * 0.07, A.doce + i * 0.07 + 0.25)); rw.style.opacity = 0.15 + 0.85 * k; });
    s1Num.textContent = String(Math.round(12 * E.out(seg(t, A.doce, A.doce + 0.95))));
    // suspect 2: the page scrolls down to a tiny button; red marker circle
    s2Page.style.transform = `translateY(${-mv(t, A.escondido - 0.1, 1.0, 0, 860, E.io)}px)`;
    const rk = seg(t, A.abajo + 0.05, A.abajo + 0.45);
    s2Ring.querySelector('path').style.strokeDasharray = 600; s2Ring.querySelector('path').style.strokeDashoffset = 600 * (1 - rk);
    // suspect 3: the ID field; a ring on "DNI"; someone types and deletes
    const r3 = seg(t, A.dni - 0.05, A.dni + 0.4);
    s3Ring.querySelector('path').style.strokeDasharray = 1100; s3Ring.querySelector('path').style.strokeDashoffset = 1100 * (1 - r3);
    let txt = '';
    const tIn = A.nadie + 0.15, tDel = A.desco + 0.35;
    if (t > tIn) txt = '482'.slice(0, Math.floor((t - tIn) * 5));
    if (t > tDel) txt = '482'.slice(0, Math.max(0, 3 - Math.floor((t - tDel) * 7)));
    s3Typed.textContent = txt;
    s3Cursor.style.left = 26 + txt.length * 34 + 'px';
    s3Cursor.style.opacity = Math.floor(t * 2.2) % 2 === 0 ? 1 : 0.1;
    s3.style.boxShadow = '';

    // ---- red threads: drawn when each suspect arrives; joined on "importante" ----
    const draw = (id, t0, d = 0.6) => { const th = threads[id]; th.p.style.strokeDashoffset = th.L * (1 - E.io(seg(t, t0, t0 + d))); };
    draw('t1', A.doce + 0.1); draw('t2', A.boton + 0.1); draw('t12', A.importante - 0.2, 0.5); draw('t3', A.importante + 0.05, 0.55);
    // the thread to the main suspect pulls taut on "reforma"
    const tw = Math.exp(-Math.max(0, t - A.reforma) * 4) * (t > A.reforma ? 1 : 0);
    const th3 = threads.t3; const sag = th3.sag * (1 - seg(t, A.reforma, A.reforma + 0.2)) + Math.sin(t * 40) * 6 * tw;
    th3.p.setAttribute('d', `M${th3.x1} ${th3.y1} Q ${(th3.x1 + th3.x2) / 2 + sag * 0.3} ${(th3.y1 + th3.y2) / 2 + sag} ${th3.x2} ${th3.y2}`);
    // when the form falls, the red threads lose their anchor and fade
    const cut = seg(t, A.cerro + 0.1, A.cerro + 0.6);
    ['t1', 't2', 't3'].forEach(id => { threads[id].p.style.opacity = 1 - cut; });
    threads.t12.p.style.opacity = 1 - 0.75 * seg(t, A.resto - 0.3, A.resto + 0.3);
    // blue threads: the new form to the call note and to the real website
    draw('b1', A.hablas - 0.15, 0.5); draw('b2', A.resto + 0.1, 0.5);

    // ---- the short form ----
    const nk = E.expo(seg(t, A.sol + 0.05, A.sol + 0.75));
    nform.style.opacity = seg(t, A.sol, A.sol + 0.15);
    nform.style.transform = `translateY(${(1 - nk) * 1300}px) rotate(${(1 - nk) * -10 + 0.8}deg)`;
    formPin.style.transform = `scale(${1 + 0.25 * Math.exp(-Math.max(0, t - A.corto) * 6) * (t > A.corto ? 1 : 0)})`;
    typed(nf.nom, 'Marta', t, A.nombre, 18);
    typed(nf.tel, '612 384 207', t, A.tel, 24);
    typed(nf.que, 'Reformar el baño', t, A.que, 26);
    nf.nomB.classList.toggle('on', t > A.nombre && t < A.tel);
    nf.telB.classList.toggle('on', t > A.tel && t < A.que);
    nf.queB.classList.toggle('on', t > A.que && t < A.resto);
    const press = Math.exp(-Math.max(0, t - A.resto) * 5) * (t > A.resto ? 1 : 0);
    nBtn.style.transform = `scale(${1 - 0.06 * press})`;
    nBtn.style.boxShadow = `0 10px 30px rgba(10,34,241,${0.35 + 0.5 * press}), 0 0 0 ${6 * press}px rgba(156,200,255,.6)`;
    const sb = clamp(E.back(seg(t, A.el4 - 0.05, A.el4 + 0.25)));
    stampB._op = seg(t, A.el4 - 0.07, A.el4 + 0.02);
    stampB.style.transform = `rotate(-8deg) scale(${2.2 - 1.2 * sb})`;
    // sticky note and real website arrive on "resto" / "hablas"
    const pk = E.expo(seg(t, A.resto + 0.05, A.resto + 0.6));
    polar.style.opacity = pk; polar.style.transform = `translateY(${(1 - pk) * 80}px) rotate(${-5 + (1 - pk) * -8}deg)`;
    const qk = E.expo(seg(t, A.hablas - 0.2, A.hablas + 0.35));
    note.style.opacity = qk; note.style.transform = `translateY(${(1 - qk) * 80}px) rotate(${4 + (1 - qk) * 8}deg)`;
  }
});

// ---------- 4. foreground and light: green desk lamp, blinds and rain ----------
let lamp, blinds, rain = [];
Reel.scene({
  name: 'luz', z: 50,
  build(root) {
    blinds = el('div', 'blinds', root);
    for (let i = 0; i < 9; i++) { const b = el('i', 'slat', blinds); css(b, { top: i * 150 + 'px' }); }
    const rr = rng(7);
    for (let i = 0; i < 16; i++) {
      const d = el('i', 'rain', root);
      css(d, { left: 560 + rr() * 520 + 'px', top: rr() * 1900 + 'px', height: 60 + rr() * 140 + 'px' });
      rain.push({ d, v: 200 + rr() * 260, y0: rr() * 1900 });
    }
    lamp = el('div', 'lamp', root);
    el('div', 'shade', lamp); el('div', 'rim', lamp); el('div', 'bulb', lamp);
  },
  update(t) {
    const on = t < 0.12 ? 0.35 : (t < 0.2 ? 0.7 : (t < 0.26 ? 0.5 : 1));
    lamp.querySelector('.bulb').style.opacity = on;
    lamp.style.transform = `translate(${Math.sin(t * 0.37) * -10}px,${Math.cos(t * 0.29) * -6}px)`;
    blinds.style.transform = `rotate(-24deg) translateX(${Math.sin(t * 0.5) * 12}px)`;
    blinds.style.opacity = 0.9 * on;
    rain.forEach(p => { p.d.style.transform = `translateY(${((p.y0 + t * p.v) % 2100) - 200}px) rotate(-24deg)`; });
  }
});

// ---------- 5. safe zones: board text fades out before it reaches the edges ----------
// The camera moves over a board full of paper; any text that drifts into the top or
// bottom fifth (covered by Instagram) or towards the sides fades out first.
let zoneTxt = [];
Reel.scene({
  name: 'zonas', z: 0,
  build() { },
  update(t) {
    if (!zoneTxt.length) zoneTxt = [...document.querySelectorAll('.world .txt')];
    zoneTxt.forEach(e => {
      const base = e._op != null ? e._op : 1;
      e.style.opacity = base;
      const r = e.getBoundingClientRect();
      if (r.width < 1) return;
      const over = Math.max(384 + 4 - r.top, r.bottom - 1536 + 4, 22 - r.left, r.right - 1058);
      e.style.opacity = base * clamp(-over / 70);
    });
  }
});

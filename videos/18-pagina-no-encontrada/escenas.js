// =====================================================================
//  18 · Página no encontrada
//  Mundo: interior de un ascensor antiguo: nogal, latón cepillado, luz cálida
//  de techo, puerta con reja plegable y el hueco del ascensor detrás.
//  Pieza protagonista: botonera de latón (cada botón, una página del menú) con
//  un indicador de paletas que caen (Piezas.Paletas, nueva en el motor).
// =====================================================================

const A = {
  pulso: W(1, 'pulsó').start, pide: W(1, 'Pide').start, pag: W(1, 'Página').start, enc: W(1, 'encontrada').start,
  l2: L(2).start, enlace: W(2, 'enlace').start, borrada: W(2, 'borrada').start,
  nadie: W(2, 'nadie').start, tu: W(2, 'tú').start, nunca: W(2, 'nunca').start, propia: W(2, 'propia').start, l2end: L(2).end,
  l3: L(3).start, fallo: W(3, 'fallo').start, piensa: W(3, 'piensa').start, negocio: W(3, 'negocio').start, cerrado: W(3, 'cerrado').start,
  poreso: W(4, 'Por').start, web: W(4, 'web').start, cada: W(4, 'cada').start, rompe: W(4, 'rompe').start,
  fix: W(4, 'te').start, gratis: W(4, 'gratis').start,
  cta: CTA.start,
};
// the test sweep: one button every 0.3 s from "web"
A.t3 = A.web + 0.05; A.t2 = A.t3 + 0.32; A.t1 = A.t2 + 0.32; A.t0 = A.t1 + 0.32;
A.ride = A.fix + 0.25; A.arrive = A.ride + 0.6; A.open = A.arrive + 0.05;
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- music and sound marks ----------
Reel.section(0, A.l2 - 0.3, 'tension');
Reel.section(A.l2 - 0.3, A.l3 - 0.3, 'pulso');
Reel.section(A.l3 - 0.3, A.poreso - 0.2, 'calma');
Reel.section(A.poreso - 0.2, CTA.end + 0.35, 'claro');
Reel.hit(A.pulso, 'click', 1.1);
Reel.hit(A.pag, 'tick'); Reel.hit(A.pag + 0.12, 'tick', 0.7); Reel.hit(A.pag + 0.24, 'tick', 0.6);
Reel.hit(A.enc, 'thud', 0.9);
Reel.hit(A.l2 - 0.5, 'whoosh_rev');
Reel.hit(A.borrada, 'whoosh', 0.7);
[A.nadie + 0.2, A.nadie + 0.55, A.nadie + 0.9].forEach(t => Reel.hit(t, 'click', 0.6));
Reel.hit(A.nunca, 'knock');
Reel.hit(A.l3 - 0.4, 'whoosh');
Reel.hit(A.cerrado, 'thud', 0.9);
Reel.hit(A.poreso, 'rise', 0.7);
[A.t3, A.t1, A.t0].forEach(t => Reel.hit(t, 'tick'));
Reel.hit(A.t2, 'knock', 0.8);
Reel.hit(A.rompe, 'knock', 0.7);
Reel.hit(A.fix, 'click', 1.1); Reel.hit(A.fix + 0.05, 'pluck');
Reel.hit(A.arrive, 'pluck', 1.2);
Reel.hit(A.open, 'whoosh_rev', 0.8);
Reel.hit(A.cta - 0.3, 'rise');

// ---------- camera (world coords, transform-origin 0 0) ----------
// screen = world * s + (x, y)
const CAM = [
  [-9, 1.9, -1075, -550],              // macro: indicator and buttons
  [A.l2 - 0.6, 1.0, 0, -10],           // wide: gate on the left, panel on the right
  [A.l3 - 0.5, 1.35, 54, -400],        // close to the gate
  [A.poreso - 0.1, 1.0, 0, -10],       // wide again for the test
  [A.arrive - 0.2, 1.22, 101, -240],   // into the open gate
];
function cam(t) {
  let s = CAM[0][1], x = CAM[0][2], y = CAM[0][3];
  for (let i = 1; i < CAM.length; i++) {
    const k = E.io(seg(t, CAM[i][0], CAM[i][0] + 1.0));
    s = lerp(s, CAM[i][1], k); x = lerp(x, CAM[i][2], k); y = lerp(y, CAM[i][3], k);
  }
  // slow push during the hook
  const p = 0.06 * seg(t, 0, A.l2 - 0.6) * (1 - E.io(seg(t, A.l2 - 0.6, A.l2 + 0.4)));
  return { s: s + p, x: x - p * 850, y: y - p * 700 };
}
const SCR = (wx, wy, c) => [wx * c.s + c.x, wy * c.s + c.y];

// panel geometry (world)
const BTN = { x: 762, rows: { 3: 760, 2: 900, 1: 1040, 0: 1180 }, r: 52 };
const NAMES = { 3: 'CONTACTO', 2: 'PIDE CITA', 1: 'SERVICIOS', 0: 'INICIO' };
const GATE = { x: 70, y: 450, w: 580, h: 1000 };

let montag, world, lightDim, flap, buttons = {}, strip, lattice, stencil, paint, landing, mon, ring, beam, shake;
Reel.scene({
  name: 'ascensor', z: 1,
  build(root) {
    world = el('div', 'world', root);
    // walnut wall, ceiling light, handrail
    el('div', 'wall', world); el('div', 'ceil', world); el('div', 'lampGlow', world);
    el('div', 'trim tr1', world); el('div', 'trim tr2', world);
    // the gate opening: shaft strip (landing on top, shaft below), lattice in front
    const gate = el('div', 'gate', world);
    css(gate, { left: GATE.x + 'px', top: GATE.y + 'px', width: GATE.w + 'px', height: GATE.h + 'px' });
    const hole = el('div', 'hole', gate);
    strip = el('div', 'strip', hole);
    landing = el('div', 'landing', strip);
    el('div', 'lwall', landing); el('div', 'sconce sc1', landing); el('div', 'sconce sc2', landing); el('div', 'lfloor', landing);
    mon = el('div', 'mon', landing);
    const img = el('img', '', mon); img.src = ASSET(Piezas.WEBS.barber.escritorio);
    ring = el('div', 'ring', mon);
    montag = el('div', 'montag txt', landing, 'WEB DE SABERIUM · THE BARBER KINGDOM');
    el('div', 'slab', strip);
    const shaft = el('div', 'shaft', strip);
    el('div', 'rail r1', shaft); el('div', 'rail r2', shaft); el('div', 'cable', shaft);
    stencil = el('div', 'stencil', shaft, '2');
    paint = el('div', 'paint', shaft);
    el('div', 'slab2', shaft);
    lattice = el('div', 'lattice', gate);
    lattice.innerHTML = latticeSVG(GATE.w, GATE.h);
    el('div', 'gframe', gate);
    // the brass panel
    const pan = el('div', 'panel', world);
    ['s1', 's2', 's3', 's4'].forEach(c => el('i', 'screw ' + c, pan));
    const win = el('div', 'win', pan);
    flap = Piezas.Paletas(win, { x: 22, y: 18, n: 3, w: 68, h: 104, gap: 8 });
    Object.keys(NAMES).forEach(n => {
      const y = BTN.rows[n] - 450;
      const b = el('div', 'btn', pan); css(b, { left: BTN.x - 690 - BTN.r + 'px', top: y - BTN.r + 'px' });
      const disc = el('div', 'disc', b); const glow = el('div', 'bglow', b);
      el('div', 'num', disc, n);
      const plate = el('div', 'plate', pan); css(plate, { top: y - 26 + 'px' });
      el('div', 'pl txt', plate, NAMES[n]);
      buttons[n] = { b, disc, glow, plate, pl: plate.querySelector('.pl') };
    });
    el('div', 'grille', pan); el('div', 'key', pan);
    beam = el('div', 'beam', world);
    lightDim = el('div', 'dim', root);
  },
  update(t) {
    const c = cam(t);
    // the cab shakes a little when the dead button is pressed and when it stops
    const sh = Math.sin(t * 60) * 5 * (1 - seg(t, A.enc, A.enc + 0.5)) * (t > A.enc ? 1 : 0)
      + Math.sin(t * 50) * 4 * (1 - seg(t, A.arrive, A.arrive + 0.45)) * (t > A.arrive ? 1 : 0);
    world.style.transform = `translate(${c.x}px,${c.y + sh}px) scale(${c.s})`;

    // indicator: what each moment says
    flap.update(t, [[-9, ' 1 '], [0.35, ' - '], [A.pag, '404'], [A.poreso + 0.2, ' 1 '],
      [A.t3, ' 3 '], [A.t2, '404'], [A.t1, ' 1 '], [A.t0, ' 0 '], [A.rompe, '404'], [A.fix, ' 2 ']]);
    const amber = (t >= A.pag + 0.3 && t < A.poreso + 0.2) || (t >= A.t2 + 0.2 && t < A.t1) || (t >= A.rompe + 0.2 && t < A.fix);
    flap.el.classList.toggle('amber', amber);

    // buttons: lit (blue), amber (fault) or off
    const lit = { 0: 0, 1: 0, 2: 0, 3: 0 }, amb = { 0: 0, 1: 0, 2: 0, 3: 0 };
    // hook: 2 already pressed; goes out when he decides it's broken
    lit[2] = 1 - seg(t, A.l3 + 0.1, A.l3 + 0.4);
    // the owner uses the others, never the 2
    [3, 1, 0].forEach((n, i) => { const t0 = A.nadie + 0.2 + i * 0.35; lit[n] = Math.max(lit[n], inout(t, t0, A.l2end + 0.6, 0.1, 0.4)); });
    lit[2] *= 1 - inout(t, A.nadie, A.l2end + 0.6, 0.2, 0.3) * 0.85;
    // test sweep
    [[3, A.t3], [1, A.t1], [0, A.t0]].forEach(([n, t0]) => { lit[n] = Math.max(lit[n], inout(t, t0, A.arrive + 0.4, 0.08, 0.5)); });
    amb[2] = inout(t, A.t2, A.fix, 0.08, 0.1) * (t > A.rompe && t < A.rompe + 0.6 ? 0.55 + 0.45 * Math.cos((t - A.rompe) * 22) : 1);
    lit[2] = Math.max(lit[2], seg(t, A.fix, A.fix + 0.12));
    const press = n => (n == 2 ? (1 - seg(t, A.pulso + 0.12, A.pulso + 0.35)) * seg(t, A.pulso - 0.05, A.pulso + 0.05) + 0.6 * (t < A.l3 + 0.2 ? 1 : 0) + seg(t, A.fix - 0.1, A.fix) * (1 - seg(t, A.fix + 0.15, A.fix + 0.35)) : 0);
    Object.keys(buttons).forEach(n => {
      const q = buttons[n];
      const L1 = clamp(lit[n]), Am = clamp(amb[n]);
      q.disc.style.background = Am > 0.05
        ? `radial-gradient(circle at 45% 40%,#fff3d6,rgba(255,181,71,${Am}) 55%,#c0791c)`
        : `radial-gradient(circle at 45% 40%,${L1 > 0.05 ? `rgba(235,245,255,${0.5 + 0.5 * L1})` : '#f3ead6'},${L1 > 0.05 ? `rgba(156,200,255,${L1})` : '#d9ccb0'} 60%,${L1 > 0.05 ? '#5f8fe0' : '#a8987a'})`;
      q.glow.style.opacity = Math.max(L1, Am);
      q.glow.style.background = Am > L1 ? 'radial-gradient(circle,rgba(255,181,71,.65),rgba(255,140,40,.15) 50%,transparent 70%)' : '';
      const p = clamp(press(n));
      q.disc.style.transform = `scale(${1 - 0.05 * p})`;
      q.disc.style.boxShadow = `inset 0 ${3 + 6 * p}px ${8 + 6 * p}px rgba(60,40,10,${0.35 + 0.3 * p}),0 0 ${30 * Math.max(L1, Am)}px rgba(${Am > L1 ? '255,181,71' : '156,200,255'},${0.8 * Math.max(L1, Am)})`;
      q.disc.querySelector('.num').style.color = (L1 > 0.5 || Am > 0.5) ? '#04051C' : '#5a4a2e';
    });

    // the shaft: stencil "2" painted over on "borrada"
    const pk = E.io(seg(t, A.borrada - 0.05, A.borrada + 0.55));
    paint.style.clipPath = `inset(0 ${(1 - pk) * 100}% 0 0)`;
    // ride: the landing slides down into the opening
    const rk = E.io(seg(t, A.ride, A.arrive));
    strip.style.transform = `translateY(${lerp(-GATE.h - 60, 0, rk)}px)`;
    // the gate folds to the left
    const ok = E.io(seg(t, A.open, A.open + 0.8));
    lattice.style.transform = `scaleX(${1 - 0.86 * ok})`;
    // reserve button ring on the real site
    const rg = seg(t, A.open + 0.6, A.open + 1.4);
    ring.style.opacity = t > A.open + 0.6 ? 1 - rg * 0.6 : 0;
    ring.style.transform = `scale(${1 + 0.5 * rg})`;
    montag.style.opacity = E.io(seg(t, A.open + 0.3, A.open + 0.8));
    // lower plates sit under the captions in the macro: they appear when the camera pulls back
    [0, 1].forEach(n => buttons[n].pl.style.opacity = E.io(seg(t, A.l2 - 0.2, A.l2 + 0.3)));
    mon.style.filter = `brightness(${0.4 + 0.6 * E.io(seg(t, A.arrive - 0.2, A.open + 0.4))})`;
    // test beam: a torch light runs down the panel
    const bk = inout(t, A.t3 - 0.2, A.t0 + 0.25, 0.15, 0.3);
    const by = lerp(BTN.rows[3], BTN.rows[0], E.io(seg(t, A.t3 - 0.05, A.t0)));
    beam.style.opacity = bk; css(beam, { left: BTN.x - 170 + 'px', top: by - 170 + 'px' });

    // cab light: dims on "cerrado", back on "Por eso"; a bit darker while he doubts
    const d = 0.25 * inout(t, A.l3 - 0.2, A.poreso, 0.6, 0.5) + 0.35 * inout(t, A.cerrado, A.poreso, 0.12, 0.6);
    lightDim.style.opacity = d;
  }
});

function latticeSVG(w, h) {
  const n = 8, cw = w / n, rows = 7, rh = h / rows;
  let p = '';
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < rows; j++) {
      const x = i * cw, y = j * rh;
      p += `M${x} ${y} L${x + cw} ${y + rh} M${x + cw} ${y} L${x} ${y + rh} `;
    }
  }
  let posts = '';
  for (let i = 0; i <= n; i++) posts += `<rect x="${i * cw - 5}" y="0" width="10" height="${h}" fill="url(#brassV)"/>`;
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">
    <defs><linearGradient id="brassV" x1="0" x2="1"><stop offset="0" stop-color="#5a3a10"/><stop offset=".45" stop-color="#f1d08a"/><stop offset="1" stop-color="#6b4612"/></linearGradient></defs>
    <path d="${p}" stroke="#000" stroke-opacity=".45" stroke-width="9" fill="none" vector-effect="non-scaling-stroke" transform="translate(4,6)"/>
    <path d="${p}" stroke="#c99a4a" stroke-width="7" fill="none" vector-effect="non-scaling-stroke"/>
    <path d="${p}" stroke="#ffe6a8" stroke-opacity=".55" stroke-width="2" fill="none" vector-effect="non-scaling-stroke"/>
    ${posts}</svg>`;
}

// ---------- overlay labels (screen coordinates, follow the camera) ----------
let tag404, link, linkSvg, tagBorr, ring2, tagNunca, q1, q2, okTags = {};
Reel.scene({
  name: 'etiquetas', z: 40,
  build(root) {
    tag404 = el('div', 'tg amberT glass txt', root, '/pide-cita → 404');
    link = el('div', 'link', root);
    linkSvg = link; link.innerHTML = '<svg width="1080" height="1920"><path id="lk" d="" fill="none" stroke="#9CC8FF" stroke-width="4" stroke-dasharray="14 12" stroke-linecap="round"/><circle id="lkd" r="9" fill="#9CC8FF"/></svg>';
    tagBorr = el('div', 'tg glass txt', root, 'PÁGINA BORRADA · HACE MESES');
    ring2 = el('div', 'ring2', root);
    tagNunca = el('div', 'tg glass txt', root, 'EL ÚNICO QUE NUNCA PULSAS');
    q1 = el('div', 'q glass txt', root, '¿Ya no dan citas?');
    q2 = el('div', 'q glass txt', root, '¿Han cerrado?');
    [3, 2, 1, 0].forEach(n => { okTags[n] = el('div', 'ok glass txt', root, 'OK'); });
    okTags.f = el('div', 'ok amberT glass txt', root, '404');
  },
  update(t) {
    const c = cam(t);
    // hook tag under the indicator
    const k1 = inout(t, A.pag + 0.3, A.l2 - 0.7, 0.4, 0.3, E.expo);
    css(tag404, { left: '318px', top: '716px', opacity: k1, transform: `translateY(${(1 - k1) * 20}px)` });
    // link from button 2 to the shaft
    const lk = inout(t, A.enlace, A.l2end + 0.2, 0.7, 0.4);
    const [bx, by] = SCR(BTN.x - BTN.r - 10, BTN.rows[2], c), [sx, sy] = SCR(360, 760, c);
    const p = linkSvg.querySelector('#lk'), dt = linkSvg.querySelector('#lkd');
    const draw = E.io(seg(t, A.enlace, A.enlace + 0.8));
    const ex = lerp(bx, sx, draw), ey = lerp(by, sy, draw);
    p.setAttribute('d', `M${bx} ${by} Q${(bx + ex) / 2} ${Math.min(by, ey) - 120 * draw} ${ex} ${ey}`);
    dt.setAttribute('cx', ex); dt.setAttribute('cy', ey);
    link.style.opacity = lk;
    // "borrada" tag over the shaft
    const k2 = inout(t, A.borrada + 0.2, A.l2end + 0.4, 0.4, 0.4, E.expo);
    css(tagBorr, { left: '92px', top: '560px', opacity: k2, transform: `translateY(${(1 - k2) * 20}px)` });
    // dashed ring round button 2 + "never" tag
    const k3 = inout(t, A.nunca, A.l2end + 0.5, 0.35, 0.4, E.expo);
    const [rx, ry] = SCR(BTN.x, BTN.rows[2], c); const rr = (BTN.r + 22) * c.s;
    css(ring2, { left: rx - rr + 'px', top: ry - rr + 'px', width: rr * 2 + 'px', height: rr * 2 + 'px', opacity: k3, transform: `scale(${1.3 - 0.3 * k3}) rotate(${t * 20}deg)` });
    css(tagNunca, { left: '92px', top: '1010px', opacity: k3, transform: `translateX(${(1 - k3) * -40}px)` });
    // doubts, in the glass in front of the shaft
    const kq1 = inout(t, A.piensa - 0.1, A.poreso - 0.3, 0.5, 0.4, E.expo);
    const kq2 = inout(t, A.negocio - 0.1, A.poreso - 0.3, 0.5, 0.4, E.expo);
    css(q1, { left: '150px', top: '600px', opacity: kq1, filter: `blur(${(1 - kq1) * 8}px)`, transform: `translateY(${(1 - kq1) * 30 + Math.sin(t * 1.3) * 4}px)` });
    css(q2, { left: '250px', top: '820px', opacity: kq2, filter: `blur(${(1 - kq2) * 8}px)`, transform: `translateY(${(1 - kq2) * 30 + Math.sin(t * 1.1 + 1) * 4}px)` });
    // test results next to each button
    const show = (e, n, t0, t1) => {
      const k = inout(t, t0, t1, 0.25, 0.3, E.expo);
      const [x, y] = SCR(BTN.x - BTN.r, BTN.rows[n], c);
      css(e, { left: x - 150 + 'px', top: y - 30 + 'px', opacity: k, transform: `translateX(${(1 - k) * 30}px) scale(${0.9 + 0.1 * k})` });
    };
    show(okTags[3], 3, A.t3, A.ride); show(okTags[1], 1, A.t1, A.ride); show(okTags[0], 0, A.t0, A.ride);
    show(okTags.f, 2, A.t2, A.fix); show(okTags[2], 2, A.fix, A.ride);
  }
});

// =====================================================================
//  13 · Solo hablas tú
//  Mundo: recibidor de un negocio a última hora de la tarde (18:40), luz
//  dorada de ventana, zócalo de madera, puerta de cristal esmerilado.
//  Pieza protagonista: libro de firmas abierto sobre un atril, pluma y sello.
//  Ninguna opinión es legible: las firmas son trazos y las tarjetas, barras.
// =====================================================================

const A = {
  hook: L(1).start,
  web0: W(1, 'web').start, nadie: W(1, 'nadie.').start,
  solo: L(2).start, tu: W(2, 'tú,').start,
  pal: W(2, 'palabras').start,
  s1: W(2, '«calidad»,').start, s2: W(2, '«confianza»,').start, s3: W(2, '«trato').start,
  l3: L(3).start, conoce: W(3, 'conoce').start, otro: W(3, 'otro').start, cli: W(3, 'cliente').start,
  dices: W(3, 'dices').start, mismo: W(3, 'mismo.').start,
  web: L(4).start, opi: W(4, 'opiniones').start, reales: W(4, 'reales,').start,
  nombre: W(4, 'nombre').start, permiso: W(4, 'permiso,').start,
  fotos: W(4, 'fotos').start, term: W(4, 'terminados.').start,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- music and sound marks ----------
Reel.section(0, A.solo - 0.3, 'tension');
Reel.section(A.solo - 0.3, A.web - 0.4, 'pulso');
Reel.section(A.web - 0.4, CTA.end + 0.35, 'claro');
Reel.hit(A.web0, 'whoosh_rev', 0.6);
Reel.hit(A.nadie + 0.1, 'tick');
Reel.hit(A.solo, 'hit', 0.7);
[A.s1, A.s2, A.s3].forEach(t => Reel.hit(t, 'thud'));
Reel.hit(A.l3 - 0.15, 'whoosh');
Reel.hit(A.cli, 'pluck');
Reel.hit(A.mismo, 'knock');
Reel.hit(A.web - 0.1, 'hit');
Reel.hit(A.opi, 'pluck'); Reel.hit(A.reales, 'pluck');
Reel.hit(A.permiso, 'thud');
Reel.hit(A.fotos, 'whoosh');
Reel.hit(A.cta - 0.3, 'rise');

// ---------- helpers ----------
const NS = 'http://www.w3.org/2000/svg';
function svgEl(tag, attrs, parent) {
  const e = document.createElementNS(NS, tag);
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (parent) parent.appendChild(e); return e;
}
// an illegible handwritten signature: loops and a tail, in one stroke
function firma(r, x0, y0, w) {
  let d = `M${x0} ${y0 + 6}`; let x = x0;
  const n = 4 + Math.floor(r() * 4);
  const step = w * 0.8 / n;
  d += ` C${x + 8} ${y0 - 26} ${x + 22} ${y0 - 30} ${x + 18} ${y0 + 4}`; x += 18;
  for (let i = 0; i < n; i++) {
    const h = 10 + r() * 22, s = step * (0.7 + r() * 0.6);
    d += ` C${x + s * 0.2} ${y0 - h} ${x + s * 0.9} ${y0 - h} ${x + s * 0.5} ${y0 + 2}`;
    d += ` S${x + s * 0.8} ${y0 + 10} ${x + s} ${y0 - 2}`;
    x += s;
  }
  d += ` C${x + 30} ${y0 - 14} ${x0 + w * 0.3} ${y0 + 22} ${x0 + w * 0.15} ${y0 + 14}`;
  return d;
}

// ---------- the hall: wall, wainscot, frosted door, window light, dust ----------
let hall, motes = [];
Reel.scene({
  name: 'recibidor', z: 1,
  build(root) {
    const r = rng(13);
    hall = el('div', 'hall', root);
    el('div', 'wall', hall);
    const door = el('div', 'door', hall); el('div', 'pane', door); el('div', 'handle', door);
    el('div', 'wains', hall);
    for (let i = 0; i < 6; i++) { const p = el('div', 'panel', hall); p.style.left = 20 + i * 205 + 'px'; }
    el('div', 'coat', hall); el('div', 'plant', hall);
    el('div', 'shaft s1', hall); el('div', 'shaft s2', hall);
    el('div', 'floorglow', hall);
    const dust = el('div', 'dust', hall);
    for (let i = 0; i < 46; i++) {
      const d = el('i', '', dust); const s = 3 + r() * 7;
      css(d, { left: 380 + r() * 760 + 'px', top: r() * 1700 + 'px', width: s + 'px', height: s + 'px', opacity: .25 + r() * .55 });
      motes.push({ d, sx: (r() - .5) * 14, sy: -6 - r() * 14, ph: r() * 6 });
    }
  },
  update(t) {
    const k = E.io(seg(t, A.web - 0.3, A.web + 0.6));
    hall.style.transform = `translate(${Math.sin(t * .21) * 10}px,${Math.cos(t * .16) * 8}px) scale(${1.03 + 0.04 * k})`;
    hall.style.filter = `blur(${k * 7}px) brightness(${1 - 0.35 * k})`;
    motes.forEach(m => m.d.style.transform = `translate(${m.sx * t + Math.sin(t + m.ph) * 8}px,${m.sy * t}px)`);
  }
});

// ---------- the guest book on its lectern ----------
let book, pageL, pageR, dimL, glowR, stamps = [], sigs = [], tagL, tagR, counter, pen, drop, stamp, quoteBubbles = [];
const BX = 40, BY = 545, BW = 1000, BH = 680;
const IMPR = [
  { txt: 'CALIDAD', x: 250, y: 236, rot: -5 },
  { txt: 'CONFIANZA', x: 262, y: 372, rot: 3 },
  { txt: 'TRATO CERCANO', x: 246, y: 510, rot: -2.5 },
];
Reel.scene({
  name: 'libro', z: 20,
  build(root) {
    const r = rng(41);
    el('div', 'lectern', root);
    book = el('div', 'book', root);
    css(book, { left: BX + 'px', top: BY + 'px', width: BW + 'px', height: BH + 'px' });
    el('div', 'cover', book);
    pageL = el('div', 'page left', book); pageR = el('div', 'page right', book);
    [pageL, pageR].forEach(p => { for (let i = 0; i < 10; i++) { const l = el('i', 'rule', p); l.style.top = 150 + i * 50 + 'px'; } });
    el('div', 'head txt', pageL, 'Libro de visitas');
    el('div', 'folio txt', pageL, '— 1 —');
    el('div', 'gutter', book);
    el('div', 'ribbon', book);
    // stamped words (left page)
    IMPR.forEach(s => {
      const d = el('div', 'impr txt', pageL, s.txt);
      css(d, { left: s.x + 'px', top: s.y + 'px' });
      stamps.push({ d, s });
    });
    dimL = el('div', 'dim', pageL);
    // signatures of other clients (right page): illegible strokes
    const sv = svgEl('svg', { width: 500, height: 680, viewBox: '0 0 500 680' }, pageR);
    for (let i = 0; i < 9; i++) {
      const x0 = 40 + r() * 70, y0 = 190 + i * 50, w = 230 + r() * 160;
      const p = svgEl('path', { d: firma(r, x0, y0, w), fill: 'none', stroke: i % 3 === 1 ? '#1a3bb8' : '#1b2148', 'stroke-width': 3.6, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, sv);
      const len = p.getTotalLength(); p.style.strokeDasharray = len; p.style.strokeDashoffset = len;
      sigs.push({ p, len });
    }
    glowR = el('div', 'glowR', pageR);
    // tags over each page
    tagL = el('div', 'tag glass', root); el('div', 'lab txt', tagL, 'LO QUE DICES TÚ');
    tagR = el('div', 'tag glass', root); el('div', 'lab txt', tagR, 'LO QUE DICEN OTROS');
    css(tagL, { left: '80px', top: '420px' }); css(tagR, { left: '580px', top: '420px' });
    // counter of opinions on your web (hook)
    // the fountain pen, hovering over the empty page
    pen = el('div', 'pen', root);
    pen.innerHTML = `<svg width="120" height="640" viewBox="0 0 120 640">
      <defs><linearGradient id="pb" x1="0" x2="1"><stop offset="0" stop-color="#0b0d22"/><stop offset=".35" stop-color="#3a4170"/><stop offset=".55" stop-color="#11142e"/><stop offset="1" stop-color="#05060f"/></linearGradient>
      <linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="#8a6a2a"/><stop offset=".4" stop-color="#f3d58a"/><stop offset="1" stop-color="#7a5a20"/></linearGradient></defs>
      <rect x="34" y="0" width="52" height="300" rx="24" fill="url(#pb)"/>
      <rect x="34" y="292" width="52" height="22" fill="url(#pg)"/>
      <rect x="38" y="314" width="44" height="170" rx="6" fill="url(#pb)"/>
      <rect x="82" y="40" width="8" height="190" rx="4" fill="url(#pg)"/>
      <path d="M40 484 L80 484 L72 540 L60 628 L48 540 Z" fill="url(#pg)"/>
      <path d="M60 520 L60 626" stroke="#4a3510" stroke-width="2"/><circle cx="60" cy="520" r="5" fill="#4a3510"/>
    </svg>`;
    drop = el('div', 'drop', root);
    counter = el('div', 'count glass', root);
    el('div', 'lab txt', counter, 'OPINIONES EN TU WEB'); el('div', 'num txt', counter, '0');
    // the rubber stamp
    stamp = el('div', 'stamp', root);
    el('div', 'knob', stamp); el('div', 'neck', stamp); el('div', 'block', stamp); el('div', 'rubber', stamp);
    // what clients say elsewhere: warm bubbles that drift away (no words)
    for (let i = 0; i < 6; i++) {
      const b = el('div', 'qb', root);
      b.innerHTML = '<svg width="70" height="50" viewBox="0 0 70 50"><path d="M6 44 C6 22 14 8 30 4 L32 10 C22 14 18 22 18 28 L30 28 L30 46 Z M40 44 C40 22 48 8 64 4 L66 10 C56 14 52 22 52 28 L64 28 L64 46 Z" fill="#04051C" opacity=".75"/></svg>';
      const big = i % 2 === 0;
      css(b, { width: (big ? 220 : 170) + 'px', height: (big ? 120 : 96) + 'px' });
      quoteBubbles.push({ b, x: [70, 720, 160, 790, 420, 600][i], y0: [1020, 1100, 1200, 1260, 1320, 860][i], d: i * 0.12, rot: (r() - .5) * 10 });
    }
  },
  update(t) {
    // --- camera on the book: push into the left page for "solo hablas tú", back out for line 3, tilt like a scale on "mismo"
    const pin = E.io(seg(t, A.solo - 0.2, A.solo + 0.6));
    const pout = E.io(seg(t, A.l3 - 0.35, A.l3 + 0.35));
    const z = pin * (1 - pout);
    const tilt = E.back(seg(t, A.mismo - 0.1, A.mismo + 0.5)) * 2.4;
    const bob = Math.sin(t * .6) * 4;
    // --- line 4: the book sinks and dims, the right page flies off as the browser
    const wk = E.io(seg(t, A.web - 0.35, A.web + 0.55));
    book.style.transformOrigin = '290px 340px';
    book.style.transform = `translate(${z * 160}px,${z * -90 + bob + wk * 260}px) scale(${1 + z * 0.2 - wk * 0.12}) rotate(${tilt}deg)`;
    book.style.opacity = 1 - 0.85 * wk;
    $('.lectern').style.transform = `translateY(${wk * 260 + bob}px)`;
    $('.lectern').style.opacity = 1 - 0.85 * wk;
    pageR.style.opacity = 1 - E.in2(seg(t, A.web - 0.3, A.web + 0.1));

    // --- hook: the counter reads 0 on "en tu web"
    const ck = E.expo(seg(t, A.web0 - 0.1, A.web0 + 0.4));
    const co = E.in2(seg(t, A.solo - 0.4, A.solo));
    counter.style.opacity = ck * (1 - co);
    counter.style.transform = `translateY(${(1 - ck) * -30}px) scale(${1 + 0.06 * Math.max(0, Math.sin((t - A.nadie) * 9)) * (t > A.nadie && t < A.nadie + 0.35 ? 1 : 0)})`;

    // --- bubbles drift up past the book and leave on "en tu web"
    quoteBubbles.forEach((q, i) => {
      const k = E.expo(seg(t, -0.5 + q.d, 0.4 + q.d));
      const out = E.in2(seg(t, A.web0 - 0.2 + i * 0.05, A.nadie + 0.2 + i * 0.05));
      q.b.style.opacity = (0.35 + 0.6 * k) * (1 - out);
      q.b.style.transform = `translate(${q.x}px,${q.y0 - t * 70 - out * 500}px) rotate(${q.rot}deg) scale(${0.9 + 0.1 * k})`;
    });

    // --- the pen hovers, the drop trembles; the pen lifts away when the stamp comes
    const pg = E.in2(seg(t, A.tu, A.pal + 0.1));
    const hov = Math.sin(t * 2.1) * 6;
    pen.style.opacity = 1 - pg;
    pen.style.transform = `translate(${360 + pg * 400}px,${272 + hov - pg * 260}px) rotate(${24 + pg * 18}deg)`;
    const dk = (t % 1.6) / 1.6;
    drop.style.opacity = (1 - pg) * (0.4 + 0.6 * dk);
    drop.style.transform = `translate(${413}px,${272 + 632 + hov}px) scale(${0.6 + 0.6 * dk})`;

    // --- the stamp comes down three times
    const tt = [A.s1, A.s2, A.s3];
    let si = -1; tt.forEach((x, i) => { if (t > x - 0.6) si = i; });
    const sIn = E.expo(seg(t, A.pal, A.pal + 0.5));
    const sOut = E.in2(seg(t, A.s3 + 0.5, A.s3 + 1.0));
    if (si < 0) si = 0;
    const s = IMPR[si]; const t0 = tt[si];
    const press = t < t0 ? E.in2(seg(t, t0 - 0.22, t0)) : 1 - E.out(seg(t, t0 + 0.06, t0 + 0.4));
    // stamp position in stage coords follows the zoomed page
    const sc = 1 + z * 0.2;
    const ox = BX + 290 + z * 160, oy = BY + 340 + z * -90 + bob;
    const px = ox + (s.x - 290) * sc, py = oy + (s.y - 340) * sc;
    stamp.style.opacity = sIn * (1 - sOut);
    stamp.style.transform = `translate(${px - 160}px,${py - 330 - (1 - press) * 150 - (1 - sIn) * 300 - sOut * 300}px) rotate(${s.rot}deg) scaleY(${1 - 0.04 * (t > t0 && t < t0 + 0.08 ? 1 : 0)})`;
    stamps.forEach((q, i) => {
      const k = seg(t, tt[i], tt[i] + 0.05);
      const sh = t > tt[i] ? Math.sin((t - tt[i]) * 50) * 4 * (1 - seg(t, tt[i], tt[i] + 0.25)) : 0;
      q.d.style.opacity = k * (1 - 0.55 * E.io(seg(t, A.mismo - 0.1, A.mismo + 0.4)));
      q.d.style.transform = `translate(-50%,-50%) rotate(${q.s.rot}deg) scale(${1.08 - 0.08 * k}) translateX(${sh}px)`;
      q.d.style.filter = `grayscale(${E.io(seg(t, A.mismo - 0.1, A.mismo + 0.4))})`;
    });
    dimL.style.opacity = 0.75 * E.io(seg(t, A.mismo - 0.1, A.mismo + 0.4));

    // --- the right page fills with other clients' signatures
    sigs.forEach((g, i) => {
      const a = A.otro - 0.1 + i * 0.17;
      g.p.style.strokeDashoffset = g.len * (1 - E.io(seg(t, a, a + 0.5)));
    });
    glowR.style.opacity = E.io(seg(t, A.mismo - 0.1, A.mismo + 0.5));

    // --- tags over each page during line 3
    const tk = E.expo(seg(t, A.l3 - 0.1, A.l3 + 0.4));
    const tkr = E.expo(seg(t, A.otro - 0.2, A.otro + 0.3));
    const tko = E.in2(seg(t, A.web - 0.4, A.web));
    tagL.style.opacity = tk * (1 - tko) * (1 - 0.5 * E.io(seg(t, A.mismo - 0.1, A.mismo + 0.4)));
    tagL.style.transform = `translateY(${(1 - tk) * 24}px)`;
    tagR.style.opacity = tkr * (1 - tko);
    tagR.style.transform = `translateY(${(1 - tkr) * 24}px)`;
  }
});

// ---------- solution: the signed page becomes a real website; opinions and finished work ----------
let browser, bimg, cards = [], permisoChip, tiles = [], tileTag;
const BR = { x: 90, y: 420, w: 900, h: 530 };
Reel.scene({
  name: 'web', z: 30,
  build(root) {
    browser = el('div', 'browser', root);
    const bar = el('div', 'bbar', browser);
    for (let i = 0; i < 3; i++) { const d = el('i', 'dot', bar); d.style.left = 22 + i * 26 + 'px'; }
    el('div', 'url txt', bar, Piezas.WEBS.atlantis.url);
    const sc = el('div', 'bscreen', browser);
    bimg = el('img', '', sc); bimg.src = ASSET(Piezas.WEBS.atlantis.escritorio);
    el('div', 'paper', browser);
    // opinion cards: avatar, a highlighted name bar, illegible text bars
    [0, 1].forEach(i => {
      const c = el('div', 'opi glass', root);
      css(c, { left: '110px', top: (980 + i * 170) + 'px' });
      const av = el('div', 'av', c);
      av.innerHTML = '<svg width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="24" r="12" fill="#9CC8FF"/><path d="M10 58 C12 42 22 38 32 38 C42 38 52 42 54 58 Z" fill="#9CC8FF"/></svg>';
      const nm = el('div', 'nm', c); nm.style.width = (i ? 180 : 230) + 'px';
      el('div', 'nmtag txt', c, 'NOMBRE');
      [520, 470, i ? 300 : 380].forEach((w, j) => { const b = el('div', 'bar', c); css(b, { top: 92 + j * 22 + 'px', width: w + 'px' }); });
      el('div', 'qm', c, '<svg width="54" height="40" viewBox="0 0 70 50"><path d="M6 44 C6 22 14 8 30 4 L32 10 C22 14 18 22 18 28 L30 28 L30 46 Z M40 44 C40 22 48 8 64 4 L66 10 C56 14 52 22 52 28 L64 28 L64 46 Z" fill="#9CC8FF" opacity=".5"/></svg>');
      cards.push({ c, nm });
    });
    permisoChip = el('div', 'permiso txt', root, 'CON PERMISO');
    // photos of finished work, cropped from the real site
    const crops = [['62% 55%', '330%'], ['78% 70%', '420%'], ['40% 60%', '300%']];
    crops.forEach((cr, i) => {
      const tl = el('div', 'tile', root);
      css(tl, { left: 100 + i * 300 + 'px', top: '990px', backgroundImage: `url(${ASSET(Piezas.WEBS.atlantis.escritorio)})`, backgroundPosition: cr[0], backgroundSize: cr[1] });
      tiles.push(tl);
    });
    tileTag = el('div', 'tiletag glass', root); el('div', 'lab txt', tileTag, 'TRABAJOS TERMINADOS');
  },
  update(t) {
    // the right page (stage rect) grows into the browser
    const k = E.io(seg(t, A.web - 0.35, A.web + 0.55));
    const fromX = BX + 500, fromY = BY, fromW = 500, fromH = BH;
    const x = lerp(fromX, BR.x, k), y = lerp(fromY, BR.y, k), w = lerp(fromW, BR.w, k), h = lerp(fromH, BR.h, k);
    const out = E.in2(seg(t, A.cta - 0.5, A.cta));
    browser.style.opacity = seg(t, A.web - 0.35, A.web - 0.2) * (1 - out);
    css(browser, { left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px' });
    browser.querySelector('.paper').style.opacity = 1 - E.io(seg(t, A.web + 0.05, A.web + 0.5));
    bimg.style.transform = `translateY(${-mv(t, A.web + 0.6, 4.5, 0, 40, E.io)}px) scale(${1 + 0.03 * seg(t, A.web, A.cta)})`;

    // cards slide in on "opiniones" and "reales"; leave on "fotos"
    const cOut = E.in2(seg(t, A.fotos - 0.25, A.fotos + 0.2));
    [A.opi, A.reales].forEach((t0, i) => {
      const ck = E.expo(seg(t, t0 - 0.1, t0 + 0.4));
      cards[i].c.style.opacity = ck * (1 - cOut);
      cards[i].c.style.transform = `translateX(${(1 - ck) * 120 - cOut * 160}px)`;
      const nk = E.expo(seg(t, A.nombre - 0.05, A.nombre + 0.3));
      cards[i].nm.style.background = nk > 0.5 ? '#9CC8FF' : 'rgba(255,255,255,.75)';
      cards[i].nm.style.boxShadow = nk > 0.5 ? '0 0 22px rgba(156,200,255,.7)' : 'none';
      cards[i].c.querySelector('.nmtag').style.opacity = nk;
    });
    // the stamp returns: CON PERMISO lands on the first card
    const pk = seg(t, A.permiso, A.permiso + 0.06);
    const psh = t > A.permiso ? Math.sin((t - A.permiso) * 50) * 4 * (1 - seg(t, A.permiso, A.permiso + 0.25)) : 0;
    permisoChip.style.opacity = pk * (1 - cOut);
    permisoChip.style.transform = `rotate(-6deg) scale(${1.25 - 0.25 * E.out(seg(t, A.permiso, A.permiso + 0.12))}) translateX(${psh - cOut * 160}px)`;

    // finished work tiles fly out of the site
    tiles.forEach((tl, i) => {
      const a = A.fotos + i * 0.14;
      const tk = E.expo(seg(t, a, a + 0.5));
      tl.style.opacity = tk * (1 - out);
      tl.style.transform = `translate(${(1 - tk) * (450 - (100 + i * 300) - 130)}px,${(1 - tk) * -300}px) scale(${0.5 + 0.5 * tk}) rotate(${(i - 1) * 2 * tk}deg)`;
    });
    const gk = E.expo(seg(t, A.term - 0.1, A.term + 0.4));
    tileTag.style.opacity = gk * (1 - out);
    tileTag.style.transform = `translateY(${(1 - gk) * 20}px)`;
  }
});

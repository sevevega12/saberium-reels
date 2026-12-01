// =====================================================================
//  14 · Carta en PDF
//  Mundo: cocina de casa al anochecer (21:14), luz cálida de la campana,
//  ventana con el cielo de última hora, nevera con imanes, encimera de madera.
//  Pieza protagonista: el móvil en mano con una carta en PDF diminuta que los
//  dedos amplían y arrastran (toques dibujados como huellas de luz).
//  El restaurante y su web son inventados y genéricos: ningún negocio real.
// =====================================================================

const A = {
  casa: W(1, 'casa').start, cenar: W(1, 'cenar').start, no1: W(1, 'no').start, carta1: W(1, 'carta').start,
  busca: W(2, 'busca').start, web: W(2, 'web').start, pdf: W(2, 'PDF').start, impr: W(2, 'imprimir').start,
  letra: W(2, 'letra').start, dimi: W(2, 'diminuta').start, pagina: W(2, 'página').start,
  arr: W(2, 'arrastrar').start, lado1: W(2, 'lado').start, lado2: W(2, 'lado', 1).start, l2end: L(2).end,
  asi: L(3).start, tienes: W(3, 'tienes').start, cuanto: W(3, 'cuánto').start, costar: W(3, 'costar').start,
  noche: W(3, 'noche').start, contigo: W(3, 'contigo').start, l3end: L(3).end,
  sol: L(4).start, webS: W(4, 'web').start, movilS: W(4, 'móvil').start, ampliar: W(4, 'ampliar').start,
  plato1: W(4, 'plato').start, plato2: W(4, 'plato', 1).start, precios: W(4, 'precios').start,
  alerg: W(4, 'alérgenos').start, vista: W(4, 'vista').start, l4end: L(4).end,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// gestures on the PDF (each one is counted)
const G = {
  pinch1: -0.6, pinch2: A.no1 - 0.1, fit: A.busca - 0.3, pinch3: A.pagina - 0.25,
  d1: A.arr, d2: A.lado1 - 0.05, d3: A.lado2 - 0.05, d4: A.l2end + 0.1,
  zoom4: A.asi - 0.2, pan5: A.cuanto - 0.15,
};

// ---------- music and sound marks ----------
Reel.section(0, A.busca - 0.3, 'tension');
Reel.section(A.busca - 0.3, A.l3end, 'pulso');
Reel.section(A.l3end, A.sol - 0.3, 'calma');
Reel.section(A.sol - 0.3, CTA.end + 0.35, 'claro');
Reel.hit(0.05, 'tick', 0.6);
Reel.hit(G.pinch2, 'tick'); Reel.hit(A.pdf, 'knock'); Reel.hit(A.impr, 'knock');
Reel.hit(A.dimi, 'pluck');
Reel.hit(G.pinch3, 'tick');
[G.d1, G.d2, G.d3, G.d4].forEach((t, i) => Reel.hit(t, i % 2 ? 'whoosh_rev' : 'whoosh', 0.7));
Reel.hit(G.zoom4, 'tick'); Reel.hit(G.pan5, 'whoosh', 0.6);
Reel.hit(A.noche, 'click', 0.8);
Reel.hit(A.contigo, 'thud', 0.8);
Reel.hit(A.sol - 0.5, 'rise');
Reel.hit(A.sol + 0.35, 'hit');
Reel.hit(A.ampliar, 'tick');
[A.plato1, A.plato2 - 0.1, A.plato2 + 0.15].forEach(t => Reel.hit(t, 'pluck', 0.7));
Reel.hit(A.alerg, 'tick'); Reel.hit(A.alerg + 0.25, 'tick'); Reel.hit(A.alerg + 0.5, 'tick');

// ---------- the kitchen: dusk, warm hood light, window, fridge, wooden worktop ----------
let kit, hood, dim;
Reel.scene({
  name: 'cocina', z: 1,
  build(root) {
    const r = rng(14);
    kit = el('div', 'kit', root);
    el('div', 'wall', kit); el('div', 'tiles', kit);
    const win = el('div', 'win', kit); el('div', 'sky', win);
    const city = el('div', 'city', win);
    for (let i = 0; i < 9; i++) {
      const b = el('b', '', city); const w = 50 + r() * 70, h = 120 + r() * 260;
      css(b, { left: i * 46 - 20 + 'px', bottom: 0, width: w + 'px', height: h + 'px' });
      for (let j = 0; j < 10; j++) if (r() < .45) {
        const d = el('i', '', b); css(d, { left: 8 + Math.floor(r() * 4) * 12 + 'px', top: 12 + Math.floor(r() * (h / 22)) * 20 + 'px' });
      }
    }
    el('div', 'bars', win);
    el('div', 'shelf', kit);
    for (let i = 0; i < 4; i++) { const j = el('div', 'jar', kit); css(j, { left: 140 + i * 74 + 'px', height: 90 + r() * 50 + 'px' }); }
    const fr = el('div', 'fridge', kit);
    [['#d4523f', 40, 260], ['#e8b84a', 120, 330], ['#3f7fd4', 70, 470], ['#f2efe6', 30, 560]].forEach(([c, x, y], i) => {
      const m = el('i', i === 3 ? 'note' : 'mag', fr); css(m, { left: x + 'px', top: y + 'px', background: c });
    });
    hood = el('div', 'hood', kit); el('div', 'cone', kit);
    el('div', 'top', kit); el('div', 'edge', kit);
    el('div', 'mug', kit); el('div', 'board', kit);
    const bk = el('div', 'bokeh', kit);
    for (let i = 0; i < 14; i++) {
      const d = el('i', '', bk); const s = 40 + r() * 120;
      css(d, { left: r() * 1200 + 'px', top: 200 + r() * 1500 + 'px', width: s + 'px', height: s + 'px',
        background: `radial-gradient(circle,rgba(${r() < .65 ? '255,180,110' : '156,200,255'},${.08 + r() * .14}),transparent 70%)` });
    }
    dim = el('div', 'dim', root);
  },
  update(t) {
    kit.style.transform = `translate(${Math.sin(t * .21) * 12}px,${Math.cos(t * .16) * 8}px) scale(${1.04 + 0.025 * seg(t, 0, 30)})`;
    // "esa noche": the room goes darker; it comes back with the solution
    const d = inout(t, A.noche - 0.1, A.sol - 0.2, .8, .9);
    dim.style.opacity = 0.55 * d;
    hood.style.opacity = 1 - 0.5 * d;
  }
});

// ---------- the printed menu (A4, drawn in code) ----------
const MENU = [
  ['ENTRANTES', [['Croquetas caseras de jamón', '9,50'], ['Ensalada de tomate y ventresca', '12,00'], ['Pimientos de Padrón', '7,50'], ['Huevos rotos con chistorra', '11,00'], ['Calamares a la andaluza', '13,50']]],
  ['PRINCIPALES', [['Arroz meloso de setas', '16,50'], ['Merluza a la plancha', '18,00'], ['Carrillera al vino tinto', '17,50'], ['Secreto ibérico', '16,00'], ['Bacalao al pil pil', '19,00']]],
  ['POSTRES', [['Tarta de queso al horno', '6,50'], ['Flan de huevo', '5,00'], ['Torrija con helado', '6,00'], ['Arroz con leche', '5,50']]],
  ['BEBIDAS', [['Vino de la casa (copa)', '3,50'], ['Caña', '2,50'], ['Agua mineral', '2,00'], ['Café', '1,80']]],
];
function makePage(parent) {
  const pg = el('div', 'pg', parent);
  ['tl', 'tr', 'bl', 'br'].forEach(c => el('i', 'crop ' + c, pg));
  el('div', 'pt', pg, 'Carta'); el('div', 'ps', pg, 'OTOÑO · INVIERNO'); el('div', 'prule', pg);
  MENU.forEach(([sec, items], si) => {
    const col = si < 2 ? 0 : 1, x = col ? 660 : 110;
    const y0 = 380 + (si % 2) * 640;
    el('div', 'psec', pg, sec).style.cssText += `left:${x}px;top:${y0}px`;
    items.forEach(([n, p], i) => {
      const row = el('div', 'prow', pg); css(row, { left: x + 'px', top: y0 + 70 + i * 104 + 'px' });
      el('span', 'pn', row, n); el('span', 'pp', row, p);
      el('div', 'pd', row, 'Elaboración del día, según mercado');
    });
  });
  el('div', 'pf', pg, 'Alérgenos: consulte al personal de sala · IVA incluido · Pan y servicio 1,50');
  return pg;
}

// ---------- the phone: PDF viewer, lock screen and the menu inside the web ----------
const PH = { x: 250, y: 430, w: 620 };          // screen: 596 x 1309, starts at (262, 442)
const SC = { w: 596, cx: 298, cy: 520 };        // where the page centre sits on the screen
// zoom path of the PDF: [start, duration, scale, page point x, page point y]
const ZK = [
  [-9, 0, 0.62, 430, 760],
  [G.pinch1, 1.9, 1.08, 360, 560],
  [1.75, 0.5, 0.86, 400, 620],
  [G.pinch2, 0.9, 1.42, 300, 600],
  [G.fit, 0.6, 0.45, 620, 877],
  [G.pinch3, 0.55, 1.5, 330, 740],
  [G.d1, 0.4, 1.5, 920, 760],
  [G.d2, 0.4, 1.5, 320, 780],
  [G.d3, 0.4, 1.5, 920, 800],
  [G.d4, 0.4, 1.5, 330, 820],
  [G.zoom4, 0.6, 2.2, 280, 1100],
  [G.pan5, 0.6, 2.2, 470, 1160],
];
function zoomAt(t) {
  let s = ZK[0][2], x = ZK[0][3], y = ZK[0][4];
  for (let i = 1; i < ZK.length; i++) {
    const [t0, d, s1, x1, y1] = ZK[i]; const k = E.io(seg(t, t0, t0 + d));
    if (k <= 0) break;
    s = lerp(s, s1, k); x = lerp(x, x1, k); y = lerp(y, y1, k);
  }
  return { s, px: SC.cx - x * s, py: SC.cy - y * s };
}

const DISHES = [
  { n: 'Croquetas caseras de jamón', d: 'Seis unidades, bechamel de la casa', p: 9.5, a: ['gluten', 'lacteos', 'huevo'] },
  { n: 'Ensalada de tomate y ventresca', d: 'Tomate de temporada y cebolleta', p: 12, a: ['pescado'] },
  { n: 'Arroz meloso de setas', d: 'Para dos personas, 20 minutos', p: 16.5, a: ['lacteos', 'apio'] },
  { n: 'Tarta de queso al horno', d: 'Con frutos rojos', p: 6.5, a: ['gluten', 'lacteos', 'huevo'] },
];
const ICON = {
  gluten: ['Gluten', '<path d="M12 21V8" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/><g fill="currentColor"><ellipse cx="9" cy="9" rx="2" ry="3.2" transform="rotate(-30 9 9)"/><ellipse cx="15" cy="9" rx="2" ry="3.2" transform="rotate(30 15 9)"/><ellipse cx="9" cy="14" rx="2" ry="3.2" transform="rotate(-30 9 14)"/><ellipse cx="15" cy="14" rx="2" ry="3.2" transform="rotate(30 15 14)"/><ellipse cx="12" cy="4.5" rx="1.8" ry="2.8"/></g>'],
  lacteos: ['Lácteos', '<path d="M9 3h6v3l2 3v11a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1V9l2-3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M7.5 12h9v8h-9z" fill="currentColor"/>'],
  huevo: ['Huevo', '<path d="M12 3c3.6 0 6.5 6 6.5 10a6.5 6.5 0 0 1-13 0C5.5 9 8.4 3 12 3z" fill="currentColor"/>'],
  pescado: ['Pescado', '<path d="M3 12c3-5 9-6 13-2l4-3v10l-4-3c-4 4-10 3-13-2z" fill="currentColor"/><circle cx="8" cy="11" r="1.2" fill="#efe8db"/>'],
  apio: ['Apio', '<path d="M12 21V9M12 13l-4-4M12 11l4-4" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round"/><circle cx="8" cy="7" r="2.6" fill="currentColor"/><circle cx="16" cy="6" r="2.6" fill="currentColor"/><circle cx="12" cy="5" r="2.6" fill="currentColor"/>'],
};

let phone, scr, status, clockS, viewer, page, fname, taps = [], lens, lensPg, lock, lockClock, menu, cards = [], tabs;
Reel.scene({
  name: 'movil', z: 20,
  build(root) {
    phone = Piezas.Movil(root, PH);
    phone.img.style.display = 'none';
    scr = phone.screen; scr.classList.add('scrX');
    // PDF viewer
    viewer = el('div', 'viewer', scr);
    const pa = el('div', 'parea', viewer);
    page = makePage(pa);
    const bar = el('div', 'vbar', viewer);
    el('div', 'vback', bar, '<svg width="22" height="22" viewBox="0 0 22 22"><path d="M14 3 6 11l8 8" stroke="#cfd3dc" stroke-width="2.6" fill="none" stroke-linecap="round"/></svg>');
    fname = el('div', 'vname txt', bar, 'carta_A4_imprimir.pdf');
    el('div', 'vpage txt', bar, '1 / 2');
    // magnifier for "letra diminuta"
    lens = el('div', 'lens', scr); lensPg = makePage(lens); lensPg.classList.add('lensPg');
    // touch marks
    for (let i = 0; i < 2; i++) { const d = el('div', 'tap', scr); el('i', '', d); taps.push(d); }
    // lock screen
    lock = el('div', 'lock', scr);
    el('div', 'lwall', lock);
    lockClock = el('div', 'lclock txt', lock, '21:14');
    el('div', 'ldate txt', lock, 'martes, 1 de diciembre');
    // menu inside the web (invented restaurant, generic)
    menu = el('div', 'menu', scr);
    const hd = el('div', 'mhd', menu);
    el('div', 'mkick txt', hd, 'RESTAURANTE · CARTA');
    el('div', 'mtit txt', hd, 'Nuestra carta');
    tabs = el('div', 'mtabs', menu);
    ['Entrantes', 'Principales', 'Postres', 'Bebidas'].forEach((n, i) => el('span', 'mtab txt' + (i === 0 ? ' on' : ''), tabs, n));
    DISHES.forEach((d, i) => {
      const c = el('div', 'mcard', menu); c.style.top = 300 + i * 150 + 'px';
      el('div', 'mn txt', c, d.n); el('div', 'md txt', c, d.d);
      const p = el('div', 'mp txt', c, fmt(d.p, 2) + ' €');
      const al = el('div', 'mal', c);
      const ics = d.a.map((k, j) => {
        const ic = el('div', 'mic', al); ic.style.left = j * 112 + 'px';
        el('div', 'ico', ic, `<svg width="24" height="24" viewBox="0 0 24 24">${ICON[k][1]}</svg>`);
        el('div', 'icl txt', ic, ICON[k][0]); return ic;
      });
      cards.push({ c, p, ics, v: d.p });
    });
    // status bar on top of everything in the screen
    status = el('div', 'sbar', scr);
    clockS = el('div', 'stime txt', status, '21:14');
    el('div', 'sbat', status, '<svg width="70" height="22" viewBox="0 0 70 22"><g fill="#fff"><rect x="0" y="12" width="4" height="8" rx="1"/><rect x="7" y="8" width="4" height="12" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/><rect x="40" y="3" width="26" height="16" rx="4" fill="none" stroke="#fff" stroke-width="2"/><rect x="43" y="6" width="14" height="10" rx="2"/></g></svg>');
  },
  update(t) {
    // phone: held in the hand, breathing; it drops a little when the night is lost
    const drop = inout(t, A.noche, A.sol - 0.1, .7, .7);
    const back = E.io(seg(t, A.l4end + 0.2, A.cta - 0.2));
    phone.el.style.transform = `translate(${Math.sin(t * .9) * 4}px,${Math.sin(t * 1.3) * 5 + drop * 70 - back * 30}px) rotate(${-2.2 + Math.sin(t * .5) * .6 + drop * 3}deg) scale(${1 - drop * 0.05 - back * 0.04})`;

    // clock: 21:14 ... 21:32 when the night is lost
    const m = Math.round(lerp(14, 32, E.io(seg(t, A.noche - 0.2, A.contigo + 0.2))));
    const hhmm = '21:' + String(m).padStart(2, '0');
    clockS.textContent = hhmm; lockClock.textContent = hhmm;

    // PDF viewer and zoom
    const z = zoomAt(t);
    page.style.transform = `translate(${z.px}px,${z.py}px) scale(${z.s})`;
    page.style.filter = z.s > 1.7 ? `blur(${(z.s - 1.7) * 2.2}px)` : '';
    const lockK = E.io(seg(t, A.contigo - 0.35, A.contigo + 0.25));
    const unlock = E.expo(seg(t, A.sol - 0.45, A.sol + 0.15));
    viewer.style.opacity = 1 - lockK;
    // file name lights up on "web" / "PDF"
    const fk = inout(t, A.web - 0.1, A.dimi - 0.2, .25, .4);
    fname.style.background = `rgba(156,200,255,${0.9 * fk})`; fname.style.color = fk > .5 ? '#04051C' : '#e6e8ee';
    page.classList.toggle('marks', t > A.impr && t < A.letra + 0.2);

    // magnifier on "letra diminuta"
    const lk = inout(t, A.dimi - 0.15, A.pagina - 0.35, .3, .25);
    lens.style.opacity = lk; lens.style.transform = `scale(${0.7 + 0.3 * E.back(clamp(lk))})`;
    const LS = 1.25, lx = 190, ly = 520;   // lens centre on screen
    const ptx = (lx - z.px) / z.s, pty = (ly - z.py) / z.s;
    lensPg.style.transform = `translate(${150 - ptx * LS}px,${150 - pty * LS}px) scale(${LS})`;

    // touch marks: pinch (two fingers), drag (one finger)
    const tapPos = () => {
      // pinch: two marks spread along a diagonal
      const pin = (t0, d, cx, cy) => { const k = E.io(seg(t, t0, t0 + d)); const a = lerp(40, 190, k); return { on: inout(t, t0 - 0.2, t0 + d, .15, .25), p: [[cx - a * .6, cy - a], [cx + a * .6, cy + a]] }; };
      const drag = (t0, d, y, dir) => { const k = E.io(seg(t, t0, t0 + d)); const x = dir > 0 ? lerp(470, 140, k) : lerp(140, 470, k); return { on: inout(t, t0 - 0.12, t0 + d, .1, .15), p: [[x, y]] }; };
      const list = [pin(G.pinch1, 1.9, 300, 560), pin(G.pinch2, 0.9, 260, 600), pin(G.pinch3, 0.55, 300, 640),
        drag(G.d1, .4, 760, 1), drag(G.d2, .4, 720, -1), drag(G.d3, .4, 760, 1), drag(G.d4, .4, 720, -1),
        pin(G.zoom4, 0.6, 300, 560), drag(G.pan5, .6, 700, 1),
        { on: inout(t, A.movilS - 0.2, A.ampliar + 0.5, .15, .25), p: [[430, lerp(820, 560, E.io(seg(t, A.movilS - 0.1, A.ampliar + 0.4)))]] }];
      let best = { on: 0, p: [] };
      list.forEach(q => { if (q.on > best.on) best = q; });
      return best;
    };
    const tp = tapPos();
    taps.forEach((d, i) => {
      const p = tp.p[i];
      d.style.opacity = p ? tp.on * 0.95 : 0;
      if (p) { d.style.left = p[0] - 45 + 'px'; d.style.top = p[1] - 45 + 'px'; }
    });

    // lock screen: on "contigo", off when the solution starts
    lock.style.opacity = lockK * (1 - unlock);
    lock.style.transform = `translateY(${-unlock * 300}px)`;

    // the A4 page comes back for a moment and turns into the menu inside the web
    const mk = E.expo(seg(t, A.sol - 0.05, A.sol + 0.65));
    if (t > A.sol - 0.45) {
      viewer.style.opacity = Math.max(1 - lockK, (1 - mk) * unlock);
      const s = lerp(0.45, 1.6, E.in2(seg(t, A.sol - 0.1, A.sol + 0.45)));
      page.style.transform = `translate(${SC.cx - 620 * s}px,${SC.cy + 60 - 877 * s}px) scale(${s})`;
      page.style.filter = '';
    }
    menu.style.opacity = mk;
    menu.style.transform = `scale(${1.25 - 0.25 * mk})`;
    // one-finger scroll: the menu glides
    const scrollY = 0;
    tabs.style.transform = `translateY(${scrollY}px)`;
    // dishes, one by one ("plato a plato")
    const tin = [A.sol + 0.5, A.sol + 0.75, A.plato1 - 0.05, A.plato2 + 0.05];
    cards.forEach((q, i) => {
      const k = E.expo(seg(t, tin[i], tin[i] + 0.5));
      q.c.style.opacity = k; q.c.style.transform = `translate(${(1 - k) * 120}px,${scrollY}px)`;
      // prices ease to their value
      const pk = E.out5(seg(t, A.precios - 0.05 + i * 0.08, A.precios + 0.55 + i * 0.08));
      q.p.textContent = t < A.precios - 0.05 ? '— €' : fmt(q.v * pk, 2) + ' €';
      q.p.classList.toggle('on', pk > 0.02);
      // allergens pop in
      q.ics.forEach((ic, j) => {
        const a = clamp(E.back(seg(t, A.alerg + i * 0.12 + j * 0.1, A.alerg + 0.35 + i * 0.12 + j * 0.1)));
        ic.style.opacity = clamp(a); ic.style.transform = `scale(${0.6 + 0.4 * a})`;
      });
    });
    status.style.opacity = 1;
  }
});

// ---------- frosted glass: gesture counter (and "A4 · para imprimir") ----------
let rod, a4, a4b;
Reel.scene({
  name: 'cristal', z: 30,
  build(root) {
    rod = Piezas.Rodillo(root, { x: 650, y: 470, w: 400, label: 'GESTOS', sub: 'para leer', digits: 2 });
    a4 = el('div', 'a4 glass', root);
    el('div', 'lab txt', a4, 'FORMATO');
    a4b = el('div', 'a4v txt', a4, 'A4 · para imprimir');
  },
  update(t) {
    // the count: already 3 gestures on the first frame; each gesture adds one; back to 0 "sin ampliar"
    const steps = [[0, 3], [G.pinch2, 4], [G.fit, 5], [G.pinch3, 6], [G.d1, 7], [G.d2, 8], [G.d3, 9], [G.d4, 10], [G.zoom4, 11], [G.pan5, 12], [A.ampliar - 0.1, 0]];
    rod.update(t, steps, 0.45);
    rod.sub.textContent = t > A.ampliar - 0.1 ? 'sin ampliar' : 'para leer';
    const show = inout(t, -1, A.noche - 0.2, .1, .4) + inout(t, A.movilS - 0.3, A.l4end + 0.1, .4, .4);
    rod.el.style.opacity = clamp(show);
    rod.el.style.transform = `translate(${Math.sin(t * .7) * 5}px,${(1 - clamp(show)) * -30 + Math.cos(t * .6) * 4}px)`;
    const k = inout(t, A.impr - 0.1, A.letra + 0.4, .35, .35);
    a4.style.opacity = k; a4.style.transform = `translateX(${(1 - k) * 60}px)`;
  }
});

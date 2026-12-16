// =====================================================================
//  Saberium · motor de reels · piezas opcionales
//  Ningún vídeo está obligado a usarlas. La tarea de guiones evita repetir la
//  pieza protagonista de los últimos vídeos. Cuando un vídeo invente una pieza
//  buena, se añade aquí con el mismo estilo: Pieza(parent, opciones) -> objeto
//  con .el y métodos que reciben el tiempo t.
// =====================================================================

const Piezas = {};

// Real Saberium sites (captures in assets/webs/). Only these three may be shown.
Piezas.WEBS = {
  amperiza: { movil: 'webs/movil/amperiza.png', escritorio: 'webs/escritorio/amperiza.jpg', url: 'amperizaserviciosinmobiliarios.com', nombre: 'Amperiza' },
  atlantis: { movil: 'webs/movil/atlantis-charters.png', escritorio: 'webs/escritorio/atlantis-charters.jpg', url: 'atlantischarter.com', nombre: 'Atlantis Charters' },
  barber: { movil: 'webs/movil/the-barber-kingdom.png', escritorio: 'webs/escritorio/the-barber-kingdom.jpg', url: 'thebarberkingdom.com', nombre: 'The Barber Kingdom' },
};

// ---------- backgrounds with depth (never a flat or empty background) ----------
// Dark work desk with a grid, a beam of light and out-of-focus lights.
Piezas.Mesa = function (parent, o = {}) {
  const r = rng(o.seed || 5);
  const root = el('div', '', parent); css(root, { left: '-80px', top: '-80px', width: '1240px', height: '2080px' });
  css(el('div', '', root), { left: 0, top: 0, width: '1240px', height: '2080px',
    background: 'radial-gradient(ellipse 70% 45% at 50% 38%,#0e1868,#04051C 75%)' });
  const grid = el('div', '', root);
  css(grid, { left: 0, top: '820px', width: '1240px', height: '1260px', transformOrigin: '50% 0',
    transform: 'perspective(900px) rotateX(58deg)',
    background: 'repeating-linear-gradient(90deg,rgba(156,200,255,.10) 0 2px,transparent 2px 120px),repeating-linear-gradient(0deg,rgba(156,200,255,.08) 0 2px,transparent 2px 120px)',
    WebkitMaskImage: 'linear-gradient(180deg,transparent,#000 25%,#000 70%,transparent)' });
  const beam = el('div', '', root);
  css(beam, { left: '300px', top: '-200px', width: '640px', height: '1800px', transformOrigin: '50% 0', transform: 'rotate(-14deg)',
    background: 'linear-gradient(180deg,rgba(156,200,255,.22),rgba(156,200,255,.06) 55%,transparent)', filter: 'blur(30px)' });
  const bk = el('div', 'bokeh', root); css(bk, { left: 0, top: 0, width: '1240px', height: '2080px' });
  const dots = [];
  for (let i = 0; i < (o.dots || 16); i++) {
    const d = el('i', '', bk); const s = 30 + r() * 120;
    css(d, { left: r() * 1240 + 'px', top: r() * 2080 + 'px', width: s + 'px', height: s + 'px',
      background: `radial-gradient(circle,rgba(${r() < .25 ? '255,190,120' : '156,200,255'},${.10 + r() * .18}),transparent 70%)` });
    dots.push({ d, sp: (r() - .5) * 20 });
  }
  return { el: root, grid, beam,
    update(t, drift = 1) {      // slow parallax so the frame is never still
      root.style.transform = `translate(${Math.sin(t * .23) * 14 * drift}px,${Math.cos(t * .17) * 10 * drift}px)`;
      dots.forEach(p => p.d.style.transform = `translateY(${t * p.sp}px)`);
    } };
};

// ---------- phone with a real site inside ----------
// Piezas.Movil(parent, {x,y,w,web:'amperiza'}) ; .scroll(px) ; .show(img)
Piezas.Movil = function (parent, o = {}) {
  const w = o.w || 576, h = Math.round(w * 2.083);
  const ph = el('div', 'phone', parent); css(ph, { left: (o.x ?? 252) + 'px', top: (o.y ?? 300) + 'px', width: w + 'px', height: h + 'px' });
  el('div', 'glow', ph);
  const sc = el('div', 'screen', ph); el('div', 'island', ph); el('div', 'gl', ph);
  const img = el('img', '', sc); css(img, { left: 0, top: 0, width: '100%' });
  const set = web => { img.src = ASSET(Piezas.WEBS[web] ? Piezas.WEBS[web].movil : web); };
  if (o.web) set(o.web);
  return { el: ph, screen: sc, img, w, h, show: set,
    scroll(px) { img.style.transform = `translateY(${-px}px)`; } };
};

// ---------- laptop with a real site (desktop capture) ----------
Piezas.Portatil = function (parent, o = {}) {
  const w = o.w || 900, h = Math.round(w * 0.6);
  const root = el('div', 'laptop', parent); css(root, { left: (o.x ?? 90) + 'px', top: (o.y ?? 560) + 'px', width: w + 'px', height: h + 40 + 'px' });
  const lid = el('div', 'lid', root); css(lid, { left: 0, top: 0, width: w + 'px', height: h + 'px' });
  const sc = el('div', 'screen', lid);
  const img = el('img', '', sc); css(img, { left: 0, top: 0, width: '100%' });
  css(el('div', 'base', root), { left: '-50px', top: h + 'px', width: w + 100 + 'px' });
  if (o.web) img.src = ASSET(Piezas.WEBS[o.web].escritorio);
  return { el: root, screen: sc, img, show(web) { img.src = ASSET(Piezas.WEBS[web].escritorio); } };
};

// ---------- frosted glass counter: a number that eases to its value ----------
// Piezas.Contador(parent,{x,y,w,label:'TIEMPO DE RESPUESTA',unit:'h',dec:0})
Piezas.Contador = function (parent, o = {}) {
  const g = el('div', 'glass', parent); css(g, { left: (o.x ?? 120) + 'px', top: (o.y ?? 520) + 'px', width: (o.w || 520) + 'px', height: '210px' });
  const lab = el('div', 'lab txt', g, o.label || ''); css(lab, { left: '34px', top: '30px' });
  const num = el('div', 'num txt', g, '0'); css(num, { left: '30px', top: '70px' });
  const unit = el('div', 'unit', g, o.unit || '');
  const bar = el('div', 'bar', g); css(bar, { left: '34px', right: '34px', bottom: '28px' }); const bi = el('i', '', bar);
  return { el: g,
    // value goes from a to b between t0 and t0+d; returns the shown value
    update(t, t0, d, a, b, max) {
      const v = lerp(a, b, E.out5(seg(t, t0, t0 + d)));
      num.textContent = fmt(v, o.dec ?? 0);
      css(unit, { left: 30 + num.offsetWidth + 12 + 'px', top: '112px' });
      bi.style.width = clamp(v / (max || Math.max(a, b))) * 100 + '%';
      return v;
    } };
};

// ---------- list that ticks itself ----------
// Piezas.Lista(parent,{x,y,w,items:['Reserva online','Teléfono a la vista']})
Piezas.Lista = function (parent, o = {}) {
  const root = el('div', '', parent); css(root, { left: (o.x ?? 120) + 'px', top: (o.y ?? 600) + 'px', width: (o.w || 840) + 'px', height: '10px' });
  const rows = (o.items || []).map((txt, i) => {
    const r = el('div', 'check glass', root); css(r, { left: 0, top: i * 120 + 'px', width: (o.w || 840) + 'px' });
    el('div', 'box', r); const tk = el('div', 'tick', r);
    tk.innerHTML = '<svg width="32" height="28" viewBox="0 0 32 28"><path d="M3 15 L12 24 L29 4" fill="none" stroke="#04051C" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    el('div', 'tx txt', r, txt); return { r, tk };
  });
  return { el: root, rows,
    // times: when each row enters and ticks
    update(t, enter, ticks) {
      rows.forEach((q, i) => {
        const k = E.expo(seg(t, enter[i], enter[i] + 0.5));
        q.r.style.opacity = k; q.r.style.transform = `translateX(${(1 - k) * 60}px)`;
        const c = clamp(E.back(seg(t, ticks[i], ticks[i] + 0.35)));
        q.tk.style.opacity = seg(t, ticks[i], ticks[i] + 0.1); q.tk.style.transform = `scale(${c})`;
      });
    } };
};

// ---------- clock chip: hh:mm that rolls to the next minute ----------
Piezas.Reloj = function (parent, o = {}) {
  const c = el('div', 'chip glass', parent); css(c, { left: (o.x ?? 806) + 'px', top: (o.y ?? 396) + 'px', width: '212px' });
  el('i', '', c); const tx = el('div', 'tx txt', c, o.hora || '22:04');
  return { el: c, set(h) { tx.textContent = h; } };
};

// ---------- rolling counter (odometer) on frosted glass ----------
// First used in 04 · Tres llamadas perdidas.
// Piezas.Rodillo(parent,{x,y,w,label,sub,digits}) ; .update(t, [[t0,v0],[t1,v1],...], d)
Piezas.Rodillo = function (parent, o = {}) {
  const g = el('div', 'glass rodillo', parent); css(g, { left: (o.x ?? 120) + 'px', top: (o.y ?? 480) + 'px', width: (o.w || 560) + 'px' });
  el('div', 'lab txt', g, o.label || '');
  if (o.dot) el('div', 'dot', g);
  const n = o.digits || 1, win = el('div', 'win2 txt', g); win.style.width = 62 * n + 'px';
  const cols = [];
  for (let i = 0; i < n; i++) {
    const c = el('div', 'col', win); c.style.left = i * 62 + 'px';
    for (let d = 0; d <= 10; d++) { const b = el('b', '', c, String(d % 10)); b.style.top = d * 110 + 'px'; }
    cols.push(c);
  }
  const sub = el('div', 'sub txt', g, o.sub || ''); sub.style.left = 30 + 62 * n + 18 + 'px';
  return { el: g, sub,
    // steps: value v reached at time t (rolls in d seconds, fast out / slow in)
    update(t, steps, d = 0.45) {
      let v = steps[0][1];
      for (let i = 1; i < steps.length; i++) v = lerp(v, steps[i][1], E.out5(seg(t, steps[i][0], steps[i][0] + d)));
      cols.forEach((c, i) => {
        const p = Math.pow(10, n - 1 - i), whole = Math.floor(v / p), frac = v / p - whole;
        const below = v - whole * p;                   // a column only rolls while the ones below it pass 9
        const k = i === n - 1 ? frac : clamp((below - (p - 1)) / 1);
        c.style.transform = `translateY(${-((whole % 10) + k) * 110}px)`;
      });
      return v;
    } };
};

// ---------- recipe card with boxes that fill and tick, and a back side (flips) ----------
// First used in 08 · La receta.
// Piezas.Ficha(parent,{x,y,w,h,title,kicker,items:[...],backTitle,back:[...]})
// .update(t,{boxes:[t..],fill:[t..],tick:[t..],flip:t,backTick:[t..],dim:[0..1 per row],dimHead,focus})
Piezas.Ficha = function (parent, o = {}) {
  const w = o.w || 720, h = o.h || 780, n = (o.items || []).length;
  const root = el('div', 'ficha', parent); css(root, { left: (o.x ?? 300) + 'px', top: (o.y ?? 440) + 'px', width: w + 'px', height: h + 'px' });
  const card = el('div', 'fcard', root); css(card, { left: 0, top: 0, width: w + 'px', height: h + 'px' });
  const face = (cls, title, kick) => {
    const f = el('div', 'fface ' + cls, card); css(f, { left: 0, top: 0, width: w + 'px', height: h + 'px' });
    el('div', 'fpunch', f);
    const hd = el('div', 'fhead', f); el('div', 'ftit txt', hd, title || '');
    if (kick) el('div', 'fkick txt', hd, kick);
    return { f, hd };
  };
  const rowY = i => 150 + i * ((h - 190) / Math.max(1, n));
  const rowH = Math.min(170, (h - 190) / Math.max(1, n) - 26);
  const F = face('front', o.title, o.kicker), B = face('back', o.backTitle);
  B.f.style.display = 'none';
  const rows = (o.items || []).map((txt, i) => {
    const r = el('div', 'frow', F.f); css(r, { left: '34px', top: rowY(i) + 'px', width: w - 68 + 'px', height: rowH + 'px' });
    el('div', 'fnum txt', r, String(i + 1));
    const box = el('div', 'fbox', r); css(box, { left: '84px', top: 0, width: w - 68 - 84 + 'px', height: rowH + 'px' });
    const tx = el('div', 'ftx txt', box, txt);
    const tk = el('div', 'ftk', box);
    tk.innerHTML = '<svg width="34" height="30" viewBox="0 0 32 28"><path d="M3 15 L12 24 L29 4" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
    return { r, box, tx, tk };
  });
  const brows = (o.back || []).map((txt, i) => {
    const r = el('div', 'fbrow', B.f); css(r, { left: '40px', top: rowY(i) + 18 + 'px', width: w - 80 + 'px', height: rowH - 20 + 'px' });
    el('div', 'fsq', r); const tk = el('div', 'ftk on', r);
    tk.innerHTML = rows[0] ? rows[0].tk.innerHTML : '';
    el('div', 'fbtx txt', r, txt); return { r, tk };
  });
  return { el: root, card, rows, brows,
    update(t, q) {
      const fl = q.flip != null ? E.io(seg(t, q.flip, q.flip + 0.6)) : 0;
      const back = fl >= 0.5;
      F.f.style.display = back ? 'none' : 'block'; B.f.style.display = back ? 'block' : 'none';
      card.style.transform = `scaleX(${Math.max(0.02, Math.abs(Math.cos(fl * Math.PI)))}) scale(${1 + 0.05 * Math.sin(fl * Math.PI)})`;
      const dh = 1 - clamp((q.dimHead || 0) * 2.5);
      F.hd.style.opacity = dh;
      rows.forEach((r, i) => {
        const bk = E.expo(seg(t, q.boxes[i], q.boxes[i] + 0.35));
        const d = 1 - clamp(((q.dim || [])[i] || 0) * 2.5);
        r.r.style.opacity = bk * d;
        r.r.style.transform = `translateX(${(1 - bk) * 40}px)`;
        const fk = E.expo(seg(t, q.fill[i], q.fill[i] + 0.4));
        r.tx.style.opacity = fk; r.tx.style.transform = `translateY(${(1 - fk) * 18}px)`;
        r.box.classList.toggle('full', t >= q.fill[i]);
        const ck = clamp(E.back(seg(t, q.tick[i], q.tick[i] + 0.35)));
        r.tk.style.opacity = seg(t, q.tick[i], q.tick[i] + 0.08); r.tk.style.transform = `scale(${ck})`;
      });
      if (q.focus != null && rows[n - 1]) rows[n - 1].box.style.boxShadow = q.focus > 0.01 ? `0 0 0 ${4 * q.focus}px #0A22F1, 0 0 ${50 * q.focus}px rgba(10,34,241,${0.45 * q.focus})` : '';
      brows.forEach((r, i) => {
        const tt = (q.backTick || [])[i]; if (tt == null) return;
        const ck = clamp(E.back(seg(t, tt, tt + 0.35)));
        r.tk.style.opacity = seg(t, tt, tt + 0.08); r.tk.style.transform = `scale(${ck})`;
      });
    } };
};

// ---------- handwritten digits drawn stroke by stroke (ballpoint on a hand, a note...) ----------
// First used in 10 · Número a mano.
// Piezas.Manuscrito(svgGroup,{text:'612 34',x,y,size:0.75,adv:50,gap:22,color,width,seed})
// .draw(i,k) draws digit i up to k (0..1) ; .pen(i,k) -> {x,y} pen tip ; .swap(i,ch) changes a digit
// The group is an SVG <g> (coordinates in the parent SVG). Single-stroke paths in a 60x90 box.
Piezas.DIGITOS = {
  '0': 'M30 6 C10 6 6 30 6 45 C6 66 14 84 30 84 C46 84 54 64 54 45 C54 24 48 6 30 6',
  '1': 'M16 22 L34 6 L33 84',
  '2': 'M8 24 C10 10 22 5 32 6 C46 7 52 18 50 30 C47 46 26 62 8 84 L54 82',
  '3': 'M10 14 C18 6 44 4 48 20 C51 34 38 42 26 44 C42 44 54 54 52 68 C50 84 22 88 8 76',
  '4': 'M40 84 L40 6 L6 60 L56 60',
  '5': 'M50 8 L16 8 L12 40 C24 32 46 34 50 52 C54 70 42 84 28 84 C18 84 10 80 6 74',
  '6': 'M46 10 C34 4 16 10 10 34 C4 58 12 84 30 84 C46 84 52 72 52 60 C52 46 42 38 30 38 C18 38 10 48 9 56',
  '7': 'M6 8 L54 8 C40 30 30 54 24 84',
  '8': 'M30 44 C14 40 10 30 12 20 C14 10 22 6 30 6 C40 6 48 12 48 22 C48 32 40 40 30 44 C16 48 8 58 9 68 C10 80 20 86 30 86 C42 86 52 78 52 66 C52 54 42 48 30 44',
  '9': 'M50 30 C48 14 38 6 28 6 C16 6 8 16 8 28 C8 42 20 48 30 46 C42 44 50 36 50 26 L48 60 C46 76 38 86 24 84',
};
Piezas.Manuscrito = function (g, o = {}) {
  const NS = 'http://www.w3.org/2000/svg', r = rng(o.seed || 3);
  const sz = o.size || 0.75, adv = o.adv || 50, gap = o.gap || 22;
  const digits = []; let x = o.x || 0;
  [...(o.text || '')].forEach(ch => {
    if (ch === ' ') { x += gap; return; }
    const gg = document.createElementNS(NS, 'g');
    const rot = (r() - .5) * 8, dy = (r() - .5) * 6;
    gg.setAttribute('transform', `translate(${x},${(o.y || 0) + dy}) rotate(${rot} 22 33) scale(${sz})`);
    const pa = document.createElementNS(NS, 'path');
    pa.setAttribute('d', Piezas.DIGITOS[ch]); pa.setAttribute('fill', 'none');
    pa.setAttribute('stroke', o.color || '#9CC8FF'); pa.setAttribute('stroke-width', (o.width || 7) / sz);
    pa.setAttribute('stroke-linecap', 'round'); pa.setAttribute('stroke-linejoin', 'round');
    gg.appendChild(pa); g.appendChild(gg);
    const d = { ch, g: gg, path: pa, x, y: o.y || 0, rot, dy, len: pa.getTotalLength() };
    pa.style.strokeDasharray = d.len; pa.style.strokeDashoffset = d.len;
    digits.push(d); x += adv;
  });
  return { g, digits,
    draw(i, k) { const d = digits[i]; d.path.style.strokeDashoffset = d.len * (1 - clamp(k)); },
    swap(i, ch) { const d = digits[i]; if (d.ch === ch) return; d.ch = ch; d.path.setAttribute('d', Piezas.DIGITOS[ch]); d.len = d.path.getTotalLength(); d.path.style.strokeDasharray = d.len; },
    pen(i, k) {   // pen tip in the parent SVG coordinates
      const d = digits[i]; const p = d.path.getPointAtLength(d.len * clamp(k));
      const a = d.rot * Math.PI / 180, px = (p.x * sz - 22), py = (p.y * sz - 33);
      return { x: d.x + 22 + px * Math.cos(a) - py * Math.sin(a), y: d.y + d.dy + 33 + px * Math.sin(a) + py * Math.cos(a) };
    } };
};

window.Piezas = Piezas;

// ---------- big digital clock with rolling digits (hh:mm) ----------
// First used in 12 · A las once de la noche.
// Piezas.RelojGrande(parent,{x,y,size}) ; .update(v, speed, t)
//   v = minutes since midnight (may pass 1440: it wraps), speed = minutes per second
//   (for the motion blur when the clock runs fast). The colon blinks with t.
Piezas.RelojGrande = function (parent, o = {}) {
  const s = o.size || 220, lh = Math.round(s * 1.08), cw = Math.round(s * 0.62);
  const root = el('div', 'relojg txt', parent); root.dataset.text = 'reloj';
  css(root, { left: (o.x ?? 140) + 'px', top: (o.y ?? 460) + 'px', width: cw * 5 + 'px', height: lh + 'px', fontSize: s + 'px', lineHeight: lh + 'px' });
  const strip = (x, n) => {
    const w = el('div', 'rg-win', root); css(w, { left: x + 'px', top: 0, width: cw * 2 + 'px', height: lh + 'px' });
    const st = el('div', 'rg-strip', w);
    for (let i = 0; i <= n; i++) { const b = el('b', '', st, String(i % n).padStart(2, '0')); css(b, { left: 0, top: i * lh + 'px', width: cw * 2 + 'px' }); }
    return st;
  };
  const hs = strip(0, 24), colon = el('div', 'rg-colon', root, ':'), ms = strip(cw * 3, 60);
  css(colon, { left: cw * 2 + 'px', top: 0, width: cw + 'px', height: lh + 'px' });
  return { el: root, lh,
    update(v, speed = 0, t = 0) {
      v = ((v % 1440) + 1440) % 1440;
      const m = v % 60, h = Math.floor(v / 60);
      const fast = clamp(speed / 60);
      const hf = lerp(clamp(m - 59), m / 60, fast);
      hs.style.transform = `translateY(${-(h + hf) * lh}px)`;
      ms.style.transform = `translateY(${-m * lh}px)`;
      const bl = Math.min(14, speed / 25);
      ms.style.filter = bl > 0.3 ? `blur(${bl}px)` : '';
      hs.style.filter = bl > 0.3 ? `blur(${bl * 0.35}px)` : '';
      colon.style.opacity = speed > 2 ? 1 : (Math.floor(t * 2) % 2 ? 0.35 : 1);
    } };
};

// ---------- brass padlock hanging from a chain, that swings and closes ----------
// First used in 15 · No seguro.
// Piezas.Candado(parent,{x,y,w,cadena:110,seed}) — x,y is the top of the chain (the pivot).
// .update(t,{close:t0, kicks:[[t,deg],...], swing:deg0, lift:48, turn:34}) — swings around the pivot with damped
// oscillation; at `close` the shackle turns back and drops into the body (about 0.35 s).
// .mini(color) -> small padlock icon (SVG string) to use in an address bar.
Piezas.Candado = function (parent, o = {}) {
  const w = o.w || 230, ch = o.cadena ?? 110, H = 330 + ch, sc = w / 220;
  const root = el('div', 'candado', parent);
  css(root, { left: (o.x ?? 600) - w / 2 + 'px', top: (o.y ?? 900) + 'px', width: w + 'px', height: H * sc + 'px', transformOrigin: '50% 0' });
  const id = 'cd' + Math.floor((o.seed || 1) * 1000 + Math.random() * 1000);
  let links = '';
  for (let y = -6, i = 0; y < ch + 10; y += 30, i++) {
    links += i % 2
      ? `<rect x="105" y="${y}" width="10" height="40" rx="5" fill="url(#${id}st)"/>`
      : `<ellipse cx="110" cy="${y + 20}" rx="13" ry="21" fill="none" stroke="url(#${id}st)" stroke-width="8"/>`;
  }
  root.innerHTML = `<svg width="${w}" height="${H * sc}" viewBox="0 0 220 ${H}" style="position:absolute;left:0;top:0;overflow:visible">
  <defs>
    <linearGradient id="${id}st" x1="0" x2="1"><stop offset="0" stop-color="#5b6372"/><stop offset=".35" stop-color="#eef2f7"/><stop offset=".6" stop-color="#9aa3b2"/><stop offset="1" stop-color="#3d4350"/></linearGradient>
    <linearGradient id="${id}br" x1="0" y1="0" x2=".35" y2="1"><stop offset="0" stop-color="#fff0c2"/><stop offset=".18" stop-color="#e9bd63"/><stop offset=".55" stop-color="#b98230"/><stop offset=".85" stop-color="#7b4c16"/><stop offset="1" stop-color="#5a360d"/></linearGradient>
    <linearGradient id="${id}sh" x1="0" x2="1"><stop offset="0" stop-color="rgba(255,255,255,0)"/><stop offset=".5" stop-color="rgba(255,248,220,.55)"/><stop offset="1" stop-color="rgba(255,255,255,0)"/></linearGradient>
    <radialGradient id="${id}kh"><stop offset="0" stop-color="#140b02"/><stop offset="1" stop-color="#3b250b"/></radialGradient>
  </defs>
  <g class="chain">${links}</g>
  <g class="lock" transform="translate(0 ${ch})">
    <g class="shackle"><path d="M52 150 V86 A58 58 0 0 1 168 86 V150" fill="none" stroke="url(#${id}st)" stroke-width="24"/>
      <path d="M46 150 V86 A64 64 0 0 1 110 22" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3"/></g>
    <rect x="16" y="138" width="188" height="176" rx="28" fill="url(#${id}br)"/>
    <rect x="22" y="144" width="176" height="164" rx="23" fill="none" stroke="rgba(255,236,190,.55)" stroke-width="3"/>
    <rect x="16" y="168" width="188" height="26" fill="url(#${id}sh)" opacity=".7"/>
    <path d="M30 262 L80 258 M120 290 L176 284 M40 214 L58 213" stroke="rgba(70,40,8,.35)" stroke-width="1.5"/>
    <circle cx="40" cy="160" r="5" fill="#7b4c16"/><circle cx="180" cy="160" r="5" fill="#7b4c16"/>
    <circle cx="110" cy="218" r="17" fill="url(#${id}kh)"/><path d="M101 226 L119 226 L114 262 L106 262 Z" fill="url(#${id}kh)"/>
    <path d="M93 218 A17 17 0 0 1 127 218" fill="none" stroke="rgba(255,236,190,.6)" stroke-width="2"/>
  </g></svg>`;
  const shackle = root.querySelector('.shackle');
  return { el: root, w, h: H * sc, pivotToBody: (ch + 226) * sc,
    update(t, s = {}) {
      // swing: damped oscillation, restarted by kicks
      let a = 0;
      const kicks = s.kicks || [[-1, s.swing ?? 8]];
      kicks.forEach(([t0, deg]) => { if (t >= t0) { const u = t - t0; a += deg * Math.exp(-u * (s.damp ?? 0.35)) * Math.sin(u * 2.6 + 1.2); } });
      root.style.transform = `rotate(${a}deg)`;
      // shackle: open = lifted and turned around the right leg
      const c0 = s.close ?? 1e9;
      const turn = E.io(seg(t, c0 - 0.35, c0 - 0.1)), drop = E.in2(seg(t, c0 - 0.1, c0));
      shackle.setAttribute('transform', `translate(0 ${-(s.lift ?? 48) * (1 - drop)}) rotate(${-(s.turn ?? 34) * (1 - turn)} 168 150)`);
      return a;
    } };
};
Piezas.Candado.mini = (color = '#9CC8FF', s = 40) => `<svg width="${s}" height="${s}" viewBox="0 0 40 40"><path d="M12 18 V13 A8 8 0 0 1 28 13 V18" fill="none" stroke="${color}" stroke-width="4"/><rect x="8" y="17" width="24" height="18" rx="4" fill="${color}"/><circle cx="20" cy="25" r="2.6" fill="#04051C"/></svg>`;

// ---------- pin with a red (or blue) head, and a thread between two points ----------
// First used in 16 · Caso abierto (tablero de corcho con hilo rojo).
// Piezas.Alfiler(parent,{x,y,color:'rojo'|'azul',size}) -> element
// Piezas.Hilo(svg,{x1,y1,x2,y2,sag,color,width}) -> {p, update(t,{draw:[t0,d], taut:t, cut:t})}
//   svg is an <svg> element; draw paints the thread from point 1 to point 2,
//   taut pulls the sag out and makes it vibrate, cut fades it.
Piezas.Alfiler = function (parent, o = {}) {
  const s = o.size || 34, blue = o.color === 'azul';
  const p = el('div', 'alfiler', parent);
  css(p, { left: o.x - s / 2 + 'px', top: o.y - s / 2 + 'px', width: s + 'px', height: s + 'px', borderRadius: '50%',
    background: blue ? 'radial-gradient(circle at 35% 30%,#d9e9ff,#5a8dff 35%,#0A22F1 70%,#020a6a)'
      : 'radial-gradient(circle at 35% 30%,#ff8a80,#e02a2a 35%,#8e0c10 75%,#4a0306)',
    boxShadow: '6px 10px 10px rgba(0,0,0,.55),inset -2px -3px 5px rgba(0,0,0,.35)' });
  const h = el('i', '', p); css(h, { left: s * .2 + 'px', top: s * .15 + 'px', width: s * .3 + 'px', height: s * .2 + 'px', borderRadius: '50%', background: 'rgba(255,255,255,.75)', filter: 'blur(1px)' });
  return p;
};
Piezas.Hilo = function (svg, o = {}) {
  const p = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  const { x1, y1, x2, y2 } = o, sag0 = o.sag ?? 40;
  const d = sag => `M${x1} ${y1} Q ${(x1 + x2) / 2 + sag * .3} ${(y1 + y2) / 2 + sag} ${x2} ${y2}`;
  p.setAttribute('d', d(sag0)); p.setAttribute('fill', 'none');
  p.setAttribute('stroke', o.color || '#C3141E'); p.setAttribute('stroke-width', o.width || 5);
  p.setAttribute('stroke-linecap', 'round'); p.setAttribute('filter', 'drop-shadow(3px 6px 3px rgba(0,0,0,.55))');
  svg.appendChild(p); const L0 = p.getTotalLength() * 1.05;
  p.style.strokeDasharray = L0; p.style.strokeDashoffset = L0;
  return { p, update(t, q = {}) {
    if (q.draw) p.style.strokeDashoffset = L0 * (1 - E.io(seg(t, q.draw[0], q.draw[0] + (q.draw[1] || .6))));
    if (q.taut != null) {
      const tw = t > q.taut ? Math.exp(-(t - q.taut) * 4) : 0;
      p.setAttribute('d', d(sag0 * (1 - seg(t, q.taut, q.taut + .2)) + Math.sin(t * 40) * 6 * tw));
    }
    if (q.cut != null) p.style.opacity = 1 - seg(t, q.cut, q.cut + .5);
  } };
};

// ---------- split-flap indicator (vídeo 18): characters fall flap by flap ----------
// Piezas.Paletas(parent,{x,y,n:3,w:68,h:104,gap:8,stagger:0.07,flip:0.26})
// .update(t, [[t0,'404'],[t1,' 2 '],...]) shows the last text whose time has passed;
// each change falls flap by flap, one character after another. Add class 'amber' to .el for a fault tint.
Piezas.Paletas = function (parent, o = {}) {
  const n = o.n || 3, w = o.w || 68, h = o.h || 104, gap = o.gap ?? 8;
  const root = el('div', 'paletas', parent); css(root, { left: (o.x ?? 0) + 'px', top: (o.y ?? 0) + 'px', width: n * (w + gap) - gap + 'px', height: h + 'px' });
  const half = (cls, top) => { const d = el('div', 'pf ' + cls, null); css(d, { width: w + 'px', height: h / 2 + 'px', top: top + 'px' });
    const c = el('div', 'pc', d); css(c, { width: w + 'px', height: h + 'px', top: (top ? -h / 2 : 0) + 'px', fontSize: h * 0.84 + 'px', lineHeight: h + 'px' }); return { d, c }; };
  const cells = [];
  for (let i = 0; i < n; i++) {
    const cell = el('div', 'pcell', root); css(cell, { left: i * (w + gap) + 'px', top: 0, width: w + 'px', height: h + 'px' });
    const top = half('top', 0), bot = half('bot', h / 2), fa = half('fa top', 0), fb = half('fb bot', h / 2);
    [top, bot, fa, fb].forEach(q => cell.appendChild(q.d));
    el('i', 'axle', cell);
    cells.push({ top, bot, fa, fb });
  }
  const set = (q, ch) => { if (q.c.textContent !== ch) q.c.textContent = ch; };
  return { el: root,
    update(t, sched) {
      let cur = 0; sched.forEach((s, i) => { if (t >= s[0]) cur = i; });
      const now = sched[cur][1], prev = (sched[cur - 1] || sched[cur])[1], t0 = sched[cur][0];
      cells.forEach((q, i) => {
        const a = (prev[i] || ' '), b = (now[i] || ' ');
        const k = a === b ? 1 : seg(t, t0 + i * (o.stagger ?? 0.07), t0 + i * (o.stagger ?? 0.07) + (o.flip ?? 0.26));
        set(q.top, k >= 1 ? b : b); set(q.bot, k >= 1 ? b : a);
        if (k >= 1 || k <= 0) { q.fa.d.style.display = 'none'; q.fb.d.style.display = 'none'; if (k <= 0) set(q.top, a); return; }
        if (k < 0.5) {   // old top half falls towards the viewer
          q.fa.d.style.display = 'block'; q.fb.d.style.display = 'none'; set(q.fa, a);
          q.fa.d.style.transform = `perspective(400px) rotateX(${-180 * k}deg)`; q.fa.d.style.filter = `brightness(${1 - k})`;
        } else {         // new bottom half lands
          q.fb.d.style.display = 'block'; q.fa.d.style.display = 'none'; set(q.fb, b);
          q.fb.d.style.transform = `perspective(400px) rotateX(${180 * (1 - k)}deg)`; q.fb.d.style.filter = `brightness(${0.5 + 0.5 * k})`;
        }
      });
    } };
};

// ---------- placa 3D: una escena renderizada en Blender, fotograma a fotograma ----------
// o = { dir: 'fr' (dentro de work/), fps: 30, pasos: [[f0, f1, paso], ...] }. Los tramos pueden ir de 1 en 1
// o más espaciados (paso 3, 6...): los intermedios se funden, y solo sirve con la cámara quieta.
// update(t) devuelve una promesa; la escena tiene que devolverla para que el render espere.
Piezas.Placa = function (parent, o = {}) {
  const fps = o.fps || 30, dir = o.dir || 'fr', root = el('div', 'placa', parent);
  const im = [0, 1].map(i => css(el('img', '', root), { left: 0, top: 0, width: '1080px', height: '1920px', zIndex: i }));
  css(root, { left: 0, top: 0, width: '1080px', height: '1920px', overflow: 'hidden', transformOrigin: '50% 72%' });
  const pone = (g, f) => { const s = dir + '/' + String(f).padStart(4, '0') + '.jpg'; if (g.dataset.s === s) return null; g.dataset.s = s; g.src = s; return g.decode(); };
  return { el: root, update(t) {
    const x = Math.round(t * fps * 1000) / 1000, u = o.pasos, r = u.find(p => x < p[1]) || u[u.length - 1];
    const fx = Math.min(Math.max(x, r[0]), r[1] - 1), n = Math.floor((fx - r[0]) / r[2] + 1e-6), a = r[0] + n * r[2], b = Math.min(a + r[2], r[0] + Math.floor((r[1] - 1 - r[0]) / r[2]) * r[2]);
    const k = r[2] === 1 ? 0 : (fx - a) / r[2]; im[1].style.opacity = k > .01 && b !== a ? k : 0;
    return Promise.all([pone(im[0], a), k > .01 && b !== a ? pone(im[1], b) : null]);
  } };
};

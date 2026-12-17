// =====================================================================
//  19 · Hasta dónde llegas
//  Una bombilla con un valle nevado dentro. Se apaga, entramos en ella, la web se recorre como una
//  carretera hasta un cartel sin nombre, y los pueblos se encienden uno a uno hasta que la bombilla vuelve a lucir.
//  Imagen 3D en 3d/ (Blender): work/bo (bombilla), work/fr (carretera) y work/ca (cartel). Luz, nieve y textos, aquí.
// =====================================================================
Reel.config({ ctaTop: 868, grain: true });
const T = { hoy: W(1, 'hoy').start, web: W(2, 'web').start, para: W(2, 'pueblo').start + .12, y3: L(3).start, tiempo: W(3, 'tiempo').start, llama: W(3, 'llama').start,
  una: L(4).start, dice: W(4, 'dice').start, p1: W(4, 'pueblo').start, p2: W(4, 'pueblo', 1).start, p3: W(4, 'hasta').start, llegas: W(4, 'llegas').start, llame: W(4, 'llame').start, dudar: W(4, 'dudar').start, cta: CTA.start };
const F0 = 135, F1 = Math.floor(T.para * 30), IN = 4.5;                 // fotogramas de carretera
// ---- bombilla: imagen de 992 x 1660 partes; globo en (.5, .693) de la imagen
const BW = 963, BH = 1611, BX = 540 - BW / 2, BY = -357, g = (x, y) => [BX + x * BW, BY + y * BH];
const parpadeo = t => {                                                  // tensión del filamento, de 0 a 1,15
  const caidas = [[.10, .10, .55], [.62, .07, .75], [.74, .05, .35], [1.35, .12, .8], [1.56, .06, .5], [2.02, .10, .9], [2.18, .22, .72], [2.72, .08, .95], [2.86, .34, .80], [3.28, .46, .74]];
  if (t >= T.hoy + .16) return 0; if (t >= T.hoy) return 1.35 * (1 - .25 * seg(t, T.hoy, T.hoy + .16));
  let k = 1 - .06 * Math.sin(t * 61) * Math.sin(t * 23); caidas.forEach(([a, d, f]) => { k -= f * E.io2(seg(t, a, a + .035)) * (1 - E.io2(seg(t, a + d, a + d + .06))); });
  return clamp(k, .04, 1.2);
};
const brillo = t => t < 10 ? parpadeo(t) : (t < T.dudar ? 0 : 1.25 - .25 * E.out(seg(t, T.dudar + .12, T.dudar + .9)) + (t < T.dudar + .10 ? -.85 + 8.5 * (t - T.dudar) : 0));
// giro amortiguado del cable
const vaiven = t => t < 10 ? 1.5 * Math.cos(t * 1.9 + .5) * Math.exp(-t * .10) : 1.15 * Math.exp(-(t - T.dudar) * .35) * Math.sin((t - T.dudar) * 2.1) * (t > T.dudar ? 1 : 0);

// ---------------------------------------------------------------- anochecer detrás de la bombilla
Reel.scene({
  name: 'anochecer', z: 1,
  build(r) {
    el('div', 'cielo', r); this.sol = el('div', 'resol', r); this.cal = el('div', 'calor', r);
    const R = rng(7), cresta = (y, a, n, s) => { let p = `M-60 2000 L-60 ${y}`; for (let i = 0; i <= n; i++) { const x = -60 + 1200 * i / n; p += ` L${x.toFixed(0)} ${(y - a * (.5 + .5 * Math.sin(i * s + s * 9) * Math.cos(i * s * .37)) - a * .22 * R()).toFixed(0)}`; } return p + ' L1140 2000 Z'; };
    this.s1 = el('div', 'sierra', r, `<svg width="1080" height="1920" style="overflow:visible"><path d="${cresta(1235, 120, 46, .31)}" fill="#1d1c6b"/></svg>`);
    this.s2 = el('div', 'sierra', r, `<svg width="1080" height="1920" style="overflow:visible"><path d="${cresta(1330, 95, 60, .43)}" fill="#0a0d40"/></svg>`);
  },
  update(t, r) {
    const on = t < IN + .5 || t > T.p1 - .7; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const b = brillo(t), z = t < 10 ? 1 + .9 * E.in(seg(t, T.hoy + .2, IN + .25)) : 1 + .5 * (1 - E.io(seg(t, T.llegas, T.dudar)));
    this.s1.style.transform = `scale(${1 + (z - 1) * .35})`; this.s2.style.transform = `scale(${1 + (z - 1) * .7})`;
    this.cal.style.opacity = clamp(b) * .85; this.sol.style.opacity = t < 10 ? .55 + .45 * clamp(b) : .8;
    r.style.filter = `blur(${5 + 8 * (z - 1)}px) brightness(${.50 + .62 * clamp(b, 0, 1.2)})`;
  }
});

// ---------------------------------------------------------------- la bombilla
const RUTA = /*via*/{"via":[[0.624,0.916],[0.617,0.909],[0.61,0.902],[0.602,0.895],[0.594,0.889],[0.586,0.882],[0.578,0.877],[0.569,0.872],[0.558,0.868],[0.545,0.866],[0.533,0.865],[0.52,0.865],[0.508,0.864],[0.499,0.863],[0.491,0.861],[0.487,0.859],[0.485,0.856],[0.484,0.853],[0.484,0.85],[0.486,0.846],[0.488,0.842],[0.492,0.838],[0.496,0.834],[0.502,0.829],[0.509,0.824],[0.517,0.819],[0.526,0.814],[0.534,0.808],[0.542,0.804],[0.551,0.8],[0.561,0.797],[0.571,0.795],[0.58,0.793],[0.59,0.791],[0.597,0.79],[0.603,0.787],[0.608,0.784],[0.612,0.781],[0.615,0.777],[0.616,0.774],[0.616,0.77],[0.615,0.766],[0.612,0.761],[0.606,0.755],[0.598,0.749],[0.588,0.744],[0.576,0.74],[0.565,0.736],[0.553,0.733],[0.544,0.73],[0.535,0.728],[0.526,0.726],[0.518,0.725],[0.51,0.725],[0.503,0.724],[0.497,0.723],[0.491,0.722],[0.487,0.721],[0.483,0.72],[0.48,0.72],[0.478,0.719],[0.477,0.717],[0.477,0.716],[0.479,0.713],[0.482,0.709],[0.488,0.703],[0.496,0.695],[0.504,0.688],[0.512,0.679],[0.52,0.67],[0.526,0.66],[0.531,0.65],[0.536,0.639],[0.54,0.628],[0.544,0.617],[0.547,0.606],[0.55,0.595],[0.551,0.586],[0.551,0.578],[0.551,0.572],[0.549,0.567],[0.547,0.564],[0.545,0.563],[0.543,0.563],[0.542,0.564]],"pueblos":[[0.4171,0.824],[0.684,0.7552],[0.406,0.6941]]}/*fin*/;                                         // la carretera del valle, en partes de la imagen (3d/bombilla.py la escribe en bo/via.json)
Reel.scene({
  name: 'bombilla', z: 12,
  build(r) {
    this.halo = el('div', 'halo', r); this.g = css(el('div', 'bombi', r), { left: 0, top: 0, width: '1080px', height: '1920px' });
    const im = (n, c = '') => css(el('img', c, this.g), { left: BX + 'px', top: BY + 'px', width: BW + 'px', height: BH + 'px' });
    this.i = {};
    ['off', 'l1', 'l2', 'l3', 'todo', 'fil'].forEach(n => { this.i[n] = im(n); this.i[n].src = `bo/${n}.png`; });
    this.bl = css(im('bloom', 'bloom'), {}); this.bl.src = 'bo/todo.png';
    this.cable = css(el('div', 'cable', this.g), { left: '529px', top: '-2400px', width: '22px', height: 2400 + BY + 60 + 'px' });
    this.gf = css(el('div', 'glofil', this.g), { left: g(.5, 0)[0] - 330 + 'px', top: g(0, .535)[1] - 300 + 'px' });
    this.svg = el('div', 'rutas', this.g, `<svg width="1080" height="1920" style="left:0;top:0;overflow:visible"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path class="r1" stroke="#0A22F1" stroke-width="13" opacity=".75"/><path class="r2" stroke="#9CC8FF" stroke-width="6"/><path class="r3" stroke="#fff" stroke-width="2.4"/></g><circle class="rc" r="9" fill="#fff"/></svg>`);
    const p = RUTA.via.map(q => g(...q)); this.p = p; const d = 'M' + p.map(q => q.map(v => v.toFixed(1)).join(' ')).join(' L');
    this.pa = [...this.svg.querySelectorAll('path')]; this.pa.forEach(e => e.setAttribute('d', d)); this.len = this.pa[0].getTotalLength(); this.rc = this.svg.querySelector('circle');
    this.onda = el('div', 'onda', r);
  },
  // encuadre: zoom z con el punto (cx, cy) de la escena llevado a (540, dy)
  cam(t) {
    if (t < 10) { const k = E.in(seg(t, T.hoy + .10, IN + .28)), z = 1 + .05 * E.io2(seg(t, 0, T.hoy)) + 6.5 * k, [fx, fy] = g(.50, .865); return { z, fx, fy, dx: lerp(fx, 540, E.io(seg(t, T.hoy + .1, IN))), dy: lerp(fy, 1080, E.io(seg(t, T.hoy + .1, IN))) }; }
    const k = E.io(seg(t, T.llegas + .10, T.dudar - .05)), z = lerp(1.78 - .22 * E.io2(seg(t, T.p1 - .5, T.llegas + .3)), 1, k), [fx, fy] = g(.50, .78);
    return { z, fx, fy, dx: lerp(540, fx, k), dy: lerp(830, fy, k) };
  },
  update(t, r) {
    const on = t < IN + .35 || t > T.p1 - .62; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const c = this.cam(t), b = brillo(t), o = this.i, set = (n, v) => { o[n].style.opacity = v; o[n].style.display = v > .003 ? 'block' : 'none'; };
    const sube = 742 * E.io(seg(t, T.cta - .62, T.cta + .25));
    this.g.style.transform = `translate(${c.dx - c.fx}px,${c.dy - c.fy - sube}px)`; this.g.style.transformOrigin = '0 0';
    this.g.style.transform = `translate(0,${-sube}px) translate(${c.dx}px,${c.dy}px) scale(${c.z}) translate(${-c.fx}px,${-c.fy}px) translate(540px,-700px) rotate(${vaiven(t)}deg) translate(-540px,700px)`;
    if (t < 10) { const k = clamp(b); ['l1', 'l2', 'l3', 'todo'].forEach(n => set(n, 0)); set('fil', k); set('off', 1); r.style.opacity = 1 - E.io2(seg(t, IN + .02, IN + .30)); }
    else {
      const e = [['off', 1], ['l1', E.out(seg(t, T.p1 + .02, T.p1 + .30))], ['l2', E.out(seg(t, T.p2 + .02, T.p2 + .30))], ['l3', E.out(seg(t, T.p3 + .02, T.p3 + .30))], ['todo', clamp(b)]];
e.forEach(([n, v], i) => set(n, i < 4 && e[i + 1][1] >= 1 ? 0 : v)); set('fil', 0); r.style.opacity = 1;
    }
    const gl = Math.max(0, b); this.bl.style.opacity = clamp(gl * .34); this.bl.style.display = gl > .02 ? 'block' : 'none'; this.gf.style.opacity = clamp(gl * .9); this.gf.style.transform = `scale(${.8 + .35 * gl})`;
    this.halo.style.opacity = clamp(gl * .8); this.halo.style.transform = `translate(${c.dx - 540}px,${c.dy - c.fy - sube}px) scale(${.75 + .35 * gl})`;
    // la ruta se dibuja pueblo a pueblo
    const u = .30 * E.io(seg(t, T.p1 - .35, T.p1 + .12)) + .22 * E.io(seg(t, T.p2 - .28, T.p2 + .10)) + .23 * E.io(seg(t, T.p3 - .35, T.p3 + .12)) + .25 * E.io(seg(t, T.p3 + .22, T.llegas + .35));
    this.svg.style.display = t > 10 && u > 0 ? 'block' : 'none';
    if (t > 10) { this.pa.forEach(p => { p.style.strokeDasharray = `${this.len * u} ${this.len * 2}`; }); const q = this.pa[0].getPointAtLength(this.len * u); this.rc.setAttribute('cx', q.x); this.rc.setAttribute('cy', q.y); this.rc.style.opacity = u > .02 && u < .995 ? 1 : 0; this.svg.style.opacity = 1 - .45 * E.io(seg(t, T.dudar, T.dudar + .6)); }
    // onda de luz al encenderse
    const w = seg(t, T.dudar + .04, T.dudar + .75); this.onda.style.display = w > 0 && w < 1 ? 'block' : 'none'; this.onda.style.transform = `translate(0,${-sube}px) scale(${.3 + 3.4 * E.out(w)})`; this.onda.style.opacity = .55 * (1 - w);
  }
});

// ---------------------------------------------------------------- la carretera y el cartel
const CART = { x: 167, y: 553, w: 793, h: 415 };                         // placa en el plano final (se ajusta en ca/)
const letras = (p, s, c) => { const e = el('div', c, p); s.split('').forEach(ch => css(el('span', 'ch', e, ch === ' ' ? '&nbsp;' : ch), {})); return e; };
Reel.scene({
  name: 'carretera', z: 10,
  build(r) {
    this.c = css(el('div', 'ctr', r), { left: 0, top: 0, width: '1080px', height: '1920px', transformOrigin: '0 0' });
    this.pl = Piezas.Placa(this.c, { dir: 'fr', pasos: [[F0, F1 + 1, 1]] }); css(this.pl.el, { transformOrigin: '0 0' });
    const im = n => { const i = css(el('img', '', this.c), { left: 0, top: 0, width: '1080px', height: '1920px' }); i.src = `ca/${n}.jpg`; return i; };
    this.sin = im('sin'); this.tapa = css(el('div', '', this.c), { left: '204px', top: '598px', width: '720px', height: '331px', borderRadius: '8px', background: 'linear-gradient(170deg,#18164a,#171547)' }); this.far = im('faros'); this.enc = im('encendido');
    this.tx = css(el('div', 'placa-tx', this.c), { left: CART.x + 'px', top: CART.y + 'px', width: CART.w + 'px', height: CART.h + 'px' });
    this.q = el('div', 'pregunta txt', this.tx); this.q.dataset.text = 'pregunta'; this.q1 = letras(this.q, '¿Llegáis', 'ql'); this.q2 = letras(this.q, 'hasta aquí?', 'ql b'); this.cur = el('i', 'cursor', this.tx);
    this.n = el('div', 'nombre txt', this.tx); this.nl = letras(this.n, 'Valdelumbre', 'nl'); this.si = el('div', 'si txt', this.tx, 'Sí, llegamos');
    this.bar = el('div', 'barra', r, '<div class="bx"></div><svg width="30" height="34" style="left:34px;top:24px"><rect x="3" y="14" width="24" height="18" rx="5" fill="#9CC8FF"/><path d="M8 14V10a7 7 0 0 1 14 0v4" fill="none" stroke="#9CC8FF" stroke-width="3.6"/></svg><span class="url txt">tunegocio.es</span><i class="pr"></i>');
  },
  update(t, r) {
    const fin = T.p1 + .12, on = t > IN - .02 && t < fin; r.style.display = on ? 'block' : 'none'; if (!on) return; r.style.zIndex = t > T.p1 - .36 ? 89 : t > 10 ? 20 : 10;   // al final, por encima del velo: la etiqueta no cambia de tono
    const kEnt = E.io2(seg(t, IN, IN + .28)), parado = t >= F1 / 30;
    const f2 = t < T.una ? 0 : (t < T.una + .06 ? .6 : t < T.una + .13 ? .1 : 1), giro = E.io(seg(t, T.llama - .10, T.llama + .95));
    this.sin.style.display = this.tapa.style.display = this.far.style.display = parado ? 'block' : 'none'; this.enc.style.display = f2 > 0 ? 'block' : 'none'; this.enc.style.opacity = f2;
    const m = lerp(135, -45, giro); this.far.style.webkitMaskImage = giro > 0 ? `linear-gradient(98deg,#000 ${m - 34}%,transparent ${m}%)` : 'none'; if (giro >= 1) this.far.style.display = 'none';
    // pregunta escrita y borrada
    const l = [...this.q1.children, ...this.q2.children], N = l.length, w = Math.floor(N * seg(t, T.y3 + .05, T.tiempo - .15) + 1e-6) - Math.floor(N * seg(t, T.tiempo + .16, T.llama + .02) + 1e-6);
    l.forEach((e, i) => { e.style.opacity = i < w ? 1 : 0; }); this.q.style.display = t < T.una && w > 0 ? 'block' : 'none';
    const at = l[Math.max(0, Math.min(N - 1, w - 1))], base = this.tx.getBoundingClientRect(), s0 = base.width / CART.w || 1, rc = at.getBoundingClientRect();
    const cv = t > T.para + .25 && t < T.llama + .30; this.cur.style.display = cv && (w > 0 ? 1 : Math.floor(t * 2.6) % 2) ? 'block' : 'none';
    if (w > 0) css(this.cur, { left: (rc.right - base.left) / s0 + 6 + 'px', top: (rc.top - base.top) / s0 + 12 + 'px' }); else css(this.cur, { left: '92px', top: '82px' });
    // nombre del pueblo
    const nk = [...this.nl.children]; this.n.style.display = t > T.dice - .45 ? 'block' : 'none';
    nk.forEach((e, i) => { const k = seg(t, T.dice - .42 + i * .042, T.dice - .42 + i * .042 + .22); e.style.opacity = k > 0 ? Math.min(1, k * 3) : 0; e.style.transform = `translateY(${(1 - E.back(k)) * -46}px) scale(${1 + .5 * (1 - E.out(k))})`; });
    const sk = E.expo(seg(t, T.dice + .30, T.dice + .7)), st = E.io2(seg(t, T.p1 - .62, T.p1 - .34)); this.si.style.display = sk > 0 ? 'block' : 'none'; this.si.style.opacity = sk * (1 - st); this.si.style.transform = `translateY(${(1 - sk) * 40}px)`; this.n.style.transform = `translateY(${lerp(58, 108, 1 - sk * (1 - st))}px)`;
    // empuje lento y salida: el cartel se encoge hasta ser la etiqueta del pueblo
    const push = parado ? 1 + .055 * E.io2(seg(t, F1 / 30, T.llama + 1)) + .02 * E.io2(seg(t, T.una, T.p1)) : 1, sal = E.io(seg(t, T.p1 - .62, T.p1 + .10)), cx = CART.x + CART.w / 2, cy = CART.y + CART.h / 2;
    const D = ETQ.pos(0, t), s = lerp(push, D.w / CART.w, sal), X = lerp(cx, D.x, sal), Y = lerp(cy, D.y, sal), golpe = t > T.una ? 5 * Math.exp(-(t - T.una) * 9) * Math.sin((t - T.una) * 70) : 0;
    this.c.style.transform = `translate(${X + golpe}px,${Y}px) scale(${s}) translate(${-cx}px,${-cy}px)`;
    const ik = E.io(seg(t, T.p1 - .66, T.p1 - .36)), q = (a, b) => lerp(0, 1, ik) * a; this.c.style.clipPath = ik > 0 ? `inset(${q(CART.y)}px ${q(1080 - CART.x - CART.w)}px ${q(1920 - CART.y - CART.h)}px ${q(CART.x)}px round ${ik * 34}px)` : 'none';
    r.style.opacity = kEnt;
    const bk = E.expo(seg(t, T.web - .45, T.web + .1)) * (1 - E.io(seg(t, T.p1 - .75, T.p1 - .40))), ap = E.io2(seg(t, T.llama + .2, T.llama + .8)) * (1 - f2); this.bar.style.transform = `translateY(${(1 - bk) * 90}px)`; this.bar.style.opacity = bk * (1 - .65 * ap);
    this.bar.querySelector('.pr').style.width = 640 * E.io2(seg(t, T.web - .2, T.para)) + 'px'; this.bar.querySelector('.pr').style.opacity = 1 - seg(t, T.para + .1, T.para + .5);
    return this.pl.update(t);
  }
});

// ---------------------------------------------------------------- etiquetas: el mismo cartel, un pueblo cada una
const ETQ = {
  nom: ['Valdelumbre', 'Peñalume', 'Castrofaro'], an: [.36, .695, .31], al: [.925, .680, .664],
  pos(i, t) { const b = Reel.scenes.find(s => s.name === 'bombilla'), c = b.cam(Math.max(t, 10.1)), [x, y] = g(this.an[i], this.al[i]), z = c.z, w = lerp(336, 350, E.io(seg(t, T.llegas, T.dudar))); return { x: c.dx + (x - c.fx) * z, y: c.dy + (y - c.fy) * z, w, z, c }; }
};
Reel.scene({
  name: 'etiquetas', z: 91,
  build(r) {
    this.e = ETQ.nom.map((n, i) => { const e = el('div', 'etq', r); el('div', 'et-tx txt', e, n); return e; });
    const c = this.e[0]; this.tel = el('div', 'tel', c, '<i class="o1"></i><i class="o2"></i><svg viewBox="0 0 24 24" width="56" height="56"><path fill="#fff" d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>');
    this.sub = el('div', 'et-sub txt', c, 'te está llamando');
  },
  update(t, r) {
    const on = t > T.p1 - .02 && t < T.cta + .1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const ll = E.expo(seg(t, T.llame - .12, T.llame + .30)), fin = E.io(seg(t, T.cta - .55, T.cta - .15));
    this.e.forEach((e, i) => {
      const p = ETQ.pos(i, t), t0 = [T.p1 + .08, T.p2, T.p3][i], k = i ? E.back(seg(t, t0 - .04, t0 + .30)) : (t >= T.p1 + .10 ? 1 : 0), sale = i ? E.io(seg(t, T.llame - .45, T.llame - .12)) : 0;
      let w = p.w, h = w * .34, x = p.x, y = p.y; if (!i) { w = lerp(w, 640, ll); h = lerp(h, 156, ll); x = lerp(x, 540, ll); y = lerp(y, 1150, ll); }
      const tim = !i && ll > .5 ? Math.sin(t * 58) * 5 * Math.max(0, Math.sin((t - T.llame) * 5.2)) * (1 - seg(t, T.dudar + .5, T.dudar + 1)) : 0;
      css(e, { display: k > 0 && sale < 1 && fin < 1 ? 'block' : 'none', left: x - w / 2 + tim + 'px', top: y - h / 2 + 'px', width: w + 'px', height: h + 'px', opacity: Math.min(1, k * 3) * (1 - sale) * (1 - fin), transform: `translateY(${(1 - Math.min(1, k)) * -60 + fin * 60}px) scale(${.5 + .5 * k})` });
      const tx = e.querySelector('.et-tx'); if (!i) { css(tx, { left: lerp(0, 176, ll) + 'px', top: lerp(h / 2 - 34, 24, ll) + 'px', width: lerp(w, 440, ll) + 'px', fontSize: lerp(44, 58, ll) + 'px', textAlign: ll > .5 ? 'left' : 'center' }); } else css(tx, { left: 0, top: h / 2 - 34 + 'px', width: w + 'px' });
    });
    this.sub.style.opacity = ll; this.tel.style.opacity = ll; this.tel.style.transform = `scale(${E.back(seg(t, T.llame - .02, T.llame + .30))}) rotate(${Math.sin(t * 46) * 9 * (t > T.llame ? Math.max(0, Math.sin((t - T.llame) * 5.2)) : 0)}deg)`;
    [['.o1', 0], ['.o2', .32]].forEach(([q, d]) => { const k = ((t - T.llame + 3 - d) % .9) / .9, o = this.tel.querySelector(q); o.style.transform = `scale(${1 + k * .75})`; o.style.opacity = .6 * (1 - k); });
  }
});

// ---------------------------------------------------------------- nieve, polvo de luz y velos
const avance = t => { const v = 27, fr = 1.75, a = T.para - fr; if (t < a) return v * (t - 4.5); const u = seg(t, a, T.para); return v * (a - 4.5) + v * fr * (u - u ** 3 + u ** 4 / 2); };
Reel.scene({
  name: 'nieve', z: 40,
  build(r) { this.cv = el('canvas', '', r); this.cv.width = 1080; this.cv.height = 1920; this.x = this.cv.getContext('2d'); const R = rng(21); this.f = Array.from({ length: 90 }, () => [R() * 1200 - 60, R() * 2100, R(), R() * 6.28]); this.p = Array.from({ length: 230 }, () => [(R() - .5) * 12, (R() - .42) * 7, R() * 34, R()]); },
  update(t) {
    const c = this.x; c.clearRect(0, 0, 1080, 1920); const road = t > IN + .12 && t < T.p1 - .45;
    if (!road) {                                                       // copos alrededor de la bombilla, tres profundidades
      const b = clamp(brillo(t)), k = t < 10 ? 1 - seg(t, IN - .2, IN + .12) : seg(t, T.p1 - .45, T.p1 - .1);
      this.f.forEach(([x, y, d, p]) => { const z = d < .82 ? d : 1 + (d - .82) * 7, rr = 1.8 + z * 3.4, yy = (y + t * (46 + 92 * z)) % 2100 - 90, xx = x + Math.sin(t * .8 + p) * (12 + 16 * z), bl = z > 1 ? .20 : .62, g2 = c.createRadialGradient(xx, yy, 0, xx, yy, rr * (z > 1 ? 2.4 : 1.2)); const w = b * Math.max(0, 1 - Math.hypot(xx - 540, yy - 640) / 900); g2.addColorStop(0, `rgba(${lerp(200, 255, w)},${lerp(215, 214, w)},${lerp(255, 160, w)},${bl * k})`); g2.addColorStop(z > 1 ? .5 : .55, `rgba(${lerp(200, 255, w)},${lerp(215, 205, w)},${lerp(255, 150, w)},${bl * .7 * k})`); g2.addColorStop(1, 'rgba(200,215,255,0)'); c.fillStyle = g2; c.fillRect(xx - 60, yy - 60, 120, 120); });
    } else {                                                           // copos que vienen a los faros: rayas con la velocidad
      const a = avance(t), v = (avance(t + .012) - avance(t - .012)) / 1, luz = t < 4.8 ? .12 : (t < T.una ? 1 - .85 * E.io(seg(t, T.llama, T.llama + .9)) : 1);
      c.lineCap = 'round'; this.p.forEach(([x, y, z0, q]) => { const z = ((z0 - a - t * .9) % 34 + 34) % 34 + 2.6, yy = y - ((t * .55 + q * 3) % 1) * .8, f = 1925, xo = x + Math.sin(t + q * 6) * .1, px = 540 + f * xo / z, py = 985 - f * yy / z, z2 = z + Math.max(.001, v), qx = 540 + f * xo / z2, qy = 985 - f * yy / z2; if (px < -200 || px > 1280 || py > 2100 || py < -200) return; c.strokeStyle = `rgba(225,234,255,${(.62 * luz * clamp((30 - z) / 18) * clamp(z / 3)).toFixed(3)})`; c.lineWidth = clamp(22 / z, 1.4, 8); c.beginPath(); c.moveTo(px, py); c.lineTo(qx, qy + .5); c.stroke(); });
    }
  }
});
Reel.scene({
  name: 'velo', z: 88,
  build(r) { this.v = el('div', 'velo', r); this.n = el('div', 'noche', r); },
  update(t) {
    this.v.style.opacity = t > IN && t < T.cta ? 1 : .75; $('#capScrim').style.opacity = 1 - E.io(seg(t, T.cta - .5, T.cta + .2));
    this.n.style.opacity = .80 * E.io2(seg(t, T.hoy + .16, T.hoy + .3)) * (1 - seg(t, IN, IN + .3)) * .4;
    $('#brand').style.opacity = 1 - E.io(seg(t, T.cta - .5, T.cta - .1));
  }
});

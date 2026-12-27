// =====================================================================
//  33 · Si abriera una inmobiliaria, no llamaría a un solo «se vende particular».
//  Una mesa de oficina vista desde arriba y una sola cámara que viaja por ella sin cortes:
//  teléfono descolgado con el cable cortado y un cartel «SE VENDE PARTICULAR» → la tecla 3 →
//  la tecla 1 → mapa del barrio → página de Chamberí → noche y WhatsApp → tarjeta que se pega
//  en el teléfono → tablet del programa y web → nueve mesas iguales → la nuestra suena.
//  Sin 3D y sin música.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  si: L(1).start, no: W(1, 'no').start, part: W(1, 'particular').start, que: W(1, 'que').start, ellos: W(1, 'ellos').start,
  L2: L(2).start, tres: W(2, 'tres').start,
  L3: L(3).start, pagina: W(3, 'página').start, cada: W(3, 'cada').start, barrio: W(3, 'barrio').start, vendes: W(3, '¿vendes').start,
  cham: W(3, 'chamberí').start, dueno: W(3, 'dueño').start, calle: W(3, 'calle').start, tel: W(3, 'teléfono').start, L3e: L(3).end,
  L4: L(4).start, once: W(4, 'once').start, contesta: W(4, 'contesta').start, metros: W(4, 'metros').start, planta: W(4, 'planta').start,
  llamada: W(4, 'llamada').start, prep: W(4, 'preparada').start, L4e: L(4).end,
  L5: L(5).start, piso: W(5, 'piso').start, vez: W(5, 'vez').start, programa: W(5, 'programa').start, sale: W(5, 'sale').start, web: W(5, 'web').start, L5e: L(5).end,
  L6: L(6).start, todas: W(6, 'todas').start, yo: W(6, 'yo').start, laque: W(6, 'que').start,
  L7: L(7).start, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));

// ---------------------------------------------------------------- piezas
const KEYS = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#'];
// teléfono de oficina visto desde arriba (sin auricular): 700 x 600
function telefono(id, gris) {
  const c1 = gris ? '#b9bcbf' : '#efe6d2', c2 = gris ? '#8d9195' : '#cfc2a6', c3 = gris ? '#6f7377' : '#a8977a';
  let keys = '';
  KEYS.forEach((k, i) => {
    const x = 330 + (i % 3) * 100, y = 270 + Math.floor(i / 3) * 70;
    keys += `<g><rect x="${x}" y="${y + 6}" width="88" height="56" rx="12" fill="${c3}"/><rect x="${x}" y="${y}" width="88" height="56" rx="12" fill="url(#${id}k)"/>
    <text x="${x + 44}" y="${y + 40}" text-anchor="middle" font-family="Poppins" font-weight="600" font-size="34" fill="${gris ? '#4d5054' : '#3a3226'}">${k}</text></g>`;
  });
  return `<svg width="700" height="600" viewBox="0 0 700 600"><defs>
  <linearGradient id="${id}b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${c1}"/><stop offset=".55" stop-color="${c1}"/><stop offset="1" stop-color="${c2}"/></linearGradient>
  <linearGradient id="${id}k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${gris ? '#d7d9db' : '#fbf6ea'}"/><stop offset="1" stop-color="${gris ? '#c3c6c9' : '#e6dcc6'}"/></linearGradient>
  <radialGradient id="${id}l" cx=".3" cy=".2" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
  <path d="M60 110 Q60 70 100 70 H600 Q640 70 640 110 L660 520 Q662 570 612 570 H88 Q38 570 40 520 Z" fill="url(#${id}b)"/>
  <path d="M60 110 Q60 70 100 70 H600 Q640 70 640 110 L660 520 Q662 570 612 570 H88 Q38 570 40 520 Z" fill="url(#${id}l)"/>
  <path d="M90 100 H610 Q624 100 624 116 V214 Q624 230 608 230 H92 Q76 230 76 214 V116 Q76 100 90 100 Z" fill="${c2}" opacity=".75"/>
  <ellipse cx="160" cy="165" rx="62" ry="40" fill="${c3}" opacity=".6"/><ellipse cx="540" cy="165" rx="62" ry="40" fill="${c3}" opacity=".6"/>
  <rect x="70" y="270" width="220" height="110" rx="12" fill="#2b2f2a"/><rect x="80" y="280" width="200" height="90" rx="8" fill="#56604f"/>
  ${keys}<rect x="80" y="420" width="200" height="46" rx="10" fill="${c2}"/><rect x="80" y="484" width="200" height="46" rx="10" fill="${c2}"/></svg>`;
}
const AURICULAR = (gris) => `<svg width="620" height="170" viewBox="0 0 620 170"><defs><linearGradient id="au${gris ? 'g' : ''}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${gris ? '#cfd2d4' : '#fbf3e2'}"/><stop offset=".6" stop-color="${gris ? '#b4b8bb' : '#e9dec6'}"/><stop offset="1" stop-color="${gris ? '#8f9397' : '#c7b897'}"/></linearGradient></defs>
<path d="M30 40 Q30 10 70 10 H170 Q205 10 210 40 L220 62 H400 L410 40 Q415 10 450 10 H550 Q590 10 590 40 V130 Q590 160 550 160 H450 Q415 160 410 130 L400 108 H220 L210 130 Q205 160 170 160 H70 Q30 160 30 130 Z" fill="url(#au${gris ? 'g' : ''})"/>
<path d="M60 34 H180 M440 34 H560" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".55"/></svg>`;
// cable rizado del auricular al cuerpo
function rizo(x1, y1, x2, y2, n, col) {
  let d = `M${x1} ${y1}`; const dx = (x2 - x1) / n, dy = (y2 - y1) / n, L = Math.hypot(dx, dy), nx = -dy / L * 16, ny = dx / L * 16;
  for (let i = 1; i <= n; i++) { const s = i % 2 ? 1 : -1; d += ` Q${x1 + dx * (i - .5) + nx * s} ${y1 + dy * (i - .5) + ny * s} ${x1 + dx * i} ${y1 + dy * i}`; }
  return `<path d="${d}" stroke="${col}" stroke-width="11" fill="none" stroke-linecap="round"/>`;
}
const CARTEL = `<svg width="330" height="230" viewBox="0 0 330 230"><rect x="4" y="4" width="322" height="222" rx="10" fill="#FF7A1A"/><rect x="18" y="18" width="294" height="194" rx="6" fill="none" stroke="#1d1306" stroke-width="5"/>
<circle cx="165" cy="12" r="7" fill="#7a4410"/><text x="165" y="96" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="66" fill="#1d1306">SE VENDE</text>
<text x="165" y="146" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="34" fill="#1d1306" letter-spacing="3">PARTICULAR</text>
<text x="40" y="192" font-family="Poppins" font-weight="600" font-size="26" fill="#1d1306">Tel.</text><path d="M100 194 H290" stroke="#1d1306" stroke-width="3" stroke-dasharray="10 7"/></svg>`;

function movilW(parent, x, y, rot, inner, w = 360, h = 740) {
  const m = css(el('div', 'mv', parent), { left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px', transform: `rotate(${rot}deg)` });
  const p = css(el('div', 'pan', m, inner), { width: w - 24 + 'px', height: h - 24 + 'px' });
  return { m, p };
}

// ---------------------------------------------------------------- mundo
const DESK_W = 2200, DESK_H = 2600, GX = 2600, GY = 3000;
const P0 = { x: 200, y: 300 };                       // teléfono
const KEY = n => { const i = KEYS.indexOf(n); return { x: P0.x + 374 + (i % 3) * 100, y: P0.y + 298 + Math.floor(i / 3) * 70 }; };
const BARRIOS = [['Chamberí', 420, 260], ['Tetuán', 250, 120], ['Salamanca', 700, 300], ['Retiro', 640, 610], ['Arganzuela', 280, 690]];
// cámara: [t, cx, cy, s]
const K1 = KEY('1'), K3 = KEY('3');
const CAM = [
  [0, 550, 560, 1.45], [6.3, 550, 575, 1.58],
  [T.L2 - .1, 550, 575, 1.58], [T.tres + .05, K3.x, K3.y + 60, 4.2], [T.L3 - .15, K3.x, K3.y + 60, 4.4],
  [T.L3 + .2, K1.x, K1.y + 60, 4.4], [T.L3 + .55, K1.x, K1.y + 60, 4.4], [T.pagina + .55, 560, 1820, .98], [T.vendes - .2, 560, 1830, 1.02],
  [T.vendes + .45, 790, 1840, 2.12], [T.L3e + .3, 790, 1860, 2.16], [T.L4 - .12, 1120, 1250, 1.0],
  [T.L4 + .4, 1440, 590, 2.2], [T.llamada - .25, 1440, 610, 2.24], [T.prep + .45, 905, 660, .76], [T.L5 - .3, 905, 670, .78],
  [T.L5 + .45, 1480, 1690, 1.2], [T.L5e + .15, 1480, 1700, 1.24],
  [T.todas + .9, 1100, 1300, .13], [T.yo - .05, 1100, 1300, .135], [T.laque + .3, 550, 590, 1.3], [DUR, 550, 600, 1.38]
];
function camara(t) {
  let i = 0; while (i < CAM.length - 2 && t > CAM[i + 1][0]) i++;
  const a = CAM[i], b = CAM[i + 1], k = E.io(seg(t, a[0], b[0]));
  // zoom en escala logarítmica para que los grandes saltos no se aceleren al final
  return { x: lerp(a[1], b[1], k), y: lerp(a[2], b[2], k), s: Math.exp(lerp(Math.log(a[3]), Math.log(b[3]), k)) };
}

let W0, Q = {};
Reel.scene({
  name: 'mundo', z: 2,
  build(r) {
    W0 = css(el('div', 'mundo', r), { left: 0, top: 0, width: DESK_W + 'px', height: DESK_H + 'px', transformOrigin: '0 0' });
    // las otras ocho mesas, iguales, con el teléfono descolgado
    Q.otras = [];
    for (let gx = -1; gx <= 1; gx++) for (let gy = -1; gy <= 1; gy++) {
      if (!gx && !gy) continue;
      const d = css(el('div', 'mesa', W0), { left: gx * GX + 'px', top: gy * GY + 'px' });
      el('div', 'tapete', d);
      const ph = css(el('div', 'tel', d, telefono('g' + gx + gy, true)), { left: P0.x + 'px', top: P0.y + 'px' });
      const au = css(el('div', 'au', d, AURICULAR(true)), { left: P0.x + 60 + 'px', top: P0.y - 150 + 'px', transform: `rotate(${-24 + gx * 9}deg)` });
      css(el('div', 'papel', d), { left: '300px', top: '1250px', transform: `rotate(${gy * 4}deg)` });
      css(el('div', 'tab', d), { left: '1150px', top: '1450px' });
      Q.otras.push({ ph, au, f: (gx + 2) * 1.3 + gy });
    }
    // nuestra mesa
    const m = el('div', 'mesa', W0); el('div', 'tapete', m); el('div', 'luzMesa', m);
    // mapa del barrio
    const mapa = css(el('div', 'mapa', m), { left: '100px', top: '1350px' });
    let calles = '';
    const rr = rng(4);
    for (let i = 0; i < 8; i++) for (let j = 0; j < 8; j++) calles += `<rect x="${18 + i * 110 + (j % 2) * 18}" y="${18 + j * 110}" width="${86 + rr() * 10}" height="${84}" rx="6" fill="#f3eee2"/>`;
    mapa.innerHTML = `<svg width="900" height="900" viewBox="0 0 900 900"><rect width="900" height="900" fill="#dcd6c8"/>${calles}
      <path d="M-20 420 C200 380 600 470 920 400" stroke="#fff" stroke-width="30" fill="none"/><path d="M470 -20 C440 300 520 600 480 920" stroke="#ffe3a1" stroke-width="26" fill="none"/>
      <rect x="560" y="520" width="230" height="170" rx="14" fill="#bcd9ae"/></svg>`;
    Q.pins = BARRIOS.map(([n, x, y], i) => {
      const p = css(el('div', 'pin', mapa, `<i></i><span>¿Vendes en ${n}?</span>`), { left: x + 'px', top: y + 'px' });
      if (i === 0) p.classList.add('uno');
      return p;
    });
    // móvil 1: página de Chamberí
    Q.m1 = movilW(m, 610, 1450, 3, `<div class="pg"><div class="nav"><b>Tu Inmobiliaria</b><i>≡</i></div>
      <div class="k">CHAMBERÍ · MADRID</div><h3>¿Vendes tu piso en Chamberí?</h3><p>Te decimos cuánto vale. Sin compromiso.</p>
      <div class="in" id="fCalle"><span class="ph">Tu calle</span><span class="v"></span></div><div class="in" id="fTel"><span class="ph">Tu teléfono</span><span class="v"></span></div>
      <div class="btn" id="fBtn">Valorar mi piso</div></div>`);
    // móvil 2: WhatsApp de noche
    Q.m2 = movilW(m, 1250, 240, 4, `<div class="wa"><div class="wtop"><b>Tu Inmobiliaria</b><span>en línea</span></div><div class="hora">23:00</div><div class="msgs" id="msgs"></div></div>`);
    // tablet: tu programa
    Q.tab = css(el('div', 'tablet', m, `<div class="tp"><div class="th"><b>Tu programa</b><span>Inmuebles</span></div>
      <div class="row nueva" id="rowN"><i style="background:linear-gradient(160deg,#e7b48a,#b77c55)"></i><div>Ponzano, 18<small>3º · 85 m² · ascensor</small></div><em>Subido</em></div>
      <div class="row"><i style="background:linear-gradient(160deg,#a9c6cf,#6d97a3)"></i><div>Galileo, 40<small>2º · 70 m²</small></div><em>Activo</em></div>
      <div class="row"><i style="background:linear-gradient(160deg,#d8c99c,#a8945f)"></i><div>Españoleto, 7<small>Bajo · 95 m²</small></div><em>Activo</em></div></div>`), { left: '1100px', top: '1400px' });
    // móvil 3: la web
    Q.m3 = movilW(m, 1560, 1330, -3, `<div class="wb"><div class="nav"><b>Tu Inmobiliaria</b><i>≡</i></div><div class="wh">Pisos en Chamberí</div>
      <div class="lst" id="lst"><div class="fp hueco" id="fpN"></div><div class="fp"><i style="background:linear-gradient(160deg,#a9c6cf,#6d97a3)"></i><div>Galileo, 40<small>2º · 70 m²</small></div></div>
      <div class="fp"><i style="background:linear-gradient(160deg,#d8c99c,#a8945f)"></i><div>Españoleto, 7<small>Bajo · 95 m²</small></div></div></div></div>`, 340, 700);
    // teléfono nuestro: cuerpo, cable cortado, auricular, rizo, cartel, pantalla
    Q.cable = css(el('div', 'cable', m, `<svg width="700" height="420" viewBox="0 0 700 420"><path id="cbA" d="M40 400 C40 300 120 250 210 230" stroke="#2c2a27" stroke-width="13" fill="none" stroke-linecap="round"/>
      <path d="M210 230 l18 -10 M210 230 l20 2 M210 230 l14 12" stroke="#c87533" stroke-width="5" stroke-linecap="round"/></svg>`), { left: P0.x - 300 + 'px', top: P0.y + 330 + 'px' });
    Q.cable2 = css(el('div', 'cable', m, `<svg width="300" height="200" viewBox="0 0 300 200"><path d="M20 120 C80 110 140 80 280 30" stroke="#2c2a27" stroke-width="13" fill="none" stroke-linecap="round"/>
      <path d="M20 120 l-18 -8 M20 120 l-20 6 M20 120 l-12 14" stroke="#c87533" stroke-width="5" stroke-linecap="round"/></svg>`), { left: P0.x - 130 + 'px', top: P0.y + 410 + 'px' });
    Q.tel = css(el('div', 'tel', m, telefono('n', false)), { left: P0.x + 'px', top: P0.y + 'px' });
    Q.lcd = css(el('div', 'lcd', Q.tel, '<b>Propietario</b><span>llamada entrante</span>'), {});
    Q.rizo = css(el('div', 'rizo', m, `<svg width="900" height="700" viewBox="0 0 900 700">${rizo(330, 420, 160, 210, 22, '#d9ccb0')}</svg>`), { left: P0.x - 100 + 'px', top: P0.y - 140 + 'px' });
    Q.au = css(el('div', 'au', m, AURICULAR(false)), { left: P0.x - 80 + 'px', top: P0.y - 190 + 'px' });
        Q.cartel = css(el('div', 'cartel', m, CARTEL), { left: P0.x - 30 + 'px', top: P0.y + 390 + 'px' });
    Q.halo = css(el('div', 'halo', m), { left: P0.x - 250 + 'px', top: P0.y - 300 + 'px' });
    // tarjeta de la llamada preparada
    Q.card = css(el('div', 'tarjeta', m, `<div class="tk">LLAMADA PREPARADA</div><b>Lunes, 9:30 · Lucía</b><span>Chamberí · 85 m² · 3º con ascensor</span>`), {});
    // ficha que vuela del programa a la web
    Q.ficha = css(el('div', 'fichaV', m, `<i style="background:linear-gradient(160deg,#e7b48a,#b77c55)"></i><div>Ponzano, 18<small>3º · 85 m² · ascensor</small></div><em>NUEVO</em>`), {});
    // lámpara de noche (luz cálida sobre el móvil)
    Q.noche = el('div', 'noche', m); Q.lampara = el('div', 'lampara', r);
    // número de la idea, como una tecla del teléfono
    Q.num = el('div', 'numK txt', r, '<b>1</b>');
    Q.msgs = Q.m2.p.querySelector('#msgs');
    const M = [['in', 'Hola, quiero vender mi piso', '23:00', T.once - .25], ['out', '¡Hola! Te ayudo ahora mismo.', '23:00', T.contesta],
      ['out', '¿Cuántos metros tiene?', '23:01', T.metros - .15], ['in', '85', '23:01', T.metros + .35], ['out', '¿En qué planta está?', '23:01', T.planta - .1], ['in', '3º, con ascensor', '23:02', T.planta + .4]];
    Q.burb = M.map(([c, x, h, t0]) => ({ e: el('div', 'bu ' + c, Q.msgs, `${x}<s>${h}${c === 'out' ? ' ✓✓' : ''}</s>`), t0 }));
  },
  update(t, r) {
    const c = camara(t);
    // temblor de cámara suave para que nada esté muerto
    const jx = Math.sin(t * .9) * 3, jy = Math.cos(t * .7) * 3;
    W0.style.transform = `translate(${540 - c.x * c.s + jx}px,${820 - c.y * c.s + jy}px) scale(${c.s})`;

    // --- gancho: cartel que se balancea, cable cortado que se separa
    const sw = Math.sin(t * 2.2) * 5 * (1 - .6 * seg(t, 6, 8));
    Q.cartel.style.transform = `rotate(${-8 + sw}deg)`; Q.cartel.style.transformOrigin = '165px 12px';
    const sep = E.out(seg(t, 0, 2.5));
    Q.cable2.style.transform = `translate(${sep * 50}px,${sep * 30}px) rotate(${sep * 6}deg)`;
    // suena: en «ellos» y en el final («a la que llaman»), y la tarjeta se pega en el auricular
    const ring1 = t > T.que + .1 && t < T.L2 - .1, ring2 = t > T.laque - .15;
    const ring = ring1 || ring2;
    const sh = ring ? Math.sin(t * 46) * 2.2 : 0;
    Q.tel.style.transform = `rotate(${sh * .6}deg)`;
    Q.au.style.transform = `translate(${ring ? Math.sin(t * 52) * 6 : 0}px,${ring ? Math.cos(t * 47) * 4 : 0}px) rotate(${-14 + sh}deg)`;
    Q.lcd.style.opacity = ring ? .85 + .15 * Math.sin(t * 12) : 0;
    Q.lcd.querySelector('span').textContent = ring2 ? 'Chamberí · te llama' : 'llamada entrante';
    Q.halo.style.opacity = ring ? .55 + .25 * Math.sin(t * 9) : 0;
    Q.halo.style.transform = `scale(${ring ? 1 + .06 * Math.sin(t * 9) : 1})`;

    // --- uno: chinchetas y página
    Q.pins.forEach((p, i) => {
      const k = E.back(clamp(seg(t, T.pagina + .1 + i * .16, T.pagina + .45 + i * .16)));
      p.style.transform = `translate(-50%,-100%) scale(${k})`; p.style.opacity = k > 0 ? 1 : 0;
    });
    const fc = Q.m1.p.querySelector('#fCalle .v'), ft = Q.m1.p.querySelector('#fTel .v'), fb = Q.m1.p.querySelector('#fBtn');
    const typ = (s, t0, d) => s.slice(0, Math.round(s.length * seg(t, t0, t0 + d)));
    const sc = typ('Calle Fuencarral, 112', T.calle - .2, .8), st = typ('612 48 •• ••', T.tel - .1, .7);
    fc.textContent = sc; ft.textContent = st;
    Q.m1.p.querySelector('#fCalle .ph').style.display = sc ? 'none' : 'inline';
    Q.m1.p.querySelector('#fTel .ph').style.display = st ? 'none' : 'inline';
    const ok = t > T.L3e - .05;
    fb.textContent = ok ? '✓ Te llamamos mañana' : 'Valorar mi piso'; fb.classList.toggle('ok', ok);
    fb.style.transform = `scale(${1 - .06 * inout(t, T.L3e - .2, T.L3e - .05, .12, .15)})`;

    // --- dos: noche y WhatsApp
    const nk = E.io(seg(t, T.L4 - .5, T.L4 + .3)) * (1 - E.io(seg(t, T.L5 - .35, T.L5 + .2)));
    Q.noche.style.opacity = nk; Q.lampara.style.opacity = nk;
    Q.burb.forEach(b => { const k = E.out5(seg(t, b.t0, b.t0 + .3)); b.e.style.display = t > b.t0 ? 'block' : 'none'; b.e.style.transform = `translateY(${(1 - k) * 30}px) scale(${.9 + .1 * k})`; b.e.style.opacity = k; });
    Q.msgs.style.transform = `translateY(${-Math.max(0, Q.burb.filter(b => t > b.t0 + .1).length - 4) * 92}px)`;
    Q.m2.p.querySelector('.hora').style.opacity = 1 - seg(t, T.once - .3, T.once);
    // tarjeta: sale del móvil y se pega en el auricular
    const ck = E.io(seg(t, T.llamada - .1, T.prep + .6));
    const cx = lerp(1290, P0.x + 40, ck), cy = lerp(520, P0.y - 300, ck), arc = Math.sin(ck * Math.PI) * -260;
    Q.card.style.left = cx + 'px'; Q.card.style.top = cy + arc + 'px';
    Q.card.style.transform = `rotate(${lerp(4, -6, ck)}deg) scale(${lerp(.4, 1, E.out(seg(t, T.llamada - .1, T.llamada + .5)))})`;
    Q.card.style.opacity = t > T.llamada - .1 ? 1 : 0;

    // --- tres: fila nueva en el programa y ficha que vuela a la web
    const rn = Q.tab.querySelector('#rowN'), rk = E.out5(seg(t, T.piso - .1, T.piso + .35));
    rn.style.maxHeight = rk * 112 + 'px'; rn.style.opacity = rk; rn.style.background = `rgba(23,128,79,${.16 * inout(t, T.piso, T.sale, .2, .4)})`;
    const fk = E.io(seg(t, T.sale - .2, T.web + .25));
    const fx = lerp(1130, 1588, fk), fy = lerp(1500, 1515, fk) + Math.sin(fk * Math.PI) * -320, fs = 1 + Math.sin(fk * Math.PI) * .7;
    Q.ficha.style.left = fx + 'px'; Q.ficha.style.top = fy + 'px'; Q.ficha.style.transform = `scale(${fs}) rotate(${lerp(0, -3, fk)}deg)`;
    Q.ficha.style.opacity = t > T.sale - .2 && t < T.web + .3 ? 1 : 0;
    const fpN = Q.m3.p.querySelector('#fpN'), lleg = t > T.web + .25;
    fpN.classList.toggle('hueco', !lleg); fpN.innerHTML = lleg ? Q.ficha.innerHTML : '';
    fpN.style.transform = `scale(${lleg ? 1 + .08 * (1 - seg(t, T.web + .25, T.web + .6)) : 1})`;

    // --- todas: las otras mesas «llaman» (auricular que se mueve un poco)
    Q.otras.forEach(o => { o.au.style.marginTop = Math.sin(t * 3 + o.f) * 8 + 'px'; });

    // --- número de la idea
    const nn = t < T.L4 - .3 ? '1' : t < T.L5 - .3 ? '2' : '3';
    Q.num.firstChild.textContent = nn;
    const vis = inout(t, T.L3 + .45, T.L3e, .3, .3) + inout(t, T.L4 - .05, T.L4e, .3, .3) + inout(t, T.L5 - .05, T.L5e, .3, .3);
    Q.num.style.opacity = vis; Q.num.style.transform = `scale(${.7 + .3 * E.back(clamp(vis))})`;
  }
});

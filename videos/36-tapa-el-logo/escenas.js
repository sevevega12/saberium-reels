// =====================================================================
//  36 · Tapa el logo de tu web (formato C · útil)
//  Pared clara con la luz de una ventana y una mesa de madera oscura. Un pulgar enorme tapa el logo
//  de una web de inmobiliaria azul; la cámara se aleja: tres móviles con la misma web. Tres franjas
//  iguales cambian a la vez (buscador, llaves, iconos, azul). El móvil del dueño sube de la mesa con
//  tres pestañas que se juntan en una. Entra «Tu programa de siempre», un piso vuela al móvil y un
//  barrido convierte la web en una propia; el pulgar vuelve a tapar el logo y se sigue sabiendo cuál es.
//  La web propia crece y queda viva detrás del cierre. Sin 3D y sin música.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  tapa: W(1, 'tapa').start, sab: W(1, '¿sabrías').start, tuya: W(1, 'tuya').start,
  L2: L(2).start, b1: W(2, 'buscador').start - .25, b2: W(2, 'la').start, b3: W(2, 'los').start, b4: W(2, 'hasta').start, azul: W(2, 'azul').start,
  L3: L(3).start, dueno: W(3, 'dueño').start, duda: W(3, 'duda').start, entre: W(3, 'entre').start, tres: W(3, 'tres').start,
  y3: W(3, 'y').start, misma: W(3, 'misma').start,
  L4: L(4).start, programa: W(4, 'programa').start, subes: W(4, 'subes').start, pisos: W(4, 'pisos').start, salen: W(4, 'salen').start,
  lo: W(4, 'cambia', 1).start - .4, ve: W(4, 've').start, se: W(4, 'se').start,
  L5: L(5).start, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));

// ---------------------------------------------------------------- piezas
const AZ = '#1F5FD6';
const casa = (s, c = '#fff') => `<svg width="${s}" height="${s}" viewBox="0 0 60 60"><path d="M8 28 L30 8 L52 28 V52 H36 V38 H24 V52 H8 Z" fill="${c}"/></svg>`;
const llave = (s, c = '#fff') => `<svg width="${s}" height="${s}" viewBox="0 0 60 60"><circle cx="20" cy="30" r="11" fill="none" stroke="${c}" stroke-width="6"/><path d="M31 30 H54 M46 30 V40 M53 30 V38" stroke="${c}" stroke-width="6" fill="none" stroke-linecap="round"/></svg>`;
const euro = (s, c = '#fff') => `<svg width="${s}" height="${s}" viewBox="0 0 60 60"><path d="M44 16 A17 17 0 1 0 44 44" fill="none" stroke="${c}" stroke-width="6" stroke-linecap="round"/><path d="M10 26 H34 M10 34 H32" stroke="${c}" stroke-width="5" stroke-linecap="round"/></svg>`;
const lupa = (s, c = '#7a8296') => `<svg width="${s}" height="${s}" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5" stroke="${c}" stroke-width="2.4" fill="none"/><path d="M15 15l6 6" stroke="${c}" stroke-width="2.4"/></svg>`;
// la foto de siempre: unas llaves sobre fondo azul grisáceo
let KID = 0;
const llavesFoto = (w, h) => { const q = 'k' + (KID++); return `<svg width="${w}" height="${h}" viewBox="0 0 376 280" preserveAspectRatio="xMidYMid slice"><defs>
<linearGradient id="${q}g" x1="0" x2="1"><stop offset="0" stop-color="#f6dc8a"/><stop offset=".5" stop-color="#d9a940"/><stop offset="1" stop-color="#a8781f"/></linearGradient>
<radialGradient id="${q}b" cx=".7" cy=".3" r=".9"><stop offset="0" stop-color="#a9bad6"/><stop offset="1" stop-color="#3d5a8c"/></radialGradient></defs>
<rect width="376" height="280" fill="url(#${q}b)"/><ellipse cx="250" cy="200" rx="120" ry="30" fill="#1c2c4a" opacity=".25"/>
<circle cx="225" cy="70" r="26" fill="none" stroke="url(#${q}g)" stroke-width="7"/>
<g transform="rotate(28 250 90)"><circle cx="250" cy="110" r="22" fill="url(#${q}g)"/><circle cx="250" cy="104" r="7" fill="#5a7099"/><rect x="244" y="128" width="12" height="80" rx="3" fill="url(#${q}g)"/><path d="M256 170h12v8h-12zM256 186h16v8h-16zM256 200h10v8h-10z" fill="url(#${q}g)"/></g>
<g transform="rotate(-18 215 100)"><circle cx="205" cy="118" r="18" fill="url(#${q}g)"/><circle cx="205" cy="113" r="6" fill="#5a7099"/><rect x="200" y="133" width="10" height="66" rx="3" fill="url(#${q}g)"/><path d="M190 168h10v7h-10zM186 182h14v7h-14z" fill="url(#${q}g)"/></g></svg>`; };

function webGen(nombre, tapar) {
  return `<div class="web flow"><div class="nav"><span class="logo ${tapar ? 'tapado' : ''}">${casa(24, AZ)}${nombre}</span><span class="ham">≡</span></div>
  <div class="hero">${llavesFoto(348, 280)}<h3>Encuentra la casa de tus sueños</h3></div>
  <div class="busca">${lupa(20)}<span>¿Dónde quieres vivir?</span><b>Buscar</b></div>
  <div class="ico"><div><span>${casa(30)}</span>Comprar</div><div><span>${llave(30)}</span>Vender</div><div><span>${euro(30)}</span>Alquilar</div></div>
  <div class="dest">Destacados</div><div class="fichas"><div class="ficha"><i></i><s>Piso en venta</s></div><div class="ficha"><i></i><s>Piso en venta</s></div></div></div>`;
}
const FP = [['C/ Pureza', '3 hab · terraza', 'linear-gradient(160deg,#e8b88a,#b9805a)'], ['C/ Betis', '2 hab · al río', 'linear-gradient(160deg,#9fc3c9,#5f8f99)'], ['C/ San Jacinto', '4 hab · patio', 'linear-gradient(160deg,#d9c79a,#a48f5e)']];
function webPro() {
  return `<div class="web pro flow"><div class="nav"><span class="logo">Tu Agencia</span><span class="boton">Vender tu piso</span></div>
  <div class="hero2"><div class="k">TRIANA · SEVILLA</div><h3>Triana,<br>piso a piso.</h3><p>Vendemos en tu calle y te contamos cómo va cada visita.</p><b>Valorar mi piso</b></div>
  <div class="lista"><h4>Vendiendo ahora</h4>${FP.map(([a, b, g]) => `<div class="fp"><i style="background:${g}"></i><div>${a}<small>${b}</small></div><em>NUEVO</em></div>`).join('')}</div></div>`;
}
function movil(parent, inner) {
  const m = el('div', 'mv', parent); const p = el('div', 'pan', m, inner || '');
  el('div', 'isla', m); el('div', 'brillo', m); return { m, p };
}
// pulgar con volumen: piel con luz desde la izquierda, uña con brillo, pliegues del nudillo
const PULGAR = `<svg width="340" height="1400" viewBox="0 0 340 1400"><defs>
<linearGradient id="pk" x1="0" x2="1"><stop offset="0" stop-color="#b9774f"/><stop offset=".16" stop-color="#e2a985"/><stop offset=".45" stop-color="#f4c9a6"/><stop offset=".7" stop-color="#e7b089"/><stop offset="1" stop-color="#a9673f"/></linearGradient>
<linearGradient id="pv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5a2e14" stop-opacity=".25"/></linearGradient>
<linearGradient id="un" x1="0" x2="1"><stop offset="0" stop-color="#e3a596"/><stop offset=".45" stop-color="#f6cfc4"/><stop offset="1" stop-color="#d6907f"/></linearGradient></defs>
<path d="M66 1400 C56 900 40 380 48 210 C54 90 104 22 172 22 C244 22 292 92 296 210 C302 360 296 900 284 1400 Z" fill="url(#pk)"/>
<path d="M66 1400 C56 900 40 380 48 210 C54 90 104 22 172 22 C244 22 292 92 296 210 C302 360 296 900 284 1400 Z" fill="url(#pv)"/>
<path d="M98 214 C94 120 124 62 172 60 C222 60 252 118 248 214 C246 246 224 262 172 264 C122 262 100 246 98 214 Z" fill="url(#un)"/>
<path d="M98 214 C100 246 122 262 172 264 C224 262 246 246 248 214 C238 236 214 246 172 247 C130 246 108 236 98 214 Z" fill="#fbe9e2" opacity=".85"/>
<path d="M136 92 C128 120 126 160 130 196" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity=".45" fill="none"/>
<path d="M92 230 C96 268 132 286 172 287 C214 286 250 268 254 230" stroke="#b77b5a" stroke-width="4" fill="none" opacity=".55"/>
<path d="M96 390 C140 404 206 404 250 388" stroke="#a9673f" stroke-width="5" fill="none" stroke-linecap="round" opacity=".55"/>
<path d="M112 414 C152 424 196 424 232 412" stroke="#a9673f" stroke-width="4" fill="none" stroke-linecap="round" opacity=".4"/>
<path d="M124 438 C160 444 190 444 220 436" stroke="#a9673f" stroke-width="3" fill="none" stroke-linecap="round" opacity=".3"/>
<path d="M66 1400 C56 900 40 380 48 210 C50 160 62 120 80 90 C70 140 66 200 70 300 C74 460 84 900 92 1400 Z" fill="#8a4f2c" opacity=".25"/></svg>`;

// ---------------------------------------------------------------- la sala: pared clara, luz de ventana y mesa
let SALA;
Reel.scene({
  name: 'sala', z: 1,
  build(r) { el('div', 'pared', r); SALA = el('div', 'luzV', r); el('div', 'cuadroP', r); el('div', 'zocalo', r); el('div', 'mesa', r); el('div', 'canto', r); el('div', 'reflejo', r);
    const tz = el('div', 'taza', r); el('div', 'asa', tz); el('div', 'cafe', tz); const pl = el('div', 'planta', r); for (let i = 0; i < 7; i++) css(el('div', 'hoja', pl), { transform: `rotate(${-60 + i * 20}deg)` }); el('div', 'maceta', pl); },
  update(t) { SALA.style.transform = `translateX(${Math.sin(t * .25) * 30}px)`; }
});

// ---------------------------------------------------------------- gancho: el pulgar tapa el logo y salen tres móviles iguales
const NOMBRES = ['FINCAS ALBA', 'CASAS SOL', 'INMO CENTRO'];
let G;
Reel.scene({
  name: 'gancho', z: 10,
  build(r) {
    G = [1, 0, 2].map(i => ({ i, ...movil(r, webGen(NOMBRES[i], i !== 1)) }));
    G.sh = el('div', '', r); css(G.sh, { left: 0, top: '980px', width: '1080px', height: '940px', background: 'linear-gradient(180deg,rgba(30,15,5,0),rgba(30,15,5,.66) 32%,rgba(30,15,5,.74))' });
  },
  update(t, r) {
    const fin = seg(t, T.L2 - .45, T.L2 - .05);
    r.style.display = fin < 1 ? 'block' : 'none'; if (fin >= 1) return;
    const k = E.io(seg(t, T.sab - .15, T.sab + .65));
    G.sh.style.opacity = 1 - k;
    G[0].p.querySelector('.hero h3').style.opacity = seg(k, .4, 1);
    G.forEach(g => {
      let x, y, s, op = 1;
      if (g.i === 1) {            // the hero phone: from the hook close-up to the centre of the desk
        x = lerp(520 - 94 * 2.5, 380, k); y = lerp(520 - 68 * 2.5, 544, k); s = lerp(2.5, .8, k);
        y += Math.sin(t * 1.3) * 3 * (1 - k);
      } else {
        const side = g.i === 0 ? -1 : 1;
        x = (side < 0 ? 50 : 710) + side * 500 * (1 - E.out(seg(t, T.sab + .1, T.sab + .8))); y = 570; s = .74;
        op = seg(t, T.sab, T.sab + .3);
      }
      // into the next scene: everything zooms towards the search bars
      const z = 1 + .9 * E.in2(fin);
      x = 540 + (x - 540) * z; y = 700 + (y - 700) * z; s *= z;
      g.m.style.left = x + 'px'; g.m.style.top = y + 'px'; g.m.style.transformOrigin = '0 0';
      g.m.style.transform = `scale(${s})`; g.m.style.opacity = op * (1 - fin);
      g.m.style.filter = g.i === 1 ? 'none' : 'brightness(.96)';
    });
  }
});

// ---------------------------------------------------------------- tres franjas iguales: buscador, llaves, iconos, azul
const ROWS = [430, 700, 970];
const CONT = [
  () => `<div class="flow" style="left:40px;top:72px;width:860px;height:112px;border-radius:20px;border:3px solid #e3e6ee;background:#fff;display:flex;align-items:center;gap:22px;padding:0 14px 0 30px;font:400 34px Inter;color:#7a8296;position:absolute !important;box-shadow:0 8px 20px rgba(20,30,60,.08)">${lupa(40)}<span>¿Dónde quieres vivir?</span><b style="margin-left:auto;background:${AZ};color:#fff;font:600 32px Poppins;padding:20px 32px;border-radius:14px">Buscar</b></div>`,
  () => `<div style="left:0;top:0;width:940px;height:230px">${llavesFoto(940, 230)}</div><div style="left:40px;top:120px;font:700 40px Poppins;color:#fff;white-space:nowrap;text-shadow:0 2px 14px rgba(0,0,0,.4)">Encuentra la casa de tus sueños</div>`,
  () => [['Comprar', casa], ['Vender', llave], ['Alquilar', euro]].map(([n, f], j) => `<div style="left:${90 + j * 290}px;top:62px;width:110px;height:110px;border-radius:50%;background:${AZ};display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(31,95,214,.35)">${f(56)}</div><div style="left:${214 + j * 290}px;top:98px;font:600 34px Poppins;color:#1b2333">${n}</div>`).join(''),
  () => `<div style="left:0;top:0;width:940px;height:230px;background:${AZ}"></div><div style="left:40px;top:66px;font:700 76px 'DejaVu Sans Mono';color:#fff;letter-spacing:2px">#1F5FD6</div>`
];
let F;
Reel.scene({
  name: 'franjas', z: 12,
  build(r) {
    F = ROWS.map((y, i) => {
      const f = css(el('div', 'franja', r), { top: y + 'px' });
      const cs = CONT.map(c => el('div', 'c', f, c()));
      el('div', 'ag', f, `AGENCIA ${i + 1}<i></i>`);
      return { f, cs };
    });
    F.ig = [0, 1].map(i => css(el('div', 'igual', r, '='), { left: '940px', top: ROWS[i] + 230 + 20 - 42 + 'px' }));
  },
  update(t, r) {
    const a = E.out(seg(t, T.L2 - .45, T.L2 + .05)), b = E.io(seg(t, T.L3 - .7, T.L3 - .1));
    const on = t > T.L2 - .45 && b < 1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const beats = [T.b1 - 1, T.b2, T.b3, T.b4];
    F.forEach((q, i) => {
      // in: grows from the zoom; out: shrinks into the owner's phone
      const s = lerp(.55, 1, a) * lerp(1, .3, b);
      const cy = ROWS[i] + 115, ty = lerp(cy, 560 + i * 170, b);
      q.f.style.transform = `translate(${lerp(0, 0, b)}px,${ty - cy + Math.sin(t * 1.1 + i) * 3}px) scale(${s}) rotate(${(i - 1) * .4 * Math.sin(t * .7)}deg)`;
      q.f.style.opacity = a * (1 - b);
      q.cs.forEach((c, j) => {
        const st = beats[j] + i * .06, nx = beats[j + 1] != null ? beats[j + 1] + i * .06 : 1e9;
        const kin = E.out5(seg(t, st, st + .32)), kout = E.in2(seg(t, nx, nx + .28));
        const vis = j === 0 ? 1 : kin;
        c.style.transform = `translateY(${(1 - vis) * 230 - kout * 230}px)`;
        c.style.display = (j === 0 || t > st - .02) && kout < 1 ? 'block' : 'none';
      });
    });
    F.ig.forEach((g, i) => { const k = E.back(seg(t, T.b1 + .15 + i * .1, T.b1 + .5 + i * .1)); g.style.transform = `scale(${clamp(k, 0, 1.3) * lerp(1, 0, b)})`; g.style.opacity = a * (1 - b); });
  }
});

// ---------------------------------------------------------------- el móvil del dueño: pestañas, web, web propia
const TABS = ['Fincas Alba', 'Casas Sol', 'Inmo Centro'];
let M;
Reel.scene({
  name: 'movil', z: 14,
  build(r) {
    const { m, p } = movil(r);
    const tabs = el('div', 'tabs', p);
    el('div', 'mono', tabs, '3 PESTAÑAS').style.cssText = 'left:0;top:76px;width:376px;text-align:center;font:700 14px "DejaVu Sans Mono";letter-spacing:4px;color:#9a9aa3';
    const ts = TABS.map((n, i) => {
      const tb = el('div', 'tab', tabs); const nom = el('div', 'nom', tb, n);
      const mc = el('div', 'marco', tb, webGen(n.toUpperCase(), false)); mc.firstChild.style.transform = 'scale(.798)'; mc.firstChild.style.transformOrigin = '0 0';
      return { tb, nom };
    });
    const gen = el('div', '', p, webGen('TU AGENCIA', false)); css(gen, { left: 0, top: 0, width: '376px', height: '796px' });
    const pro = el('div', '', p, webPro()); css(pro, { left: 0, top: 0, width: '376px', height: '796px', zIndex: 4 });
    const heroTx = [...pro.querySelectorAll('.hero2 > *')];
    const fichas = [...gen.querySelectorAll('.ficha')];
    M = { m, tabs, ts, gen, pro, fichas, r, heroTx };
  },
  update(t, r) {
    const on = t > T.L3 - .7; r.style.display = on ? 'block' : 'none'; if (!on) return;
    // position: rises from the desk, then right for the program, then grows to fill the close
    const up = E.out(seg(t, T.L3 - .55, T.L3 + .25));
    let x = 310, y = 262 + 800 * (1 - up), s = 1.15;
    const d = E.io(seg(t, T.L4 - .35, T.L4 + .3)); x = lerp(x, 600, d); y = lerp(y, 430, d); s = lerp(s, .92, d);
    const z = E.io(seg(t, T.L5 - .2, T.L5 + .9));
    x = lerp(x, 540 - 200 * 2.75, z); y = lerp(y, 560 - 116 * 2.75, z); s = lerp(s, 2.75, z);
    if (t > T.L5 + .9) y -= (t - T.L5 - .9) * 6;             // alive behind the close: drifts up slowly
    M.m.style.transformOrigin = '0 0';
    M.m.style.left = x + 'px'; M.m.style.top = y + Math.sin(t * 1.2) * 3 + 'px';
    M.m.style.transform = `scale(${s * (1 + .006 * Math.sin(t * .8))}) rotate(${(1 - d) * Math.sin(t * .9) * .6}deg)`;
    // tabs: carousel with three agencies; the owner swipes, then the three become one
    let idx = 0;
    idx += E.io(seg(t, T.duda, T.duda + .3)) + E.io(seg(t, T.entre, T.entre + .3)) - E.io(seg(t, T.tres + .1, T.tres + .4));
    const mg = E.io(seg(t, T.y3, T.misma + .15));
    const zoomTab = E.io(seg(t, T.L4 - .9, T.L4 - .35));
    M.ts.forEach((q, i) => {
      const off = (i - idx) * 330 * (1 - mg);
      const sc = 1 + .2 * zoomTab + .05 * Math.sin(Math.PI * mg) * (i === 1 ? 1 : 0);
      q.tb.style.left = 38 + off - 38 * zoomTab + 'px'; q.tb.style.top = 150 - 150 * zoomTab + 'px';
      q.tb.style.transform = `scale(${lerp(1, 376 / 300, zoomTab)})`; q.tb.style.transformOrigin = '0 0';
      q.tb.style.zIndex = i === 1 ? 3 : 1;
      q.nom.style.opacity = (1 - zoomTab) * (i === 1 ? 1 : 1 - seg(mg, .3, .6));
      q.tb.style.filter = mg < .9 && Math.abs(i - idx) > .5 ? 'brightness(.7)' : 'none';
    });
    if (mg > .95) M.ts[1].nom.textContent = TABS[Math.floor(t / .14) % 3];   // the name flickers: they are the same
    else M.ts[1].nom.textContent = TABS[1];
    M.tabs.style.display = t < T.L4 - .3 ? 'block' : 'none';
    M.gen.style.display = t >= T.L4 - .35 ? 'block' : 'none';
    // the flats arrive by themselves
    M.fichas.forEach((f, i) => {
      const k = E.back(seg(t, T.salen + i * .15, T.salen + .4 + i * .15));
      const ok = t > T.salen + i * .15;
      f.querySelector('i').style.background = ok ? FP[i][2] : '';
      f.querySelector('s').textContent = ok ? FP[i][0] : 'Piso en venta';
      f.style.transform = `scale(${ok ? clamp(k, 0, 1.15) * .15 + .85 + .15 * (k >= 1 ? 0 : 0) : 1})`;
    });
    // what changes is what you see: a diagonal wipe into the agency's own web
    const w = E.io(seg(t, T.lo, T.lo + .8));
    M.pro.style.display = w > 0 ? 'block' : 'none';
    const a = -40 + 1500 * w;
    M.pro.style.clipPath = `polygon(0 0, ${a}px 0, ${a - 400}px 100%, 0 100%)`;
    document.querySelector('#brand').style.opacity = 1 - seg(t, T.L5 - .2, T.L5 + .3);
    M.heroTx.forEach(e => e.style.opacity = 1 - .85 * E.io(seg(t, T.cta - .5, T.cta)));
    // alive behind the close: the list scrolls slowly
    M.pro.firstChild.style.transform = t > T.cta ? `translateY(${-Math.min(80, (t - T.cta) * 14)}px)` : 'none';
  }
});

// ---------------------------------------------------------------- tu programa de siempre: se queda
let P;
Reel.scene({
  name: 'programa', z: 13,
  build(r) {
    const c = css(el('div', 'crm', r), { left: '40px', top: '560px' });
    const bar = el('div', 'bar', c, 'Tu programa');
    ['#ff5f57', '#febc2e', '#28c840'].forEach((col, i) => css(el('i', '', bar), { left: 22 + i * 24 + 'px', background: col }));
    const datos = [['C/ Pureza', '3 hab · 92 m²', FP[0][2]], ['C/ Feria', '2 hab · 70 m²', 'linear-gradient(160deg,#c7c2d9,#8c86a6)'], ['C/ Castilla', '3 hab · 85 m²', 'linear-gradient(160deg,#b8d0a8,#7c9a6a)'], ['C/ Alfarería', '1 hab · 48 m²', 'linear-gradient(160deg,#e3c3b0,#b08a74)']];
    const filas = datos.map(([a, b, g]) => { const f = el('div', 'fila', c); css(el('i', '', f), { background: g }); el('b', '', f, a); el('s', '', f, b); el('em', '', f, 'PUBLICADO'); return f; });
    const ch1 = css(el('div', 'chip txt', r, 'Tu programa de siempre'), { left: '70px', top: '470px', background: '#fff', color: '#22211e' });
    const ch2 = css(el('div', 'chip txt', r, '✓ Se queda'), { left: '270px', top: '1086px', background: '#1f9d5c', color: '#fff' });
    const v = el('div', 'vuelo', r); el('i', '', v); el('b', '', v, 'C/ Pureza');
    P = { c, filas, ch1, ch2, v };
  },
  update(t, r) {
    const a = E.out(seg(t, T.L4 - .1, T.L4 + .45)), b = E.io(seg(t, T.L5 - .3, T.L5 + .2));
    const on = a > 0 && b < 1; r.style.display = on ? 'block' : 'none'; if (!on) return;
    P.c.style.transform = `translateX(${-600 * (1 - a)}px) rotate(${-1.2 + Math.sin(t * .8) * .3}deg)`; P.c.style.opacity = 1 - b;
    const c1 = E.back(seg(t, T.L4 + .2, T.L4 + .6)); P.ch1.style.transform = `scale(${clamp(c1, 0, 1.2)})`; P.ch1.style.opacity = (c1 > 0 ? 1 : 0) * (1 - b);
    const c2 = E.back(seg(t, T.programa, T.programa + .4)); P.ch2.style.transform = `scale(${clamp(c2, 0, 1.2)}) rotate(-3deg)`; P.ch2.style.opacity = (c2 > 0 ? 1 : 0) * (1 - b);
    // a new flat is uploaded where always: it slides in at the top and pushes the others down
    const n = E.out(seg(t, T.subes, T.subes + .4));
    P.filas.forEach((f, i) => {
      const y = i === 0 ? 80 - 120 * (1 - n) : 80 + i * 110 - 110 * (1 - n);
      f.style.top = y + 'px'; f.style.opacity = i === 0 ? n : 1;
      f.style.boxShadow = i === 0 && t > T.subes && t < T.salen ? '0 0 0 4px #e3b04b,0 8px 20px rgba(227,176,75,.4)' : '';
    });
    // and flies to the web by itself
    const fl = seg(t, T.pisos, T.pisos + .9), fe = E.io(fl);
    const x0 = 62, y0 = 560 + 80, x1 = 600 + 32 * .92, y1 = 430 + 591 * .92;
    const x = lerp(x0, x1, fe), y = lerp(y0, y1, fe) - Math.sin(Math.PI * fe) * 260;
    P.v.style.display = fl > 0 && fl < 1 ? 'block' : 'none';
    P.v.style.left = x + 'px'; P.v.style.top = y + 'px';
    P.v.style.transform = `scale(${lerp(1.05, .5, fe)}) rotate(${Math.sin(Math.PI * fe) * -8}deg)`;
  }
});

// ---------------------------------------------------------------- el pulgar: tapa el logo al principio y vuelve al final
let TH;
Reel.scene({
  name: 'pulgar', z: 40,
  build(r) { TH = el('div', 'pulgar', r, PULGAR); },
  update(t, r) {
    // tip of the nail (170,40 in the drawing) is placed on (x,y)
    let x, y, s, rot, op = 1;
    const k = E.io(seg(t, T.sab - .15, T.sab + .65));
    const press = 1 - .03 * Math.sin(Math.min(1, t / .5) * Math.PI);
    x = lerp(540, 444, k); y = lerp(436, 582, k); s = lerp(1.62, .42, k) * press; rot = lerp(-9, -16, k);
    const out1 = E.in2(seg(t, T.L2 - .75, T.L2 - .35));
    y += out1 * 1400; x += out1 * 300; op = 1 - out1;
    // comes back on the agency's own logo
    const back = E.out(seg(t, T.se - .5, T.se + .15)), away = E.in2(seg(t, T.L5 - .2, T.L5 + .35));
    if (t > T.L3) { x = 600 + 66 * .92 + 20 + 520 * (1 - back) + 400 * away; y = 430 + 70 * .92 + 900 * (1 - back) + 1500 * away; s = .5; rot = -20; op = back > 0 ? 1 : 0; }
    r.style.display = (t < T.L2 || (t > T.se - .5 && away < 1)) ? 'block' : 'none';
    TH.style.left = x - 170 + 'px'; TH.style.top = y - 40 + 'px';
    TH.style.transformOrigin = '170px 40px'; TH.style.transform = `rotate(${rot}deg) scale(${s})`; TH.style.opacity = op;
  }
});

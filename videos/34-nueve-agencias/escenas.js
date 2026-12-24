// =====================================================================
//  34 · Nueve agencias (formato B · historia, punto de vista del propietario)
//  Una cocina de casa dibujada en plano, pero con luz de la ventana y sombras suaves.
//  El móvil no para: el reloj de pared salta de las diez a las once y caen nueve llamadas.
//  Las nueve se vuelven nueve bocadillos que dicen lo mismo, se apilan y llevan un sello «×9».
//  Se hace de noche, el móvil sube, busca, y aparece la web de la única agencia que no llamó:
//  su barrio, lo que ha vendido en su calle y la cara de quien irá. Esa cara sale del móvil,
//  repasa la lista de llamadas perdidas sin encontrarse y acaba siendo la llamada que hace él.
//  Sin 3D: todo en código.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  diez: W(1, 'diez').start, once: W(1, 'once').start, nueve1: W(1, 'nueve').start,
  B: W(1, 'diez').start - .1,
  C: L(2).start - .35, comprador: W(2, 'comprador').start, las: W(2, 'las', 1).start, nueve2: W(2, 'nueve', 1).start,
  D: L(2).end + .35, noche: W(3, 'noche').start, buscado: W(3, 'buscado').start, yo3: W(3, 'yo').start,
  E: L(4).start, barrio: W(4, 'barrio').start, pisos: W(4, 'pisos').start, vendido: W(4, 'vendido').start,
  cara: W(4, 'cara').start, casa: W(4, 'casa').start,
  F: L(5).start - .1, no: W(5, 'no').start, llamado5: W(5, 'llamado').start, la: W(5, 'la').start, yo5: W(5, 'yo').start,
  G: L(6).start, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const UP = T.D + 1.0;                    // the phone rises to the centre after nightfall
const CALLS = [...Array(9)].map((_, i) => T.once + .02 + i * (T.nueve1 - T.once) / 8);
const AG = [['Casas del Sur', '#d9534f'], ['Inmo Centro', '#3f7fd9'], ['Pisos Plaza', '#2fa36b'], ['Hogar Diez', '#8e5bd1'], ['Llave Norte', '#e08a2c'],
  ['Barrio Casas', '#1fa3a3'], ['Vivienda Uno', '#c2477b'], ['Agencia Prado', '#5b6b7f'], ['Casa y Más', '#b8892c']];
const nCalls = t => CALLS.filter(c => t >= c).length;
const night = t => E.io(seg(t, T.D, T.D + 1.1));

// portrait for «la cara»: drawn, no features, with side light (it is not a real person)
const CARA = `<svg viewBox="0 0 200 200" width="100%" height="100%">
  <defs><linearGradient id="pl" x1="0" x2="1"><stop offset="0" stop-color="#2f5a8a"/><stop offset="1" stop-color="#16324f"/></linearGradient>
  <linearGradient id="sk" x1="0" x2="1"><stop offset="0" stop-color="#f3c79c"/><stop offset="1" stop-color="#d99a6a"/></linearGradient></defs>
  <rect width="200" height="200" fill="#f6d7a8"/><circle cx="60" cy="50" r="70" fill="#ffe8c4" opacity=".7"/>
  <path d="M 20 210 C 26 150 60 138 100 138 C 140 138 174 150 180 210 Z" fill="url(#pl)"/>
  <path d="M 86 118 h 28 v 26 c -8 8 -20 8 -28 0 z" fill="#d99a6a"/>
  <path d="M 58 92 C 50 40 80 26 104 28 C 134 30 152 50 146 96 C 150 120 140 140 128 146 L 128 100 C 116 78 82 74 70 100 L 70 146 C 56 136 52 116 58 92 Z" fill="#3a2418"/>
  <ellipse cx="100" cy="96" rx="32" ry="40" fill="url(#sk)"/>
  <path d="M 66 80 C 74 50 126 46 136 80 C 118 70 96 64 66 80 Z" fill="#3a2418"/>
  <path d="M 70 168 L 100 150 L 130 168" fill="none" stroke="#fbf8f2" stroke-width="5"/></svg>`;

// ---------------------------------------------------------------- the kitchen (one room, day to night)
let K;
Reel.scene({
  name: 'cocina', z: 1,
  build(r) {
    const m = el('div', 'mundo', r);
    el('div', 'pared', m); el('div', 'azulejos', m); el('div', 'juntas', m); el('div', 'cenefa', m);
    const v = el('div', 'ventana', m); const c = el('div', 'cielo', v);
    const dia = el('div', 'dia', c), noche = el('div', 'noche', c); el('div', 'luna', noche);
    const g = rng(4); const lit = [];
    [[0, 150, 70], [74, 210, 62], [140, 120, 80], [224, 230, 92]].forEach(([x, h, w], k) => {
      [dia, noche].forEach((p, pi) => {
        const b = css(el('div', 'edif', p), { left: x + 'px', width: w + 'px', height: h + 'px', background: pi ? ['#141a44', '#1a2150', '#121840', '#1b2257'][k] : ['#c98f6e', '#e2c39a', '#9fb1c4', '#d7a27c'][k] });
        for (let i = 0; i < 8; i++) { const wi = css(el('i', '', b), { left: 10 + (i % 3) * (w - 26) / 2.2 + 'px', top: 14 + Math.floor(i / 3) * 40 + 'px', background: pi ? (g() < .55 ? '#ffd98a' : '#26306a') : '#f4ecd8' }); if (pi) lit.push(wi); }
      });
    });
    el('div', 'marco', v); el('div', 'alfeizar', m);
    // wall clock
    const rl = el('div', 'reloj', m);
    for (let i = 0; i < 12; i++) css(el('div', 'mk', rl), { transform: `rotate(${i * 30}deg)`, height: i % 3 ? '18px' : '30px', opacity: i % 3 ? .6 : 1 });
    [['12', 130, 46], ['3', 250, 146], ['6', 130, 250], ['9', 12, 146]].forEach(([n, x, y]) => css(el('div', 'num', rl, n), { left: x + 'px', top: y + 'px' }));
    const hh = el('div', 'ag h', rl), mm = el('div', 'ag m', rl); el('div', 'eje', rl);
    // table, mug, keys
    el('div', 'mesa', m); el('div', 'vetas', m);
    const tz = el('div', 'taza', m); el('div', 'as', tz); el('div', 'cu', tz); el('div', 'ca', tz);
    const vapor = el('div', 'va', tz, '<svg viewBox="0 0 70 90" width="70" height="90"><path d="M 20 88 C 6 70 34 56 20 36 C 10 22 28 10 24 0 M 48 88 C 34 70 62 56 48 36 C 38 22 56 10 52 0" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>');
    el('div', 'llaves', m, `<svg viewBox="0 0 240 120" width="240" height="120"><circle cx="60" cy="56" r="22" fill="none" stroke="#b9bcc4" stroke-width="7"/>
      <path d="M 78 64 L 170 92 l 6 -10 l 10 4 l -4 10 l 12 4 l -4 12 L 74 78 Z" fill="#c9ccd4" stroke="#8a8e98" stroke-width="2"/>
      <path d="M 20 70 L 44 50 L 68 70 V 100 H 20 Z" fill="#e0753a" stroke="#a9501f" stroke-width="3"/><rect x="38" y="80" width="12" height="20" fill="#a9501f"/></svg>`);
    const tinte = el('div', '', m); css(tinte, { left: '-200px', top: '-200px', width: '1480px', height: '2400px', background: 'rgba(18,24,70,.62)' });
    el('div', 'cable', m); const cono = el('div', 'cono', m); el('div', 'pantalla', m); const bombi = el('div', 'bombi', m);
    K = { m, dia, noche, hh, mm, tinte, cono, bombi, vapor, lit };
  },
  update(t) {
    const n = night(t);
    K.noche.style.opacity = n; K.dia.style.opacity = 1 - n;
    K.tinte.style.opacity = n; K.cono.style.opacity = n * (.92 + .08 * Math.sin(t * 5));
    K.bombi.style.background = n > .5 ? '#fff2b8' : '#e8e2cf'; K.bombi.style.boxShadow = n > .5 ? '0 0 60px 20px rgba(255,230,150,.6)' : 'none';
    K.vapor.style.transform = `translateY(${-((t * 30) % 20)}px)`; K.vapor.style.opacity = .35 + .15 * Math.sin(t * 2);
    K.lit.forEach((w, i) => { if (i % 5 === 0) w.style.opacity = t > T.D + .6 + i * .05 ? 1 : .3; });
    // clock: 11:00 in the hook, 10:00 -> 11:00 while the calls arrive, then a fast spin to 23:40
    let M = 660;
    if (t >= T.B) M = 600 + 60 * E.io(seg(t, T.once - .1, T.nueve1 + .1));
    if (t > T.D) M = 660 + 760 * E.io(seg(t, T.D, T.D + 1.2));
    K.mm.style.transform = `rotate(${(M % 60) * 6 + Math.floor(M / 60) * 360}deg)`;
    K.hh.style.transform = `rotate(${(M / 60) * 30}deg)`;
    // camera: close and blurred behind the phone in the hook, wide in B-D, close and soft while we read the web
    const wide = E.expo(seg(t, T.B, T.B + .6)) * (1 - E.io(seg(t, UP, UP + .7)));
    const blur = 7 * (1 - wide);
    const sc = 1.35 - .35 * wide + .03 * seg(t, T.B, T.D);
    const drift = Math.sin(t * .5) * 6;
    K.m.style.transform = `translate(${(1 - wide) * -120 + drift}px,${(1 - wide) * -60}px) scale(${sc})`;
    K.m.style.filter = blur > .3 ? `blur(${blur}px) brightness(${.8 + .2 * wide})` : 'none';
  }
});

// ---------------------------------------------------------------- the phone and its screens
let P;
function lockScreen(s) {
  const d = el('div', 'scr bloq', s);
  const hora = el('div', 'hora txt', d, '11:00'), cnt = el('div', 'cnt txt', d, '9'), lbl = el('div', 'lbl txt', d, 'llamadas<br>perdidas');
  const av = el('div', 'avisos', d);
  const a2 = css(el('div', 'aviso txt', av), { top: '22px', transform: 'scale(.92)', opacity: .7 }), a1 = css(el('div', 'aviso txt', av), { top: '0' });
  return { d, hora, cnt, lbl, a1, a2 };
}
function searchScreen(s) {
  const d = el('div', 'scr busc', s);
  const bar = el('div', 'bar txt', d, '<span class="rel"></span>'); const car = el('i', 'car', bar);
  const res = [['nidoinmobiliaria.es › vender', 'Nido · ¿Vendes tu piso en Delicias?'], ['portal de pisos', 'Pisos en venta en Delicias'], ['directorio', 'Inmobiliarias en Delicias'], ['mapa', 'Agencias cerca de ti']].map(([u, tt], i) =>
    css(el('div', 'res txt', d, `<span class="u">${u}</span><span class="t" style="color:${i ? '#5b6173' : '#0A22F1'}">${tt}</span><span class="g" style="width:90%"></span>`), { top: 236 + i * 178 + 'px' }));
  const toque = el('div', 'toque', d); css(toque, { left: '190px', top: '290px' });
  const sug = ['vender mi piso rápido', 'vender mi piso Delicias', 'cuánto vale mi piso'].map((x, i) => css(el('div', 'sug txt', d, x), { top: 236 + i * 92 + 'px' }));
  const kb = el('div', 'teclado', d);
  ['qwertyuiop', 'asdfghjklñ', 'zxcvbnm'].forEach((row, ri) => [...row].forEach((ch, ci) =>
    css(el('div', 'tecla', kb, ch), { left: 4 + ci * 45.8 + (ri === 2 ? 68 : 0) + 'px', top: 18 + ri * 78 + 'px' })));
  css(el('div', 'tecla', kb, 'espacio'), { left: '110px', top: '252px', width: '244px', fontSize: '22px' });
  css(el('div', 'tecla az', kb, 'ir'), { left: '362px', top: '252px', width: '90px', fontSize: '24px' });
  return { d, bar, car, txt: bar.querySelector('span'), res, toque, kb, sug };
}
function webScreen(s) {
  const d = el('div', 'scr web', s);
  const lg = el('div', 'larga', d);
  const ilu = el('div', 'ilu', lg);
  const g = rng(11);
  ilu.innerHTML = `<svg viewBox="0 0 464 330" width="464" height="330"><defs><linearGradient id="fa" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient></defs>
    <circle cx="380" cy="70" r="40" fill="#fff1d0"/>` +
    [[0, 150, '#d98b5f'], [92, 200, '#e9c48f'], [188, 130, '#c46f4a'], [270, 220, '#f0d3a8'], [372, 170, '#d99a6a']].map(([x, h, c]) =>
      `<rect x="${x}" y="${330 - h}" width="${96}" height="${h}" fill="${c}"/><rect x="${x}" y="${330 - h}" width="96" height="${h}" fill="url(#fa)"/>` +
      [...Array(6)].map((_, i) => `<rect x="${x + 14 + (i % 3) * 26}" y="${330 - h + 22 + Math.floor(i / 3) * 48}" width="16" height="28" rx="2" fill="${g() < .4 ? '#fff4d6' : '#7a4a35'}"/><rect x="${x + 10 + (i % 3) * 26}" y="${330 - h + 50 + Math.floor(i / 3) * 48}" width="24" height="5" fill="#5b3424"/>`).join('')).join('') +
    `<rect x="0" y="300" width="464" height="30" fill="#8b8f98"/><g transform="translate(150 196)"><rect x="0" y="0" width="164" height="54" rx="8" fill="#1f5c3d" stroke="#fff" stroke-width="4"/><text x="82" y="36" text-anchor="middle" font-family="Poppins" font-weight="700" font-size="26" fill="#fff">C/ DELICIAS</text></g></svg>`;
  const nav = el('div', 'nav', d); el('div', 'logo txt', nav, '<i></i>Nido'); el('div', 'ham', nav);
  css(el('div', 'h txt', lg, '¿Vendes tu piso en Delicias?'), { top: '510px' });
  css(el('div', 'p txt', lg, 'Te decimos cuánto vale con lo que ya hemos vendido en tu calle.'), { top: '690px' });
  css(el('div', 'bt txt', lg, 'Valorar mi piso'), { top: '850px' });
  css(el('div', 'sec txt', lg, 'VENDIDOS EN TU CALLE'), { top: '1020px' });
  css(el('div', 'h txt', lg, 'Ya hemos vendido aquí'), { top: '1060px', fontSize: '46px' });
  const sellos = [['Piso con balcón', '3 hab. · nº 14'], ['Ático luminoso', '2 hab. · nº 31'], ['Bajo con patio', '2 hab. · nº 8']].map(([c, dd], i) => {
    const v = css(el('div', 'vend', lg), { top: 1190 + i * 172 + 'px' });
    const f = el('div', 'f', v, `<svg viewBox="0 0 118 118" width="118" height="118"><rect width="118" height="118" fill="${['#e9c48f', '#c46f4a', '#d98b5f'][i]}"/><rect width="118" height="118" fill="url(#fa)"/>${[...Array(6)].map((_, k) => `<rect x="${16 + (k % 3) * 32}" y="${18 + Math.floor(k / 3) * 46}" width="20" height="30" rx="2" fill="#fff4d6"/>`).join('')}</svg>`);
    el('div', 'c txt', v, c); el('div', 'd txt', v, dd);
    return el('div', 'sello txt', v, 'VENDIDO');
  });
  css(el('div', 'sec txt', lg, 'QUIÉN VA A IR A TU CASA'), { top: '1720px' });
  const ag = agentCard(lg); css(ag, { top: '1760px', left: '34px' });
  return { d, lg, sellos, ag };
}
function agentCard(p) {
  const a = el('div', 'agente', p);
  el('div', 'foto', a, CARA); el('div', 'n txt', a, 'Marta'); el('div', 'r txt', a, 'Llevo los pisos<br>de Delicias. Iré yo.'); el('div', 'w txt', a, 'Escríbeme');
  return a;
}
function recentsScreen(s) {
  const d = el('div', 'scr reci', s);
  el('div', 'tit txt', d, 'Recientes');
  const filas = AG.map(([n], i) => {
    const f = css(el('div', 'fila', d), { top: 190 + i * 86 + 'px' });
    el('div', 'n txt', f, n); el('div', 's txt', f, 'Llamada perdida'); el('div', 'h txt', f, `10:${String(4 + i * 6).padStart(2, '0')}`);
    return f;
  });
  return { d, filas };
}
function callScreen(s) {
  const d = el('div', 'scr llam', s);
  const ondas = [0, 1, 2].map(() => el('div', 'onda', d));
  el('div', 'foto', d, CARA); el('div', 'n txt', d, 'Marta · Nido'); const e = el('div', 'e txt', d, 'llamando…');
  el('div', 'colg', d, '<svg viewBox="0 0 100 100" width="100" height="100"><path d="M 22 56 C 40 40 60 40 78 56 L 72 66 L 60 60 L 60 52 C 52 50 48 50 40 52 L 40 60 L 28 66 Z" fill="#fff"/></svg>');
  return { d, ondas, e };
}
Reel.scene({
  name: 'movil', z: 30,
  build(r) {
    const vib = [0, 1].map(i => el('div', 'vib', r));
    const m = el('div', 'movil', r); const s = el('div', 'pant', m); el('div', 'isla', m); el('div', 'brillo', m);
    const sb = el('div', 'sb txt', s, '<span class="rel">11:00</span>'); el('i', 'b', sb);
    P = { m, s, sb, vib, lock: lockScreen(s), busc: searchScreen(s), web: webScreen(s), reci: recentsScreen(s), llam: callScreen(s) };
    [P.lock, P.busc, P.web, P.reci, P.llam].forEach(q => q.d.style.zIndex = 1);
    P.sb.style.zIndex = 20;
  },
  update(t) {
    // where the phone is: close in the hook, on the table while the calls arrive, centred from nightfall on
    const toTable = E.expo(seg(t, T.B, T.B + .6)), toCentre = E.io(seg(t, UP, UP + .7));
    const A = [540, 860, .92], Bp = [790, 1078, .44], Cc = [540, 820, .86];
    let cx = lerp(lerp(A[0], Bp[0], toTable), Cc[0], toCentre), cy = lerp(lerp(A[1], Bp[1], toTable), Cc[1], toCentre), sc = lerp(lerp(A[2], Bp[2], toTable), Cc[2], toCentre);
    // close-ups while reading the web, gentle pull back at the end
    const zVend = inout(t, T.pisos - .1, T.cara - .3, .55, .5);
    sc *= 1 + .1 * zVend; cy += 30 * zVend;
    const back = E.io(seg(t, T.G - .2, T.cta + .5)); sc *= 1 - .1 * back;
    let rot = -2 * toCentre * (1 - seg(t, T.F, T.F + .5)) + 1.5 * zVend;
    // vibration: all the time in the hook, a jump with every call
    let shake = 0;
    if (t < T.B) shake = 1;
    CALLS.forEach(c => { shake = Math.max(shake, Math.exp(-7 * Math.max(0, t - c)) * (t >= c ? 1 : 0)); });
    if (t > T.nueve1 + .2 && t < T.D) shake = Math.max(shake, .35 * inout(t, T.nueve1 + .2, T.C + .2, .2, .3));
    rot += shake * 3.2 * Math.sin(t * 95); cx += shake * 7 * Math.sin(t * 71); cy -= shake * 10 * Math.abs(Math.sin(t * 13));
    P.m.style.left = cx - 250 + 'px'; P.m.style.top = cy - 510 + 'px';
    P.m.style.transform = `rotate(${rot}deg) scale(${sc})`;
    P.cam = { cx, cy, sc };
    P.vib.forEach((v, i) => {
      const side = i ? 1 : -1; const a = shake * (.55 + .45 * Math.sin(t * 40 + i * 2));
      v.style.opacity = a; v.style.left = cx + side * (300 * sc / .92) - 35 + 'px'; v.style.top = cy - 110 + 'px';
      v.style.transform = `scale(${sc / .92 * (1 + .1 * Math.sin(t * 30))}) rotate(${i ? 0 : 180}deg)`;
    });
    // which screen
    const scr = t < T.D + .9 ? 'lock' : t < T.E ? 'busc' : t < T.F + .1 ? 'web' : t < T.la + .2 ? 'reci' : 'llam';
    ['lock', 'busc', 'web', 'reci', 'llam'].forEach(k => P[k].d.style.display = k === scr ? 'block' : 'none');
    P.sb.style.color = scr === 'lock' || scr === 'llam' ? '#fff' : '#111';
    P.sb.querySelector('span').textContent = this.hora(t);
    // lock screen: «9» in the hook, then the count from the first call at 10:00
    const L0 = P.lock;
    const n = t < T.B ? 9 : nCalls(t);
    L0.cnt.textContent = n; L0.cnt.style.opacity = n ? 1 : .35;
    const pop = CALLS.reduce((a, c) => Math.max(a, Math.exp(-9 * Math.max(0, t - c)) * (t >= c ? 1 : 0)), 0);
    L0.cnt.style.transform = `scale(${1 + .18 * pop})`;
    L0.lbl.innerHTML = n === 1 ? 'llamada<br>perdida' : 'llamadas<br>perdidas';
    L0.hora.textContent = this.hora(t);
    const k = Math.max(1, n); L0.a1.innerHTML = `<b>${AG[(k - 1) % 9][0]}</b>Llamada perdida`; L0.a2.innerHTML = `<b>${AG[(k + 7) % 9][0]}</b>Llamada perdida`;
    L0.a1.parentNode.style.opacity = t < T.B || n ? 1 : 0;
    // search
    const B = P.busc; const q = 'vender mi piso Delicias';
    const nch = Math.round(q.length * seg(t, T.noche - .1, T.buscado + .3));
    B.txt.textContent = q.slice(0, nch); B.car.style.left = 30 + B.txt.offsetWidth + 3 + 'px'; B.car.style.opacity = Math.floor(t * 3) % 2 ? .2 : 1;
    B.res.forEach((rr, i) => { const kk = E.expo(seg(t, T.buscado + .35 + i * .12, T.buscado + .8 + i * .12)); rr.style.opacity = kk; rr.style.transform = `translateY(${(1 - kk) * 40}px)`; });
    const kbk = E.io(seg(t, T.buscado + .3, T.buscado + .75)); B.kb.style.transform = `translateY(${kbk * 420}px)`;
    B.sug.forEach((g, i) => g.style.opacity = seg(t, T.noche + i * .1, T.noche + .3 + i * .1) * (1 - kbk));
    const typed = q[nch - 1]; B.kb.querySelectorAll('.tecla').forEach(k => k.classList.toggle('on', nch < q.length && k.textContent === typed));
    const tq = seg(t, T.E - .45, T.E - .05); B.toque.style.opacity = tq > 0 && tq < 1 ? 1 - tq : 0; B.toque.style.transform = `scale(${.5 + tq})`;
    B.res[0].style.boxShadow = tq > 0 ? '0 0 0 4px #0A22F1' : '';
    // web: hero (barrio), sold in your street (vendido), who comes to your house (cara)
    const Wb = P.web;
    const y1 = 860 * E.io(seg(t, T.pisos - .35, T.pisos + .45)), y2 = 680 * E.io(seg(t, T.cara - .55, T.cara + .2));
    Wb.lg.style.transform = `translateY(${-(y1 + y2) + (1 - E.expo(seg(t, T.E, T.E + .6))) * 60}px)`;
    Wb.sellos.forEach((s, i) => {
      const a = T.vendido - .05 + i * .2; const kk = seg(t, a, a + .22);
      s.style.opacity = t > a ? 1 : 0; s.style.transform = `rotate(${-8 + i * 5}deg) scale(${t > a ? 1 + 1.6 * (1 - E.out(kk)) : 2.6})`;
    });
    // the safe-zone check cannot see the screen's clipping: hide what is scrolled out of the screen or under the bar
    if (scr === 'web') {
      const sr = P.s.getBoundingClientRect(), k2 = sr.height / 984;
      Wb.lg.querySelectorAll('.txt').forEach(n => { const q = n.getBoundingClientRect(); n.style.visibility = q.top > sr.top + 140 * k2 && q.bottom < sr.bottom - 4 ? 'visible' : 'hidden'; });
    }
    // recents: the rows go red one after the other; a blue line scans for «Nido» and does not find it
    P.reci.filas.forEach((f, i) => {
      const a = T.F + .25 + i * .07; const kk = E.expo(seg(t, a, a + .3));
      f.style.opacity = kk; f.style.transform = `translateX(${(1 - kk) * 60}px)`;
      const sc2 = T.no + i * .11; f.style.background = t > sc2 && t < sc2 + .25 ? '#fff1d6' : '';
    });
    // call: ringing, then connected with a running timer
    const C = P.llam; const con = t > T.yo5 + .05;
    C.e.textContent = con ? `00:${String(Math.floor(t - T.yo5)).padStart(2, '0')}` : 'llamando…';
    C.e.style.color = con ? '#7ee0a0' : '#c9d3e6';
    C.ondas.forEach((o, i) => { const ph = ((t - T.la) * .8 + i / 3) % 1; o.style.transform = `scale(${1 + ph * 1.1})`; o.style.opacity = (1 - ph) * .8 * (con ? .4 : 1); });
  },
  hora(t) {
    if (t < T.B) return '11:00';
    if (t < T.D) { const m = Math.round(60 * E.io(seg(t, T.once - .1, T.nueve1 + .1))); return m >= 60 ? '11:00' : '10:' + String(m).padStart(2, '0'); }
    return '23:4' + Math.min(9, Math.floor(seg(t, T.D, T.cta) * 9));
  }
});

// ---------------------------------------------------------------- nine calls become nine identical speech bubbles, then one pile «×9»
let BB;
Reel.scene({
  name: 'burbujas', z: 40,
  build(r) {
    const sc = el('div', 'oscuro', r);
    const bs = AG.map(([n, c], i) => {
      const b = el('div', 'burbuja', r);
      el('div', 'q txt', b, `<i style="background:${c}">${n[0]}</i>${n}`);
      el('div', 'm txt', b, 'Tengo un <em>comprador</em> para tu piso.');
      return b;
    });
    const x9 = el('div', 'x9 txt', r, '×9'); x9.style.zIndex = 20;
    BB = { sc, bs, x9, em: bs.map(b => b.querySelector('em')), g: rng(8) };
    BB.rot = bs.map(() => (BB.g() - .5) * 10);
  },
  update(t, r) {
    const on = t > CALLS[0] - .05 && t < T.D + 1.0; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const dk = inout(t, T.C - .1, T.D + .1, .4, .6);
    BB.sc.style.opacity = dk;
    const pile = E.io(seg(t, T.las - .05, T.las + .45));          // all fly together
    const into = E.in2(seg(t, T.D + .05, T.D + .6));               // the pile drops back into the phone
    const cam = P.cam || { cx: 790, cy: 1078, sc: .44 };
    BB.bs.forEach((b, i) => {
      // each call leaves the phone and lands on a fanned stack on the wall, then the stack opens into a grid
      const c0 = CALLS[i]; const kc = E.out(seg(t, c0, c0 + .35));
      const stx = 300 + (BB.g2 ? 0 : 0) + Math.sin(i * 2.1) * 26, sty = 1060 - i * 22;
      const gx = 210 + (i % 3) * 330, gy = 520 + Math.floor(i / 3) * 270;
      const a = T.C + i * .08; const k = E.back(seg(t, a, a + .5));
      let x = lerp(lerp(cam.cx, stx, kc), gx, clamp(k, 0, 1.2)), y = lerp(lerp(cam.cy - 120, sty, kc), gy, clamp(k, 0, 1));
      const px = 540 + (i - 4) * 7, py = 800 + (i - 4) * 6;
      x = lerp(x, px, pile); y = lerp(y, py, pile);
      x = lerp(x, cam.cx, into); y = lerp(y, cam.cy, into);
      b.querySelector('.m').style.opacity = seg(t, T.C, T.C + .3);
      const s = lerp(.25 + .4 * kc, 1, clamp(k * 1.05, 0, 1.08)) * (1 + .55 * pile) * (1 - .86 * into) * (1 + .03 * Math.sin(t * 2.4 + i));
      const float = (1 - pile) * 6 * Math.sin(t * 2 + i * 1.3);
      b.style.left = x - 150 + 'px'; b.style.top = y - 125 + float + 'px';
      b.style.transform = `rotate(${BB.rot[i] * (1 - pile * .6) + (1 - clamp(k, 0, 1)) * BB.rot[i] * 1.5}deg) scale(${s})`;
      b.style.opacity = t > c0 ? 1 - seg(into, .85, 1) : 0; b.style.zIndex = i;
      // «comprador» lights up in all nine at once
      const h = E.out(seg(t, T.comprador - .05, T.comprador + .25));
      BB.em[i].style.background = `rgba(255,216,77,${h})`;
    });
    const sk = seg(t, T.nueve2 - .02, T.nueve2 + .2);
    BB.x9.style.opacity = t > T.nueve2 - .02 ? 1 - seg(into, .5, .9) : 0;
    BB.x9.style.left = lerp(540, cam.cx, into) - 150 + 'px'; BB.x9.style.top = lerp(930, cam.cy, into) - 70 + 'px';
    BB.x9.style.transform = `rotate(-9deg) scale(${(1.35 + 1.5 * (1 - E.out(sk))) * (1 - .85 * into)})`;
  }
});

// ---------------------------------------------------------------- «la cara» comes out of the phone, looks for itself in the missed calls, and becomes the call
let AGP;
Reel.scene({
  name: 'cara', z: 45,
  build(r) {
    const w = el('div', '', r); css(w, { left: 0, top: 0, width: '396px', height: '520px', transformOrigin: '0 0' });
    agentCard(w); w.firstChild.style.left = '0'; w.firstChild.style.top = '0'; AGP = { w, card: w.firstChild, foto: w.querySelector('.foto') };
    const sh = el('div', '', r); css(sh, { left: 0, top: 0, width: '1080px', height: '1920px', background: 'rgba(5,8,25,.45)' }); AGP.sh = sh;
    sh.style.zIndex = -1; w.style.zIndex = 2;
  },
  update(t, r) {
    const a = T.cara + .05, b = T.F + .05;
    const on = t > a && t < T.la + .5; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const cam = P.cam;
    // card position on the phone screen (scrolled so it sits at y = 1760 - 1570 in the screen)
    const sx = cam.cx + (34 + 18 - 250) * cam.sc, sy = cam.cy + (1760 - 1540 + 18 - 510) * cam.sc;
    const out = E.expo(seg(t, a, a + .6)), back = E.io(seg(t, b - .4, b + .2));
    const tx = 540 - 396 * 1.45 / 2, ty = 410;
    let x = lerp(sx, tx, out), y = lerp(sy, ty, out), s = lerp(cam.sc, 1.45, out) + .015 * Math.sin(t * 2.2);
    // then it shrinks to just the face and scans the list of missed calls, outside the right edge of the phone
    const ss = .55, scan = seg(t, T.no - .05, T.no + 1.0);
    const fcx = cam.cx + 232 * cam.sc + 46, fcy = cam.cy + (190 + 43 + 18 - 510) * cam.sc + scan * 8 * 86 * cam.sc;
    x = lerp(x, fcx - 198 * ss, back); y = lerp(y, fcy - 140 * ss, back); s = lerp(s, ss, back);
    // «no me había llamado»: a little shake; «la he llamado yo»: into the call screen
    const no = t > T.llamado5 && t < T.la ? Math.sin((t - T.llamado5) * 40) * 10 * Math.exp(-4 * (t - T.llamado5)) : 0;
    const go = E.io(seg(t, T.la - .1, T.la + .35));
    const cx2 = cam.cx + (132 + 18 - 250) * cam.sc, cy2 = cam.cy + (200 + 18 - 510) * cam.sc;
    x = lerp(x + no, cx2 - 98 * cam.sc, go); y = lerp(y, cy2 - 40 * cam.sc, go); s = lerp(s, cam.sc, go);
    AGP.w.style.left = x + 'px'; AGP.w.style.top = y + 'px';
    AGP.w.style.transform = `scale(${s})`;
    AGP.card.style.background = back > .5 ? 'transparent' : '#16324f'; AGP.card.style.boxShadow = back > .5 ? 'none' : '';
    [...AGP.card.querySelectorAll('.txt')].forEach(n => n.style.opacity = 1 - seg(back, 0, .4));
    AGP.foto.style.boxShadow = back > .5 ? '0 0 0 6px #0A22F1, 10px 16px 24px rgba(0,0,0,.4)' : '';
    AGP.w.style.opacity = 1 - seg(t, T.la + .2, T.la + .45);
    AGP.sh.style.opacity = out * (1 - back);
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

// =====================================================================
//  38 · Ser agente inmobiliario en una comida familiar (formato A · humor)
//  Una sola mesa, a la altura de los ojos, desde la silla del agente. La cámara viaja por la mesa
//  de pariente en pariente (tía, madre, cuñado) y cada uno empuja un objeto hacia ti, en grande:
//  la servilleta con el piso dibujado, el plato que se llena de croquetas y el móvil con «Publicar
//  anuncio». La cámara entra por la ventana a marzo (cartel de VENDIDO de otra agencia) y vuelve
//  al móvil del cuñado: «vender piso en Usera», sale ella y tú no. El tenedor del gancho vuelve a
//  señalar el hueco. Cierre sobre la página «¿Vendes tu piso en Usera?». Sin 3D: todo en código.
// =====================================================================
Reel.config({ ctaTop: 820, grain: true });
Reel.noCaptions(1);

const T = {
  tia: L(2).start - .35, miras: W(2, 'miras').start, piso2: W(2, 'piso').start, saber: W(2, 'saber').start,
  madre: L(3).start - .35, vivir: W(3, 'vivir').start,
  cun: L(4).start - .35, llevais: W(4, 'lleváis').start, solo: W(4, 'solo').start,
  marzo: L(5).start - .45, vende: W(5, 'vende').start, otra: W(5, 'otra').start,
  busc: L(6).start - .35, usera: W(6, 'usera').start, ella: W(6, 'ella').start,
  res: L(7).start - .05, salia: W(7, 'salía').start, no: W(7, 'no', 1).start,
  pag: L(7).end + .45, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const SKIN = ['#f1c7a0', '#d99c6e'];

// ---------------------------------------------------------------- people, drawn flat with light from the left
function persona(o) {
  const id = 'p' + o.n;
  return `<svg viewBox="0 0 420 620" width="420" height="620"><defs>
  <linearGradient id="${id}b" x1="0" x2="1"><stop offset="0" stop-color="${o.ropa[0]}"/><stop offset="1" stop-color="${o.ropa[1]}"/></linearGradient>
  <linearGradient id="${id}s" x1="0" x2="1"><stop offset="0" stop-color="${SKIN[0]}"/><stop offset="1" stop-color="${SKIN[1]}"/></linearGradient>
  <radialGradient id="${id}h" cx=".35" cy=".3"><stop offset="0" stop-color="${o.pelo[0]}"/><stop offset="1" stop-color="${o.pelo[1]}"/></radialGradient></defs>
  <path d="M 30 640 C 36 430 110 370 210 370 C 310 370 384 430 390 640 Z" fill="url(#${id}b)"/>
  <path d="M 150 380 C 180 420 240 420 270 380" fill="none" stroke="rgba(0,0,0,.18)" stroke-width="10"/>
  <path d="M 180 300 h 60 v 70 c -18 16 -42 16 -60 0 z" fill="${SKIN[1]}"/>
  ${o.atras || ''}
  <ellipse cx="210" cy="230" rx="88" ry="104" fill="url(#${id}s)"/>
  <ellipse cx="128" cy="240" rx="14" ry="24" fill="${SKIN[1]}"/><ellipse cx="292" cy="240" rx="14" ry="24" fill="${SKIN[1]}"/>
  ${o.delante || ''}
  <ellipse cx="172" cy="236" rx="9" ry="11" fill="#2a1c14"/><ellipse cx="248" cy="236" rx="9" ry="11" fill="#2a1c14"/><path d="M 154 206 q 18 -10 36 -2 M 230 204 q 18 -8 36 2" stroke="#3a2418" stroke-width="6" fill="none" stroke-linecap="round"/>
  <path d="M 150 300 C 190 330 240 330 276 296" fill="none" stroke="rgba(120,60,30,.25)" stroke-width="8" stroke-linecap="round"/>
  </svg>`;
}
const PERS = [
  { n: 'tia', x: 1000, ropa: ['#d9a441', '#a8761f'], pelo: ['#b7a6c9', '#7d6c93'],
    atras: '<circle cx="210" cy="170" r="120" fill="url(#ptiah)"/><circle cx="120" cy="230" r="58" fill="url(#ptiah)"/><circle cx="300" cy="230" r="58" fill="url(#ptiah)"/>',
    delante: '<circle cx="170" cy="230" r="30" fill="rgba(255,255,255,.25)" stroke="#5a3d2a" stroke-width="7"/><circle cx="250" cy="230" r="30" fill="rgba(255,255,255,.25)" stroke="#5a3d2a" stroke-width="7"/><path d="M200 230h20" stroke="#5a3d2a" stroke-width="7"/><path d="M 120 170 C 150 90 270 90 300 170 C 260 140 170 140 120 170 Z" fill="url(#ptiah)"/>' },
  { n: 'madre', x: 1620, ropa: ['#c8655a', '#8e3d36'], pelo: ['#7a4b2e', '#3e2414'],
    atras: '<path d="M 110 260 C 96 120 170 96 214 98 C 270 100 330 130 312 270 L 300 330 L 120 330 Z" fill="url(#pmadreh)"/>',
    delante: '<path d="M 124 200 C 140 110 290 110 300 210 C 260 160 170 150 124 200 Z" fill="url(#pmadreh)"/><path d="M 60 470 C 120 520 300 520 360 470 L 380 640 L 40 640 Z" fill="#f3ede1" opacity=".9"/>' },
  { n: 'cun', x: 2240, ropa: ['#3b5b8f', '#1f3560'], pelo: ['#2b2420', '#120e0b'],
    atras: '',
    delante: '<path d="M 122 200 C 130 120 290 110 298 200 C 290 160 250 140 210 140 C 170 140 130 160 122 200 Z" fill="url(#pcunh)"/><path d="M 126 250 C 130 340 180 350 210 350 C 240 350 292 340 294 250 C 280 300 250 312 210 312 C 170 312 140 300 126 250 Z" fill="#2b2420"/>' },
];

// ---------------------------------------------------------------- the dining room, one world, the camera travels along it
let M;
const CAMS = { hook: [1620, 780, .78], tia: [1250, 760, 1.22], madre: [1640, 760, 1.22], cun: [2000, 760, 1.22], win: [2040, 440, 1.9] };
Reel.scene({
  name: 'comedor', z: 1,
  build(r) {
    const m = el('div', 'mundo', r);
    el('div', 'pared', m); el('div', 'zocalo', m);
    // pictures on the wall
    [[560, 230, 260, 330, '#c9b48a'], [1250, 180, 300, 220, '#8fa6b5'], [2560, 240, 240, 300, '#b88f7a']].forEach(([x, y, w, h, c]) =>
      css(el('div', 'cuadro', m, `<svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none"><rect width="100" height="100" fill="${c}"/><path d="M0 70 Q 30 40 55 62 T 100 50 V100 H0Z" fill="rgba(0,0,0,.18)"/><circle cx="72" cy="28" r="10" fill="rgba(255,255,255,.5)"/></svg>`), { left: x + 'px', top: y + 'px', width: w + 'px', height: h + 'px' }));
    const v = el('div', 'ventana', m); const vista = el('div', 'vista', v);
    vista.innerHTML = `<svg width="380" height="520" viewBox="0 0 380 520"><rect width="380" height="520" fill="#c9d4dc"/>
      <rect x="0" y="300" width="380" height="220" fill="#a99a88"/>${[...Array(6)].map((_, i) => `<rect x="${12 + i * 62}" y="${330 + (i % 2) * 40}" width="34" height="44" fill="#8c7d6c"/>`).join('')}
      <path d="M 190 520 V 300 M 190 360 L 110 250 M 190 330 L 280 220 M 150 305 L 120 240 M 230 280 L 260 200" stroke="#5b4a3c" stroke-width="10" stroke-linecap="round" fill="none"/></svg>`;
    el('div', 'cruz', v);
    el('div', 'halo', m);
    // lamp over the table
    el('div', 'lampara', m, `<svg width="340" height="1200" viewBox="0 0 340 1200"><path d="M170 0V880" stroke="#2c2a25" stroke-width="5"/><path d="M 40 1010 C 60 900 120 880 170 880 C 220 880 280 900 300 1010 Z" fill="#e7d8b4"/><path d="M 170 880 C 220 880 280 900 300 1010 L 230 1010 Z" fill="rgba(0,0,0,.12)"/><ellipse cx="170" cy="1010" rx="130" ry="18" fill="#fff4cf"/></svg>`);
    PERS.forEach(p => { p.el = css(el('div', 'pers', m, persona(p)), { left: p.x - 210 + 'px', top: '470px' }); });
    el('div', 'mantel', m); el('div', 'faldon', m); el('div', 'pliegues', m);
    // things on the table
    [700, 1300, 1950, 2550].forEach((x, i) => {
      css(el('div', 'plato-f', m), { left: x - 120 + 'px', top: '1060px', width: '240px', height: '70px' });
      css(el('div', 'copa', m, `<svg width="60" height="170" viewBox="0 0 60 170"><path d="M8 0 H52 C54 50 44 74 30 76 C16 74 6 50 8 0Z" fill="rgba(255,255,255,.55)" stroke="rgba(255,255,255,.9)" stroke-width="2"/><path d="M10 34 H50 C48 60 40 72 30 72 C20 72 12 60 10 34Z" fill="#8a1f2c" opacity="${i % 2 ? .9 : 0}"/><path d="M30 76 V156 M12 162 H48" stroke="rgba(255,255,255,.85)" stroke-width="5"/></svg>`), { left: x + 150 + 'px', top: '920px' });
    });
    // turrón board in the middle
    css(el('div', '', m, `<svg width="300" height="90" viewBox="0 0 300 90"><rect x="0" y="40" width="300" height="40" rx="10" fill="#8a5a33"/>${[0, 1, 2, 3, 4].map(i => `<rect x="${20 + i * 54}" y="${8 + (i % 2) * 6}" width="46" height="40" rx="4" fill="${i % 2 ? '#e8d4a8' : '#6b3b1d'}"/>`).join('')}</svg>`), { left: '1480px', top: '1000px' });
    M = { m };
  },
  update(t) {
    // camera keyframes, fast out / slow in, with a slow drift
    const keys = [[0, 'hook'], [T.tia, 'tia'], [T.madre, 'madre'], [T.cun, 'cun'], [T.marzo, 'win']];
    let c = CAMS.hook;
    for (let i = 1; i < keys.length; i++) {
      const [t0, k] = keys[i]; const d = k === 'win' ? .55 : .6;
      const e = E.io(seg(t, t0, t0 + d));
      if (t >= t0) c = c.map((v, j) => lerp(v, CAMS[k][j], e));
    }
    const s = c[2] * (1 + .012 * Math.sin(t * .6)), cx = c[0] + 8 * Math.sin(t * .4);
    M.m.style.transform = `translate(${540 - cx * s}px,${960 - c[1] * s}px) scale(${s})`;
    // heads turn towards you in the hook, and a little life afterwards
    PERS.forEach((p, i) => {
      const turn = E.out(seg(t, .05 + i * .12, .7 + i * .12));
      p.el.style.transform = `rotate(${(1 - turn) * (i - 1) * 9 + Math.sin(t * 1.3 + i) * 1.2}deg) translateY(${Math.sin(t * 1.7 + i * 2) * 3}px)`;
    });
    M.m.parentNode.style.display = t > T.pag + .8 ? 'none' : 'block';
  }
});

// a dark band at the bottom of the frame: the near edge of the table, where the captions go
Reel.scene({ name: 'sombra2', z: 36, build(r) { el('div', 'sombra2', r); }, update(t, r) { r.style.display = t > T.busc - .1 && t < T.pag + .9 ? 'block' : 'none'; r.style.opacity = 1 - seg(t, T.pag + .2, T.pag + .6); } });
Reel.scene({ name: 'sombra', z: 5, build(r) { el('div', 'sombra', r); }, update(t, r) { r.style.display = t > T.busc + .4 ? 'none' : 'block'; } });

// ---------------------------------------------------------------- the fork: hook and «y tú no»
const TENEDOR = `<svg width="200" height="900" viewBox="0 0 200 900"><defs><linearGradient id="met" x1="0" x2="1">
  <stop offset="0" stop-color="#eef1f5"/><stop offset=".35" stop-color="#9aa1ad"/><stop offset=".55" stop-color="#f4f6f9"/><stop offset="1" stop-color="#6b7280"/></linearGradient></defs>
  ${[34, 72, 110, 148].map(x => `<rect x="${x}" y="0" width="22" height="250" rx="11" fill="url(#met)"/>`).join('')}
  <path d="M 30 230 H 174 C 176 320 130 360 114 400 H 86 C 70 360 24 320 30 230 Z" fill="url(#met)"/>
  <path d="M 84 396 H 116 L 124 900 H 76 Z" fill="url(#met)"/>
  <g transform="rotate(-4 100 120)"><rect x="14" y="70" width="176" height="110" rx="10" fill="#ecd9ae"/><rect x="14" y="150" width="176" height="30" rx="6" fill="#d9c08b"/>
  ${[[40, 100], [90, 92], [140, 104], [64, 132], [118, 128], [162, 136]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="17" ry="11" fill="#b37b47" transform="rotate(20 ${x} ${y})"/>`).join('')}</g></svg>`;
const MANO = `<svg width="260" height="300" viewBox="0 0 260 300"><defs><linearGradient id="mn" x1="0" x2="1"><stop offset="0" stop-color="${SKIN[0]}"/><stop offset="1" stop-color="${SKIN[1]}"/></linearGradient></defs>
  <rect x="150" y="150" width="140" height="170" rx="30" fill="#2f4b7a"/>
  ${[0, 1, 2, 3].map(i => `<rect x="${40 + i * 6}" y="${40 + i * 44}" width="150" height="50" rx="25" fill="url(#mn)" stroke="rgba(120,60,30,.25)" stroke-width="3"/>`).join('')}
  <path d="M 120 40 C 150 30 200 40 210 80 L 210 230 C 190 270 150 270 130 240 Z" fill="url(#mn)"/></svg>`;
let F;
Reel.scene({
  name: 'tenedor', z: 40,
  build(r) {
    const w = css(el('div', '', r), { left: 0, top: 0, width: '1080px', height: '1920px' });
    const f = css(el('div', '', w), { left: '0px', top: '0px', width: '200px', height: '900px', transformOrigin: '100px 640px' }); f.innerHTML = TENEDOR;
    const h = css(el('div', '', f, MANO), { left: '-30px', top: '560px' });
    F = { w, f, h };
  },
  update(t, r) {
    const hookOn = t < T.tia + .4, back = t > T.salia - .3 && t < T.pag + .2;
    r.style.display = hookOn || back ? 'block' : 'none'; if (!(hookOn || back)) return;
    let x, y, rot, s;
    if (hookOn) {
      // pointing at you: tines at the centre, handle out to the lower right, wagging as if talking
      const out = E.in2(seg(t, T.tia - .15, T.tia + .35));
      const wag = Math.sin(t * 7) * 3 * (1 - out) + (t < .6 ? (1 - t / .6) * 8 : 0);
      x = 650 + out * 700; y = 1420 + out * 500; rot = -38 + wag; s = 1.25;
    } else {
      // «Salía ella, y tú no»: the same fork comes back and points at the empty slot
      const k = E.expo(seg(t, T.salia - .3, T.salia + .4)), o = E.in2(seg(t, T.pag - .3, T.pag + .2));
      const jab = t > T.no ? Math.sin((t - T.no) * 22) * 18 * Math.exp(-5 * (t - T.no)) : 0;
      x = 980 + (1 - k) * 600 + o * 600 + jab; y = 1240 + (1 - k) * 500 + jab * .6; rot = -40; s = .85;
    }
    F.f.style.left = x - 100 + 'px'; F.f.style.top = y - 640 + 'px';
    F.f.style.transform = `rotate(${rot}deg) scale(${s})`;
    F.f.style.filter = 'drop-shadow(-20px 30px 30px rgba(0,0,0,.45))';
  }
});

// ---------------------------------------------------------------- hook title
Reel.scene({
  name: 'gancho', z: 60,
  build(r) { this.g = el('div', 'gancho txt', r, '<span class="a rel">AGENTE<br>INMOBILIARIO</span><br><span class="b rel">en una comida <em class="rel">familiar</em></span>'); },
  update(t, r) {
    const o = E.in2(seg(t, T.tia - .25, T.tia + .15));
    r.style.display = t < T.tia + .2 ? 'block' : 'none';
    this.g.style.opacity = 1 - o; this.g.style.transform = `translateY(${-o * 60}px) scale(${1 + .015 * Math.sin(t * 3)})`;
  }
});

// ---------------------------------------------------------------- tags: TU TÍA / TU MADRE / TU CUÑADO / MARZO
Reel.scene({
  name: 'tags', z: 61,
  build(r) {
    this.tg = [['Tu <em>tía</em>', T.tia, T.madre], ['Tu <em>madre</em>', T.madre, T.cun], ['Tu <em>cuñado</em>', T.cun, T.marzo], ['En <em>marzo</em>', T.marzo + .7, T.busc]]
      .map(([h, a, b]) => ({ e: el('div', 'tag txt', r, `<span class="rel">${h}</span>`), a, b }));
  },
  update(t) {
    this.tg.forEach(g => {
      const k = inout(t, g.a + .15, g.b - .25, .35, .2, E.expo);
      g.e.style.opacity = k; g.e.style.transform = `translateY(${(1 - k) * 30}px)`;
      g.e.style.display = k > .01 ? 'block' : 'none';
    });
  }
});

// ---------------------------------------------------------------- 1 · the aunt's napkin
Reel.scene({
  name: 'servilleta', z: 30,
  build(r) {
    this.s = el('div', 'servi', r);
    el('div', 'borde', this.s);
    el('div', 'txt', this.s, `<svg width="640" height="640" viewBox="0 0 640 640" style="position:absolute;left:0;top:0">
      <g fill="none" stroke="#1f3fae" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
        <path d="M 90 190 L 400 186 L 404 470 L 94 474 Z"/><path d="M 250 188 L 252 330 L 96 332 M 252 330 L 402 328 M 330 330 L 332 470"/>
        <path d="M 160 474 L 160 452 M 196 474 L 196 452"/>
        <path d="M 470 250 C 520 280 520 360 470 400" /><path d="M 455 385 L 472 402 L 492 384"/>
      </g>
      <g font-family="Lora" font-style="italic" fill="#1f3fae">
        <text x="96" y="140" font-size="76" font-weight="600">3.º B</text>
        <text x="122" y="276" font-size="38">salón</text><text x="290" y="272" font-size="38">coc.</text>
        <text x="122" y="416" font-size="38">hab.</text><text x="262" y="416" font-size="34">hab.</text><text x="342" y="416" font-size="30">baño</text>
        <text x="300" y="574" font-size="86" font-weight="600">¿cuánto?</text></g>
      <ellipse cx="460" cy="548" rx="190" ry="70" fill="none" stroke="#1f3fae" stroke-width="5" transform="rotate(-4 460 548)"/></svg>`);
  },
  update(t, r) {
    const on = t > T.tia && t < T.madre + .5; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const k = E.expo(seg(t, T.miras - .25, T.miras + .45)), push = E.back(seg(t, T.saber - .05, T.saber + .35));
    const o = E.in2(seg(t, T.madre - .2, T.madre + .3));
    const x = lerp(-120, 320, k) - o * 900, y = lerp(980, 600, k) + 30 * push;
    this.s.style.left = x + 'px'; this.s.style.top = y + 'px';
    this.s.style.transform = `rotate(${lerp(-24, -5, k) + 3 * push}deg) scale(${lerp(.45, .98, k) + .06 * push})`;
    this.s.style.opacity = seg(t, T.miras - .25, T.miras - .1);
  }
});

// ---------------------------------------------------------------- 2 · the mother's plate fills with croquetas
Reel.scene({
  name: 'plato', z: 30,
  build(r) {
    this.p = css(el('div', 'plato-f', r), { left: '240px', top: '1010px', width: '780px', height: '290px' });
    css(el('div', '', this.p), { left: '120px', top: '50px', width: '540px', height: '170px', borderRadius: '50%', background: 'radial-gradient(ellipse at 45% 40%,#fff,#efe9dc)', boxShadow: 'inset 0 8px 16px rgba(0,0,0,.08)' });
    const pos = [[180, 120], [320, 126], [460, 120], [250, 66], [390, 70], [320, 16], [210, 10], [430, 6]];
    const a = W(3, 'madre').start, b = W(3, 'vivir').end + .1;
    this.c = pos.map(([x, y], i) => ({ e: el('div', 'croq', this.p), x, y, t0: a + i * (b - a) / pos.length, r: (i * 37 % 20) - 10 }));
  },
  update(t, r) {
    const on = t > T.madre && t < T.cun + .5; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const k = E.expo(seg(t, T.madre, T.madre + .5)), o = E.in2(seg(t, T.cun - .2, T.cun + .3));
    this.p.style.transform = `translate(${(1 - k) * 700 - o * 1000}px,0) rotate(${(1 - k) * 8}deg)`;
    this.c.forEach(c => {
      const f = seg(t, c.t0, c.t0 + .32), land = t > c.t0 + .32 ? Math.exp(-9 * (t - c.t0 - .32)) : 0;
      c.e.style.left = c.x - 10 + 'px'; c.e.style.top = lerp(-900, c.y, E.in2(f)) + 'px';
      c.e.style.opacity = t > c.t0 ? 1 : 0;
      c.e.style.transform = `rotate(${c.r}deg) scale(${1 + .18 * land},${1 - .2 * land})`;
    });
  }
});

// ---------------------------------------------------------------- the phone: the brother-in-law's app, then the search, then «y tú no»
function appAnuncios(s) {
  const d = el('div', 'app', s);
  d.innerHTML = `<div style="position:absolute;left:0;top:0;width:564px;height:1144px;background:linear-gradient(#f3f6f1,#fff 40%)">
    <div style="position:absolute;left:40px;top:110px;font:700 30px Inter;color:#2e7d4f">Anuncios</div>
    <div style="position:absolute;left:40px;top:190px;width:484px;font:800 64px/1.05 Poppins;letter-spacing:-2px;color:#111">Vende tu piso tú mismo</div>
    <div style="position:absolute;left:40px;top:370px;width:484px;font:500 32px/1.35 Inter;color:#555">Sin agencias. Sin comisiones.</div>
    <div style="position:absolute;left:40px;top:500px;width:484px;height:300px;border-radius:26px;background:#e3ebe0;overflow:hidden">
      <svg width="484" height="300" viewBox="0 0 484 300"><rect width="484" height="300" fill="#dfe8dc"/><rect x="90" y="60" width="300" height="240" fill="#c9b79a"/>${[...Array(8)].map((_, i) => `<rect x="${112 + (i % 4) * 70}" y="${84 + Math.floor(i / 4) * 100}" width="44" height="60" fill="#8f7c60"/>`).join('')}</svg></div>
    <div style="position:absolute;left:40px;top:850px;width:484px;height:140px;border-radius:30px;background:#2e7d4f;color:#fff;font:700 50px/140px Poppins;text-align:center">Publicar anuncio</div></div>`;
  return d;
}
function buscador(s) {
  const d = el('div', 'app', s);
  css(d, { background: '#f2f2f5' });
  const bar = css(el('div', 'txt', d), { left: '24px', top: '110px', width: '516px', height: '120px', borderRadius: '60px', background: '#fff', boxShadow: '0 6px 20px rgba(0,0,0,.1)', font: '600 44px/120px Inter', paddingLeft: '34px', color: '#111', whiteSpace: 'nowrap', overflow: 'hidden' });
  const q = el('span', 'rel', bar); const car = css(el('i', 'rel', bar), { display: 'inline-block', width: '4px', height: '52px', background: '#0A22F1', verticalAlign: 'middle', marginLeft: '3px' });
  const clip = css(el('div', '', d), { left: 0, top: '250px', width: '564px', height: '894px', overflow: 'hidden' });
  const lista = css(el('div', '', clip), { left: 0, top: '10px', width: '564px', height: '1500px' });
  const R = [['nexoinmobiliaria.es › vender › usera', 'Nexo · ¿Vendes tu piso en Usera?', 'Lo que hemos vendido en tu calle y cuánto vale el tuyo.', true],
    ['portal de pisos', 'Pisos en venta en Usera', 'Cientos de anuncios de particulares y agencias.'],
    ['casasmoscardo.es', 'Casas Moscardó · Inmobiliaria', 'Compra, venta y alquiler en Madrid.'],
    ['pisossur.com', 'Pisos Sur · Tu agencia en el sur', 'Más de 20 años de experiencia.']];
  const res = R.map(([u, tt, dd, top], i) => css(el('div', 'res txt', lista, `<div style="font:500 22px Inter;color:#2e7d4f">${u}</div><div style="font:700 34px/1.15 Poppins;color:${top ? '#0A22F1' : '#1c1c1e'};margin:6px 0">${tt}</div><div style="font:400 25px/1.3 Inter;color:#555">${dd}</div>`), { top: 10 + i * 230 + 'px' }));
  const hueco = css(el('div', 'hueco txt', lista, `<div style="position:absolute;left:30px;top:34px;font:700 36px Poppins;color:#9a9aa0">Tu agencia</div><div style="position:absolute;left:30px;top:90px;font:500 26px Inter;color:#b0b0b6">…</div>`), { top: 10 + 4 * 230 + 'px' });
  const sug = ['vender piso rápido', 'vender piso en Usera', 'vender piso sin agencia', 'vender piso heredado'].map((x, i) => css(el('div', 'txt', d, `<span class="rel" style="color:#8e8e93">⌕</span> <span class="rel">${x}</span>`), { left: '50px', top: 290 + i * 110 + 'px', font: '500 38px Inter', color: '#1c1c1e', whiteSpace: 'nowrap' }));
  const sello = css(el('div', 'sello txt', lista, 'NO APARECE'), { left: '40px', top: 10 + 4 * 230 + 44 + 'px', fontSize: '40px', letterSpacing: '2px' });
  return { d, bar, q, car, lista, res, hueco, sello, sug };
}
let P;
Reel.scene({
  name: 'movil', z: 35,
  build(r) {
    const mv_ = el('div', 'movil', r); const scr = el('div', 'scr', mv_); el('div', 'isla', mv_);
    const a = appAnuncios(scr); const b = buscador(scr);
    const st = css(el('div', 'txt', r, 'CUÑADO'), {}); st.className = 'sello txt';
    P = { mv: mv_, a, b, st };
  },
  update(t, r) {
    const on = (t > T.cun && t < T.marzo + .5) || (t > T.busc - .1 && t < T.pag + .9);
    r.style.display = on ? 'block' : 'none'; if (!on) return;
    let x, y, s, rot;
    if (t < T.marzo + .5) {
      // in the brother-in-law's hand, turned towards you
      const k = E.expo(seg(t, T.cun + .1, T.cun + .7)), o = E.in2(seg(t, T.marzo - .1, T.marzo + .4));
      const ll = t > T.llevais ? Math.sin((t - T.llevais) * 9) * 4 * Math.exp(-3 * (t - T.llevais)) : 0;
      x = lerp(1300, 700, k) + o * 900; y = 890; s = .56; rot = lerp(24, 7, k) + ll;
      P.a.style.display = 'block'; P.b.d.style.display = 'none';
      const sk = seg(t, T.solo - .05, T.solo + .25);
      P.st.style.display = t > T.solo - .05 && t < T.marzo + .1 ? 'block' : 'none';
      P.st.style.left = x - 480 + 'px'; P.st.style.top = '980px';
      P.st.style.transform = `rotate(-12deg) scale(${1 + 1.6 * (1 - E.out(sk))})`; P.st.style.opacity = sk * (1 - o);
    } else {
      // close-up of his phone: the search and the results, big; then it grows into the page
      P.st.style.display = 'none'; P.a.style.display = 'none'; P.b.d.style.display = 'block';
      const k = E.expo(seg(t, T.busc - .1, T.busc + .55)), g = E.io(seg(t, T.pag - .1, T.pag + .7));
      x = 540; y = lerp(2300, 1000, k); s = lerp(1.32, 2.4, g); rot = (1 - k) * -10;
      const B = P.b, q = 'vender piso en Usera', n = Math.round(q.length * seg(t, T.busc + .25, T.usera + .35));
      B.q.textContent = q.slice(0, n); B.car.style.opacity = (Math.floor(t * 3) % 2 || n < q.length) ? 1 : 0;
      B.sug.forEach((e, i) => { e.style.opacity = seg(t, T.busc + .3 + i * .1, T.busc + .5 + i * .1) * (1 - seg(t, T.usera + .2, T.usera + .4)); });
      B.res.forEach((e, i) => { const a = T.usera + .35 + i * .12; e.style.opacity = seg(t, a, a + .2); e.style.transform = `translateY(${(1 - E.out(seg(t, a, a + .3))) * 30}px)`; });
      const hl = E.out(seg(t, T.ella - .1, T.ella + .25)) * (1 - seg(t, T.salia, T.salia + .3));
      B.res[0].style.boxShadow = `0 0 0 ${6 * hl}px #0A22F1, 0 ${14 * hl}px ${40 * hl}px rgba(10,34,241,${.35 * hl})`;
      B.res[0].style.transform += ` scale(${1 + .05 * hl})`;
      // scroll down the results: «tú no»
      const sc = E.io(seg(t, T.res, T.res + 1.1));
      B.lista.style.transform = `translateY(${-sc * 640}px)`;
      B.hueco.style.opacity = seg(t, T.res + .4, T.res + .7);
      const sk = seg(t, T.no - .05, T.no + .22);
      B.sello.style.opacity = t > T.no - .05 ? 1 : 0; B.sello.style.transform = `rotate(-8deg) scale(${1 + 1.4 * (1 - E.out(sk))})`;
      r.style.opacity = 1 - seg(t, T.pag + .45, T.pag + .8);
      [B.bar, ...B.res, B.hueco, B.sello, ...B.sug].forEach(e => { const b = e.getBoundingClientRect(); e.classList.toggle('txt', t < T.pag && e.textContent.trim() !== '' && t > T.busc + .3 && b.top >= 392 && b.bottom <= 1528 && (e.style.opacity === '' || +e.style.opacity > 0)); });
    }
    P.mv.style.left = x - 300 + 'px'; P.mv.style.top = y - 590 + 'px';
    P.mv.style.transform = `rotate(${rot}deg) scale(${s})`;
  }
});

// ---------------------------------------------------------------- 4 · March: the window opens into the sold flat
Reel.scene({
  name: 'marzo', z: 20,
  build(r) {
    const w = el('div', 'marzo', r); el('div', 'fachada', w);
    w.insertAdjacentHTML('beforeend', `<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">
      <defs><linearGradient id="cr" x1="0" x2="1"><stop offset="0" stop-color="#3b3631"/><stop offset="1" stop-color="#1c1916"/></linearGradient></defs>
      ${[[90, 520], [700, 520], [90, 1260], [700, 1260]].map(([x, y]) => `<rect x="${x}" y="${y}" width="290" height="380" fill="#5e7286"/><rect x="${x - 14}" y="${y - 20}" width="318" height="24" fill="#f1e6d4"/>`).join('')}
      <rect x="330" y="560" width="420" height="560" fill="#3f5266"/><rect x="350" y="580" width="180" height="520" fill="#6f879c"/><rect x="550" y="580" width="180" height="520" fill="#6f879c"/>
      <rect x="250" y="1090" width="580" height="34" fill="#e9dcc6"/><rect x="250" y="1124" width="580" height="20" fill="rgba(0,0,0,.2)"/>
      ${[...Array(15)].map((_, i) => `<rect x="${262 + i * 39}" y="880" width="10" height="210" fill="url(#cr)"/>`).join('')}<rect x="250" y="870" width="580" height="18" rx="6" fill="#2a2622"/></svg>`);
    this.cartel = css(el('div', 'cartel txt', w, `<svg width="520" height="300" viewBox="0 0 520 300"><path d="M 120 0 L 90 60 M 400 0 L 430 60" stroke="#2a2622" stroke-width="6"/>
      <rect x="20" y="56" width="480" height="230" rx="16" fill="#1f8a5b"/><rect x="34" y="70" width="452" height="202" rx="10" fill="none" stroke="#fff" stroke-width="4" opacity=".6"/>
      <text x="260" y="168" text-anchor="middle" font-family="Poppins" font-weight="800" font-size="92" fill="#fff" letter-spacing="4">VENDIDO</text>
      <text x="260" y="236" text-anchor="middle" font-family="Inter" font-weight="600" font-size="36" fill="#d6f5e5">Nexo Inmobiliaria</text></svg>`), { left: '280px', top: '880px' });
    // a tree in front that blossoms: winter in the window, March outside
    const g = rng(38); let ramas = '', flores = '';
    const br = [[60, 1920, 160, 1200], [160, 1200, 40, 820], [160, 1200, 330, 860], [40, 820, -40, 560], [40, 820, 180, 600], [330, 860, 420, 640], [330, 860, 220, 700]];
    br.forEach(([a, b, c, d], i) => { ramas += `<path d="M ${a} ${b} Q ${(a + c) / 2 + 30} ${(b + d) / 2} ${c} ${d}" stroke="#4a3a2c" stroke-width="${i ? 26 - i * 2 : 60}" fill="none" stroke-linecap="round"/>`; });
    this.fl = [];
    for (let i = 0; i < 70; i++) { const p = br[2 + (i % 5)]; const u = g(); const x = p[2] + (g() - .5) * 220, y = p[3] + (g() - .5) * 220; flores += `<circle class="fl" cx="${x}" cy="${y}" r="${12 + g() * 16}" fill="${g() < .5 ? '#f7c6d6' : '#fbe1ea'}"/>`; }
    this.arbol = el('div', '', w, `<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0">${ramas}${flores}</svg>`);
    this.fl = [...this.arbol.querySelectorAll('.fl')];
    this.w = w;
  },
  update(t, r) {
    const on = t > T.marzo + .4 && t < T.busc + .7; r.style.display = on ? 'block' : 'none'; if (!on) return;
    // the window grows until it fills the frame, then March is behind it
    const k = E.io(seg(t, T.marzo + .45, T.marzo + 1.0));
    this.w.style.clipPath = `inset(${(1 - k) * 22}% ${(1 - k) * 13}% ${(1 - k) * 22}% ${(1 - k) * 13}% round ${(1 - k) * 12}px)`;
    this.w.style.transform = `scale(${1.08 - .08 * E.out(seg(t, T.marzo + .45, T.busc))})`;
    this.fl.forEach((f, i) => { const a = T.marzo + .9 + (i % 23) * .045; f.style.transform = `scale(${E.back(seg(t, a, a + .4))})`; f.style.transformBox = 'fill-box'; f.style.transformOrigin = 'center'; });
    const ck = seg(t, T.vende - .1, T.vende + .4), sw = t > T.otra ? Math.sin((t - T.otra) * 6) * 9 * Math.exp(-1.6 * (t - T.otra)) : 0;
    this.cartel.style.opacity = ck; this.cartel.style.transform = `translateY(${(1 - E.back(ck)) * -120}px) rotate(${sw + Math.sin(t * 2) * 1.2}deg)`;
    this.w.style.opacity = 1 - seg(t, T.busc + .3, T.busc + .7);
  }
});

let OF;
Reel.scene({ name: 'oferta', z: 97, build(r) { OF = r; }, update(t, r) { r.style.display = t > T.pag ? 'block' : 'none'; } });
// ---------------------------------------------------------------- 8 · the page for the agent who listens: «¿Vendes tu piso en Usera?»
Reel.scene({
  name: 'pagina', z: 70,
  build(r) {
    const p = el('div', 'pagina', r);
    p.innerHTML = `<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:linear-gradient(#f7f3ea,#efe8da)"></div>
      <div class="flexr" style="position:absolute;left:70px;top:290px;width:940px;display:flex;justify-content:space-between;font:700 40px Poppins;color:#111"><span>Tu Inmobiliaria</span><span style="font-size:50px">≡</span></div>
      <div class="txt" style="position:absolute;left:70px;top:480px;width:940px;font:800 104px/1 Poppins;letter-spacing:-4px;color:#111">¿Vendes tu piso en <span class="rel" style="color:#0A22F1">Usera</span>?</div>
      <div class="barrio" style="position:absolute;left:0;top:700px;width:1080px;height:640px;overflow:hidden"><svg width="1400" height="640" viewBox="0 0 1400 640">
        <rect width="1400" height="640" fill="#cfe0ea"/>${[...Array(11)].map((_, i) => { const h = 260 + (i * 73 % 200), c = ['#e6b98f', '#d79a74', '#c9b28c', '#e2c6a2', '#b98a6a'][i % 5]; return `<rect x="${i * 130}" y="${640 - h}" width="124" height="${h}" fill="${c}"/>${[...Array(Math.floor(h / 70))].map((_, j) => `<rect x="${i * 130 + 22}" y="${640 - h + 24 + j * 66}" width="30" height="40" fill="#7b6a58"/><rect x="${i * 130 + 72}" y="${640 - h + 24 + j * 66}" width="30" height="40" fill="#7b6a58"/>`).join('')}`; }).join('')}
        <rect x="0" y="600" width="1400" height="40" fill="#8e8578"/></svg></div>
      <div style="position:absolute;left:0;top:1220px;width:1080px;height:700px;background:linear-gradient(#1b2036,#0c0f1f)"></div><div class="txt flexr" style="position:absolute;left:70px;top:1080px;width:940px;display:flex;gap:24px;filter:drop-shadow(0 14px 24px rgba(0,0,0,.35))">
        <div style="flex:1.3;height:120px;border-radius:24px;background:#0A22F1;color:#fff;font:700 42px/120px Poppins;text-align:center">Valorar mi piso</div>
        <div style="flex:1;height:120px;border-radius:24px;background:#25D366;color:#fff;font:700 42px/120px Poppins;text-align:center">WhatsApp</div></div>`;
    this.p = p; this.barrio = p.querySelector('.barrio svg');
    this.osc = css(el('div', '', r), { left: 0, top: 0, width: '1080px', height: '1920px', background: 'linear-gradient(rgba(8,12,40,.08) 0%,rgba(8,12,40,.12) 33%,rgba(8,12,40,.8) 40%,rgba(8,12,40,.82) 70%,rgba(8,12,40,.55))' });
    this.of = el('div', 'oferta txt', OF, '<span class="rel"><b class="rel">NUEVO</b> · te diseñamos <b class="rel">GRATIS</b><br>la página para captar pisos en tu barrio</span>');
  },
  update(t, r) {
    const on = t > T.pag; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const k = E.expo(seg(t, T.pag, T.pag + .6));
    this.p.style.clipPath = `inset(${(1 - k) * 30}% ${(1 - k) * 22}% ${(1 - k) * 30}% ${(1 - k) * 22}% round ${(1 - k) * 60}px)`;
    this.barrio.style.transform = `translateX(${-((t - T.pag) * 22)}px)`;
    const d = E.io(seg(t, T.cta - .35, T.cta + .2));
    this.osc.style.opacity = d;
    this.of.style.opacity = E.out(seg(t, T.pag + .4, T.pag + .9)); this.of.style.top = '1290px';
    const fin = E.io(seg(t, Reel.anchors.end0 - .5, Reel.anchors.end0)); const tx = this.p.querySelectorAll('.txt'); tx[0].style.opacity = 1 - fin; tx[1].style.opacity = 1 - d;
  }
});

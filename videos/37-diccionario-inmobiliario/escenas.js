// =====================================================================
//  37 · Diccionario inmobiliario (formato A · humor)
//  Un diccionario de papel. Cada palabra de anuncio es una página: arriba la entrada enorme,
//  abajo el piso de verdad dibujado a tinta. Se pasa la página de verdad entre palabras.
//  La última hoja que se pasa es la web de una agencia: «Trato personalizado.» se borra
//  letra a letra y queda el cursor en un hueco. Nueve webs iguales, un marco que elige al azar,
//  una se vuelve nuestra. Todo dibujo plano en código, sin 3D.
// =====================================================================
Reel.config({ ctaTop: 760, grain: true });

const T = {
  cama: W(1, 'cama').start, toca: W(1, 'toca').start, paredes: W(1, 'paredes').start,
  f2: L(2).start - .55, una: W(2, 'una').start, ventana: W(2, 'ventana').start,
  f3: L(3).start - .55, todas3: W(3, 'todas').start, tirarlo: W(3, 'tirarlo').start,
  f4: L(4).start - .55, metro: W(4, 'metro').start, debajo: W(4, 'debajo').start, salon: W(4, 'salón').start,
  f5: L(5).start - .55, dormir: W(5, 'dormir').start,
  f6: L(5).end + .45, web: W(6, 'web').start, trato: W(6, 'trato').start, no: W(6, 'no').start, poner: W(6, 'poner').start,
  grid: L(7).start - .25, mismo: W(7, 'mismo').start, elige: W(7, 'elige').start, azar: W(7, 'azar').start,
  nuestra: L(7).end + .2, cta: CTA.start
};
Object.entries(T).forEach(([k, v]) => Reel.anchor(k, v));
const FLIP = [T.f2, T.f3, T.f4, T.f5, T.f6];   // page i flips away at FLIP[i]
const FD = 0.55;

// ---------------------------------------------------------------- paper grain (drawn once)
function paperTex(seed) {
  const c = document.createElement('canvas'); c.width = 470; c.height = 430;
  const g = c.getContext('2d'); const r = rng(seed);
  g.fillStyle = '#f3ecdb'; g.fillRect(0, 0, 470, 430);
  for (let i = 0; i < 9000; i++) { const v = r(); g.fillStyle = v < .5 ? `rgba(120,96,60,${r() * .07})` : `rgba(255,255,250,${r() * .12})`; g.fillRect(r() * 470, r() * 430, 1 + r() * 1.6, 1 + r() * 1.6); }
  for (let i = 0; i < 40; i++) { g.strokeStyle = `rgba(140,110,70,${.03 + r() * .04})`; g.lineWidth = .6; g.beginPath(); const x = r() * 470, y = r() * 430; g.moveTo(x, y); g.lineTo(x + (r() - .5) * 60, y + (r() - .5) * 20); g.stroke(); }
  return c.toDataURL('image/png');
}

// ---------------------------------------------------------------- drawings (SVG 860x520, ink #1d2140)
const INK = '#1d2140';
const DRAW = [
  // 1 · coqueto: plan of a bedroom, the bed fills the floor, the door hits the bed
  `<svg viewBox="0 0 860 520" width="860" height="520">
    <defs><pattern id="hat1" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#2a2e52"/><line x1="0" y1="0" x2="0" y2="12" stroke="#5a5f8c" stroke-width="3"/></pattern></defs>
    <g font-family="DejaVu Sans Mono" font-size="22" fill="${INK}" font-weight="700">
      <line x1="70" y1="26" x2="790" y2="26" stroke="${INK}" stroke-width="2.5"/><line x1="70" y1="14" x2="70" y2="38" stroke="${INK}" stroke-width="2.5"/><line x1="790" y1="14" x2="790" y2="38" stroke="${INK}" stroke-width="2.5"/>
      <rect x="370" y="12" width="120" height="28" fill="#f3ecdb"/><text x="430" y="34" text-anchor="middle">2,00 m</text>
      <line x1="834" y1="80" x2="834" y2="470" stroke="${INK}" stroke-width="2.5"/><line x1="822" y1="80" x2="846" y2="80" stroke="${INK}" stroke-width="2.5"/><line x1="822" y1="470" x2="846" y2="470" stroke="${INK}" stroke-width="2.5"/>
      <rect x="820" y="245" width="28" height="60" fill="#f3ecdb"/><text x="834" y="275" text-anchor="middle" transform="rotate(-90 834 275)">1,50</text>
    </g>
    <g id="pared"><rect x="56" y="56" width="748" height="438" fill="none" stroke="url(#hat1)" stroke-width="30"/></g>
    <rect x="571" y="474" width="138" height="40" fill="#f3ecdb"/>
    <path d="M 709 490 A 138 138 0 0 0 571 352" fill="none" stroke="${INK}" stroke-width="2.5" stroke-dasharray="8 8" opacity=".55"/>
    <g id="cama">
      <rect x="72" y="72" width="716" height="406" rx="10" fill="#e59a80" stroke="${INK}" stroke-width="5"/>
      <rect x="72" y="72" width="716" height="120" rx="10" fill="#f6e7d6" stroke="${INK}" stroke-width="5"/>
      <rect x="104" y="92" width="290" height="82" rx="26" fill="#fff8ee" stroke="${INK}" stroke-width="4.5"/>
      <rect x="466" y="92" width="290" height="82" rx="26" fill="#fff8ee" stroke="${INK}" stroke-width="4.5"/>
      <path d="M 72 232 Q 430 252 788 228" fill="none" stroke="${INK}" stroke-width="4"/>
      <path d="M 120 300 L 740 300 M 120 360 L 740 360 M 120 420 L 740 420" stroke="#b9664f" stroke-width="3" stroke-dasharray="14 12"/>
      <g id="arrugas" opacity="0" stroke="${INK}" stroke-width="3.5" fill="none" stroke-linecap="round"><path d="M 90 260 q 30 -14 60 0"/><path d="M 770 270 q -30 -14 -60 0"/><path d="M 92 450 q 30 -14 60 0"/><path d="M 768 446 q -30 -14 -60 0"/></g>
    </g>
    <g id="puerta"><rect x="571" y="484" width="138" height="12" fill="#c9a77a" stroke="${INK}" stroke-width="4"/><circle cx="588" cy="478" r="6" fill="${INK}"/></g>
    <g id="toc" opacity="0" stroke="#c8331f" stroke-width="6" stroke-linecap="round"><line x1="560" y1="440" x2="538" y2="420"/><line x1="575" y1="430" x2="572" y2="404"/><line x1="548" y1="462" x2="522" y2="456"/></g>
  </svg>`,
  // 2 · luminoso: a huge wall, one tiny window, a plant that stretches to it
  `<svg viewBox="0 0 860 520" width="860" height="520">
    <defs><pattern id="rayas" width="44" height="520" patternUnits="userSpaceOnUse"><rect width="44" height="520" fill="#7c7a72"/><rect width="20" height="520" fill="#86837a"/></pattern>
      <linearGradient id="haz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".75"/><stop offset="1" stop-color="#ffe9a8" stop-opacity=".18"/></linearGradient></defs>
    <rect x="0" y="0" width="860" height="440" fill="url(#rayas)"/>
    <rect x="0" y="440" width="860" height="80" fill="#6a4a32"/>
    <path d="M 0 462 H 860 M 0 488 H 860" stroke="#4f3524" stroke-width="3"/><path d="M 120 440 v 22 M 340 462 v 26 M 560 440 v 22 M 760 462 v 26 M 230 488 v 32 M 650 488 v 32" stroke="#4f3524" stroke-width="3"/>
    <rect x="0" y="430" width="860" height="12" fill="#5b5952"/>
    <g id="hz" opacity="0"><polygon points="736,64 770,64 640,460 540,460" fill="url(#haz)"/><ellipse cx="590" cy="462" rx="56" ry="9" fill="#ffefb8" opacity=".9"/></g>
    <g id="ven"><rect x="732" y="56" width="42" height="50" fill="#2b3148" stroke="${INK}" stroke-width="6"/><rect id="vidrio" x="735" y="59" width="36" height="44" fill="#3c4466"/><path d="M 753 56 v 50 M 732 81 h 42" stroke="${INK}" stroke-width="4"/></g>
    <g stroke="${INK}" stroke-width="5" fill="#d9cdb4"><rect x="80" y="150" width="190" height="140" fill="#3a3d4a"/><rect x="96" y="166" width="158" height="108" fill="#55607a" stroke-width="3"/></g>
    <g id="silla" stroke="${INK}" stroke-width="5" fill="#9a5b3a"><rect x="420" y="300" width="120" height="16"/><rect x="420" y="200" width="16" height="116"/><line x1="428" y1="316" x2="428" y2="438"/><line x1="532" y1="316" x2="532" y2="438"/></g>
    <g id="planta"><path id="tallo" d="M 230 400 C 230 340 230 280 230 220" fill="none" stroke="#3f6b3a" stroke-width="9" stroke-linecap="round"/>
      <g id="hojas" fill="#5f9a4e" stroke="${INK}" stroke-width="3.5"><ellipse id="h1" cx="230" cy="300" rx="34" ry="14"/><ellipse id="h2" cx="230" cy="260" rx="30" ry="12"/><ellipse id="h3" cx="230" cy="222" rx="26" ry="11"/></g>
      <path d="M 196 398 h 68 l -10 42 h -48 z" fill="#c2613f" stroke="${INK}" stroke-width="5"/></g>
  </svg>`,
  // 3 · muchas posibilidades: seventies wallpaper, a hanging bulb, and a sledgehammer
  `<svg viewBox="0 0 860 520" width="860" height="520">
    <defs><pattern id="setenta" width="96" height="96" patternUnits="userSpaceOnUse"><rect width="96" height="96" fill="#d8a35a"/><circle cx="48" cy="48" r="34" fill="#b8632e"/><circle cx="48" cy="48" r="20" fill="#e8c27c"/><circle cx="0" cy="0" r="14" fill="#7a4424"/><circle cx="96" cy="96" r="14" fill="#7a4424"/><circle cx="96" cy="0" r="14" fill="#7a4424"/><circle cx="0" cy="96" r="14" fill="#7a4424"/></pattern>
      <pattern id="azul" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#6f9aa8"/><rect x="2" y="2" width="36" height="36" fill="#86b0bc"/></pattern></defs>
    <rect x="0" y="0" width="860" height="360" fill="url(#setenta)"/>
    <rect x="0" y="360" width="860" height="110" fill="url(#azul)"/>
    <rect x="0" y="354" width="860" height="10" fill="#5a3a22"/>
    <rect x="0" y="470" width="860" height="50" fill="#9a8a70"/><path d="M 0 470 H 860" stroke="${INK}" stroke-width="4"/>
    <path d="M 300 40 l 20 40 l -14 30 l 26 50 l -18 40" fill="none" stroke="#4a2a16" stroke-width="3"/>
    <path d="M 560 0 l 60 40 l 0 40" fill="#efe4cc" stroke="${INK}" stroke-width="3" opacity=".9"/>
    <g id="cuadro" transform="rotate(-7 160 150)"><rect x="100" y="100" width="120" height="96" fill="#efe1c4" stroke="#6b3f1f" stroke-width="10"/><path d="M 112 180 l 30 -34 l 22 20 l 16 -14 l 28 28" fill="none" stroke="#6b8a5a" stroke-width="5"/></g>
    <g id="bombilla"><line x1="430" y1="0" x2="430" y2="110" stroke="${INK}" stroke-width="3"/><rect x="420" y="106" width="20" height="18" fill="#6b6b6b"/><circle cx="430" cy="140" r="22" fill="#fff4c4" stroke="${INK}" stroke-width="3"/></g>
    <g id="hueco" opacity="0"><polygon points="470,130 560,96 650,150 676,250 620,330 520,340 450,280 440,190" fill="#3a1d12"/>
      <g fill="#a54a2c" stroke="#3a1d12" stroke-width="3"><rect x="486" y="160" width="60" height="28"/><rect x="552" y="160" width="60" height="28"/><rect x="516" y="194" width="60" height="28"/><rect x="582" y="194" width="60" height="28"/><rect x="486" y="228" width="60" height="28"/><rect x="552" y="228" width="60" height="28"/><rect x="516" y="262" width="60" height="28"/></g>
      <polygon points="470,130 560,96 650,150 676,250 620,330 520,340 450,280 440,190" fill="none" stroke="#efe4cc" stroke-width="6" stroke-linejoin="round"/></g>
    <g id="cascotes"></g>
    <g id="maza"><rect x="0" y="-14" width="420" height="28" rx="12" fill="#b98a55" stroke="${INK}" stroke-width="5"/><path d="M 30 -6 H 380 M 60 6 H 300" stroke="#8a5f34" stroke-width="2.5"/>
      <rect x="-60" y="-52" width="92" height="104" rx="10" fill="#4a4f60" stroke="${INK}" stroke-width="6"/><rect x="-52" y="-44" width="20" height="88" fill="#7a8094"/></g>
  </svg>`,
  // 4 · bien comunicado: the living room and the metro tunnel right under it
  `<svg viewBox="0 0 860 520" width="860" height="520">
    <defs><pattern id="tierra" width="30" height="30" patternUnits="userSpaceOnUse"><rect width="30" height="30" fill="#8a6a4a"/><circle cx="7" cy="9" r="2.4" fill="#6c5036"/><circle cx="21" cy="22" r="2" fill="#a2825e"/></pattern>
      <pattern id="hat4" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="12" height="12" fill="#9a9a96"/><line x1="0" y1="0" x2="0" y2="12" stroke="#6e6e6a" stroke-width="3"/></pattern></defs>
    <rect x="0" y="0" width="860" height="300" fill="#cfdac4"/>
    <g id="salon">
      <g id="cuadro4"><rect x="80" y="60" width="150" height="100" fill="#f3ead2" stroke="${INK}" stroke-width="7"/><circle cx="155" cy="110" r="26" fill="#e59a80"/></g>
      <path d="M 70 290 v -90 q 0 -24 24 -24 h 230 q 24 0 24 24 v 90 z" fill="#3e5f8a" stroke="${INK}" stroke-width="5"/><rect x="96" y="214" width="226" height="40" rx="10" fill="#4f74a6" stroke="${INK}" stroke-width="4"/>
      <rect x="420" y="232" width="200" height="14" fill="#a8774a" stroke="${INK}" stroke-width="4"/><line x1="440" y1="246" x2="440" y2="298" stroke="${INK}" stroke-width="5"/><line x1="600" y1="246" x2="600" y2="298" stroke="${INK}" stroke-width="5"/>
      <g id="vaso1"><path d="M 470 180 h 34 l -5 52 h -24 z" fill="#e8f2f8" stroke="${INK}" stroke-width="4"/><path id="agua1" d="M 473 202 h 28 l -3 28 h -22 z" fill="#8cc4e0"/></g>
      <g id="vaso2"><path d="M 540 180 h 34 l -5 52 h -24 z" fill="#e8f2f8" stroke="${INK}" stroke-width="4"/><path d="M 543 202 h 28 l -3 28 h -22 z" fill="#8cc4e0"/></g>
      <line x1="760" y1="298" x2="760" y2="110" stroke="${INK}" stroke-width="6"/><ellipse cx="760" cy="298" rx="34" ry="6" fill="${INK}"/>
      <g id="pantalla"><line x1="760" y1="110" x2="760" y2="80" stroke="${INK}" stroke-width="3"/><path d="M 720 80 h 80 l 22 -54 h -124 z" fill="#f2c45a" stroke="${INK}" stroke-width="5"/></g>
    </g>
    <rect x="0" y="298" width="860" height="30" fill="url(#hat4)" stroke="${INK}" stroke-width="4"/>
    <rect x="0" y="328" width="860" height="192" fill="url(#tierra)"/>
    <rect x="-10" y="372" width="880" height="124" rx="60" fill="#2b2a30" stroke="${INK}" stroke-width="6"/>
    <path d="M 0 480 H 860" stroke="#8e8e96" stroke-width="5"/><path d="M 0 488 H 860" stroke="#5a5a62" stroke-width="3" stroke-dasharray="20 14"/>
    <g id="tren"><rect x="0" y="384" width="1400" height="92" rx="34" fill="#d7dde6" stroke="${INK}" stroke-width="5"/><rect x="0" y="446" width="1400" height="12" fill="#c8331f"/>
      ${Array.from({ length: 16 }, (_, i) => `<rect x="${40 + i * 84}" y="398" width="58" height="36" rx="6" fill="#ffe7a0" stroke="${INK}" stroke-width="3"/>`).join('')}
      <path d="M 1400 400 q 40 0 40 40 v 30 h -40 z" fill="#d7dde6" stroke="${INK}" stroke-width="5"/><circle cx="1424" cy="452" r="6" fill="#fff6c8"/></g>
    <g id="temblor" opacity="0" stroke="${INK}" stroke-width="4" stroke-linecap="round" fill="none"><path d="M 456 160 q -10 -10 0 -20"/><path d="M 590 160 q 10 -10 0 -20"/><path d="M 700 40 q -14 -8 -10 -22"/><path d="M 826 40 q 14 -8 10 -22"/></g>
  </svg>`,
  // 5 · zona con mucha vida: a bedroom on top of three bars
  `<svg viewBox="0 0 860 520" width="860" height="520">
    <rect x="0" y="0" width="860" height="250" fill="#1f2450"/>
    <rect x="600" y="40" width="150" height="120" fill="#0d1030" stroke="${INK}" stroke-width="7"/><circle cx="700" cy="82" r="20" fill="#f3ecdb"/><circle cx="708" cy="76" r="18" fill="#0d1030"/><path d="M 675 40 v 120 M 600 100 h 150" stroke="${INK}" stroke-width="5"/>
    <g id="camav"><rect x="60" y="150" width="400" height="80" rx="12" fill="#e59a80" stroke="${INK}" stroke-width="5"/><rect x="60" y="120" width="26" height="110" fill="#a8774a" stroke="${INK}" stroke-width="4"/>
      <path d="M 120 150 q 120 -60 260 0" fill="#e59a80" stroke="${INK}" stroke-width="5"/><g id="almohada"><rect x="88" y="104" width="120" height="44" rx="18" fill="#fff8ee" stroke="${INK}" stroke-width="4"/></g></g>
    <rect x="490" y="176" width="70" height="56" fill="#a8774a" stroke="${INK}" stroke-width="4"/>
    <rect x="484" y="128" width="84" height="46" rx="8" fill="#141414" stroke="${INK}" stroke-width="4"/><text id="reloj" x="526" y="162" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700" font-size="28" fill="#ff3b30">03:47</text>
    <rect x="0" y="244" width="860" height="22" fill="#55586e" stroke="${INK}" stroke-width="4"/>
    <rect x="0" y="266" width="860" height="254" fill="#14122a"/>
    ${[0, 1, 2].map(i => `<g transform="translate(${16 + i * 286},0)"><rect x="0" y="290" width="256" height="230" fill="#2a2540" stroke="${INK}" stroke-width="5"/><rect x="28" y="390" width="200" height="130" fill="#f0a64a" opacity=".85"/><rect x="28" y="390" width="200" height="130" fill="none" stroke="${INK}" stroke-width="5"/><path d="M 128 390 v 130" stroke="${INK}" stroke-width="4"/></g>`).join('')}
    <g font-family="Poppins" font-weight="700" text-anchor="middle">
      <text id="n1" x="144" y="364" font-size="58" fill="#ff4fa3" stroke="#ff4fa3" stroke-width="1">BAR</text>
      <text id="n2" x="430" y="364" font-size="52" fill="#4fe3ff" stroke="#4fe3ff" stroke-width="1">COPAS</text>
      <text id="n3" x="716" y="362" font-size="44" fill="#c6ff4f" stroke="#c6ff4f" stroke-width="1">KARAOKE</text></g>
    <g id="ondas" fill="none" stroke="#ff4fa3" stroke-width="5" stroke-linecap="round"></g>
  </svg>`
];
const ENTRIES = [
  { hw: 'co·que·to', fs: 200, gram: 'adj.', fon: '[ko.ˈke.to]', tab: 'C', bg: ['#a54a36', '#5a1f16'], top: 0 },
  { hw: 'lu·mi·no·so', fs: 170, gram: 'adj.', fon: '[lu.mi.ˈno.so]', tab: 'L', bg: ['#4a5466', '#1c2230'], top: 1 },
  { hw: 'mu·chas<br>po·si·bi·li·da·des', fs: 104, gram: 'loc.', fon: '', tab: 'M', bg: ['#55663a', '#1f2914'], top: 2 },
  { hw: 'bien<br>co·mu·ni·ca·do', fs: 116, gram: 'loc. adj.', fon: '', tab: 'B', bg: ['#1f4fa8', '#0b1b4a'], top: 3 },
  { hw: 'zo·na con<br>mu·cha vi·da', fs: 116, gram: 'loc.', fon: '', tab: 'Z', bg: ['#4a1f66', '#1a0826'], top: 4 },
];
const PX = 70, PY = 452, PW = 940, PH = 856;

// ---------------------------------------------------------------- background colour per word
Reel.scene({
  name: 'fondo', z: 1,
  build(r) {
    this.l = ENTRIES.map(e => { const d = el('div', 'fnd', r); d.style.background = `radial-gradient(ellipse 85% 60% at 50% 40%,${e.bg[0]},${e.bg[1]} 100%)`; return d; });
    this.n = el('div', 'fnd', r); this.n.style.background = 'radial-gradient(ellipse 85% 60% at 50% 40%,#13206e,#04051C 75%)';
    this.letras = ENTRIES.map(e => el('div', 'letra', r, e.tab));
    this.motas = el('div', 'motas', r);
    const g = rng(37); for (let i = 0; i < 26; i++) css(el('i', 'mota', this.motas), { left: g() * 1080 + 'px', top: g() * 1920 + 'px', width: 4 + g() * 10 + 'px', height: 4 + g() * 10 + 'px', opacity: .08 + g() * .12 });
  },
  update(t) {
    this.l.forEach((d, i) => d.style.opacity = i === 0 ? 1 : E.io(seg(t, FLIP[i - 1] + .1, FLIP[i - 1] + FD)));
    this.n.style.opacity = E.io(seg(t, FLIP[4] + .1, FLIP[4] + FD));
    this.letras.forEach((d, i) => { const a = i === 0 ? -9 : FLIP[i - 1] + .1, b = FLIP[i] + .1; const k = inout(t, a, b, .5, .35);
      d.style.opacity = k * .16; d.style.transform = `translateY(${(1 - k) * 60 - t * 4}px) rotate(${-6 + Math.sin(t * .4 + i) * 2}deg)`; });
    this.motas.style.transform = `translateY(${-t * 9}px)`;
  }
});

// ---------------------------------------------------------------- the book: page stack, thumb index and the pages
let PAGES = [], WEBPAGE;
Reel.scene({
  name: 'libro', z: 10,
  build(r) {
    const b = this.b = el('div', 'libro', r); css(b, { left: PX + 'px', top: PY + 'px', width: PW + 'px', height: PH + 'px' });
    el('div', 'tapa', b); el('div', 'canto', b);
    // thumb index tabs (right edge)
    this.tabs = ['C', 'L', 'M', 'B', 'Z', 'T'].map((c, i) => { const d = el('div', 'tab txt', b, c); d.style.top = 70 + i * 120 + 'px'; return d; });
    // the web page lies under the last paper page
    WEBPAGE = Web(el('div', 'hoja web', b));
    PAGES = ENTRIES.map((e, i) => {
      const p = el('div', 'hoja', b); p.style.zIndex = 50 - i;
      const f = el('div', 'cara', p); f.style.backgroundImage = `url(${paperTex(11 + i)})`;
      el('div', 'amarillo', f);
      const hd = el('div', 'hdr txt', f, 'DICCIONARIO INMOBILIARIO'); el('div', 'pag txt', f, (112 + i * 37) + '');
      const hw = el('div', 'hw txt', f, e.hw); hw.style.fontSize = e.fs + 'px';
      const gr = el('div', 'gram txt', f, `<i>${e.gram}</i>  <span>${e.fon}</span>`);
      const hwH = e.hw.includes('<br>') ? 2 : 1; hw.style.top = '78px'; gr.style.top = (78 + hwH * e.fs * 1.02 + 6) + 'px';
      el('div', 'regla', f).style.top = (78 + hwH * e.fs * 1.02 + 62) + 'px';
      const dw = el('div', 'dib', f, DRAW[i]); dw.style.transform = `scale(${hwH > 1 ? .82 : .9})`;
      const sh = el('div', 'sombraflip', p);
      return { p, f, dw, sh, svg: dw.querySelector('svg'), q: s => dw.querySelector(s) };
    });
    this.s = el('div', 'sombrahoja', b);
    // drawing 3: debris pieces
    const cas = PAGES[2].q('#cascotes'); const g = rng(5); this.cas = [];
    for (let i = 0; i < 16; i++) { const n = document.createElementNS('http://www.w3.org/2000/svg', 'rect'); const w = 14 + g() * 26; n.setAttribute('width', w); n.setAttribute('height', w * .5); n.setAttribute('fill', g() < .5 ? '#a54a2c' : '#d8a35a'); n.setAttribute('stroke', '#3a1d12'); n.setAttribute('stroke-width', '2'); cas.appendChild(n); this.cas.push({ n, vx: 160 + g() * 520, vy: -260 - g() * 420, r: (g() - .5) * 900, x0: 540 + (g() - .5) * 120, y0: 200 + (g() - .5) * 120 }); }
    // drawing 5: sound waves
    const on = PAGES[4].q('#ondas'); this.ondas = [];
    for (let i = 0; i < 9; i++) { const n = document.createElementNS('http://www.w3.org/2000/svg', 'path'); on.appendChild(n); this.ondas.push(n); }
  },
  update(t, r) {
    const on = t < T.grid + .6; this.b.style.display = on ? 'block' : 'none'; if (!on) return;
    // flips
    PAGES.forEach((pg, i) => {
      const k = E.io2(seg(t, FLIP[i], FLIP[i] + FD));
      pg.p.style.display = k >= 1 ? 'none' : 'block';
      pg.p.style.transform = `rotateY(${-k * 178}deg)`;
      pg.sh.style.opacity = Math.sin(k * Math.PI) * .55;
      pg.f.querySelectorAll('.txt').forEach(n => n.style.opacity = 1 - seg(k, .22, .36));
    });
    // shadow cast on the page underneath while one flips
    let sk = 0; FLIP.forEach(f => { sk = Math.max(sk, Math.sin(E.io2(seg(t, f, f + FD)) * Math.PI)); });
    this.s.style.opacity = sk * .5;
    // active thumb tab
    let idx = FLIP.filter(f => t > f + FD * .5).length;
    this.tabs.forEach((d, i) => d.classList.toggle('on', i === idx));
    // the book shakes on the impacts
    const hit = (a, amp) => amp * Math.exp(-6 * Math.max(0, t - a)) * (t > a ? Math.sin((t - a) * 60) : 0);
    const metroSh = 5 * inout(t, T.debajo - .4, T.salon + .5, .3, .4) * Math.sin(t * 47);
    this.b.style.transform = `translate(${hit(T.tirarlo, 14) + metroSh}px,${hit(T.toca, 5) + hit(T.tirarlo, 8)}px)`;
    // web page and grid transition: the web becomes one card of the grid
    const gk = E.io(seg(t, T.grid, T.grid + .55));
    this.b.style.opacity = 1 - gk;
    // slow push-in on the agency web, then back out before it becomes a card
    const push = E.io(seg(t, T.web - .2, T.no)) * (1 - E.io(seg(t, T.poner + .9, T.grid)));
    this.b.style.transform += ` scale(${1 - gk * .66})`;
    WEBPAGE.ed.style.transform = `scale(${1 + push * .12}) translateX(${-push * 30}px)`;
    WEBPAGE.update(t);
    this.dib(t);
  },
  dib(t) {
    const P = PAGES;
    // 1 · coqueto: the door keeps knocking on the bed (already in frame 0)
    if (t < FLIP[0] + FD) {
      const knock = Math.abs(Math.sin(t * 7.5));
      const big = Math.exp(-5 * Math.max(0, t - T.toca)) * (t > T.toca ? 1 : 0);
      const a = 6 + 4 * knock + 6 * big * Math.abs(Math.cos((t - T.toca) * 22));
      P[0].q('#puerta').setAttribute('transform', `rotate(${a} 709 490)`);
      P[0].q('#toc').setAttribute('opacity', knock > .85 || (big > .3) ? 1 : 0);
      const sq = E.back(seg(t, T.paredes - .05, T.paredes + .45));
      P[0].q('#pared rect').setAttribute('stroke-width', 30 + sq * 22);
      P[0].q('#cama').setAttribute('transform', `translate(430 275) scale(${1 - .03 * sq} ${1 - .045 * sq}) translate(-430 -275)`);
      P[0].q('#arrugas').setAttribute('opacity', sq);
    }
    // 2 · luminoso: the window lights up, the plant stretches to it
    if (t > FLIP[0] - .2 && t < FLIP[1] + FD) {
      const lk = E.out(seg(t, T.una - .05, T.una + .35));
      P[1].q('#hz').setAttribute('opacity', lk * (.85 + .15 * Math.sin(t * 9)));
      P[1].q('#vidrio').setAttribute('fill', lk > .5 ? '#fff2b8' : '#3c4466');
      const pop = 1 + .5 * Math.sin(Math.PI * seg(t, T.una - .05, T.una + .4));
      P[1].q('#ven').setAttribute('transform', `translate(753 81) scale(${pop}) translate(-753 -81)`);
      const bend = E.io(seg(t, T.una + .1, T.ventana + .9));
      const tx = 230 + bend * 300, ty = 220 - bend * 120;
      P[1].q('#tallo').setAttribute('d', `M 230 400 C 230 ${330 - bend * 30} ${236 + bend * 120} ${260 - bend * 90} ${tx} ${ty}`);
      const pt = (u) => { const x = (1 - u) ** 3 * 230 + 3 * (1 - u) ** 2 * u * 230 + 3 * (1 - u) * u * u * (236 + bend * 120) + u ** 3 * tx; const y = (1 - u) ** 3 * 400 + 3 * (1 - u) ** 2 * u * (330 - bend * 30) + 3 * (1 - u) * u * u * (260 - bend * 90) + u ** 3 * ty; return [x, y]; };
      [['#h1', .55], ['#h2', .78], ['#h3', 1]].forEach(([id, u]) => { const [x, y] = pt(u); const n = P[1].q(id); n.setAttribute('cx', x); n.setAttribute('cy', y); n.setAttribute('transform', `rotate(${-bend * 28} ${x} ${y})`); });
    }
    // 3 · muchas posibilidades: the bulb swings, the hammer winds up and breaks the wall
    if (t > FLIP[1] - .2 && t < FLIP[2] + FD) {
      const imp = T.tirarlo;
      P[2].q('#bombilla').setAttribute('transform', `rotate(${6 * Math.sin(t * 2.6) + (t > imp ? 14 * Math.exp(-2 * (t - imp)) * Math.sin((t - imp) * 9) : 0)} 430 0)`);
      // hammer pivot outside the right edge, swings from raised to the wall
      const up = E.out(seg(t, T.todas3 - .3, T.todas3 + .5)), down = E.in(seg(t, imp - .22, imp));
      const ang = -10 + up * -38 + down * 48 + (t > imp ? 3 * Math.exp(-8 * (t - imp)) * Math.sin((t - imp) * 40) : 0);
      const tx = 1080 - up * 60 + down * 40;
      P[2].q('#maza').setAttribute('transform', `translate(${tx} 230) rotate(${ang} 0 0) translate(-420 0) translate(0 0)`);
      P[2].q('#maza').setAttribute('transform', `translate(${tx} 230) rotate(${ang}) translate(-430 0)`);
      P[2].q('#hueco').setAttribute('opacity', t > imp ? 1 : 0);
      const dt = Math.max(0, t - imp);
      this.cas.forEach(c => { const x = c.x0 + c.vx * dt, y = c.y0 + c.vy * dt + 900 * dt * dt; c.n.setAttribute('x', x); c.n.setAttribute('y', Math.min(y, 470)); c.n.setAttribute('transform', `rotate(${c.r * dt} ${x} ${y})`); c.n.setAttribute('opacity', t > imp ? 1 : 0); });
    }
    // 4 · bien comunicado: the train runs under the living room, everything shakes
    if (t > FLIP[2] - .2 && t < FLIP[3] + FD) {
      const tr = seg(t, T.metro - .2, T.salon + 1.0);
      P[3].q('#tren').setAttribute('transform', `translate(${-1500 + tr * 2500} 0)`);
      const sh = inout(t, T.metro + .1, T.salon + .6, .3, .5);
      const w = Math.sin(t * 41), w2 = Math.sin(t * 33 + 1);
      P[3].q('#vaso1').setAttribute('transform', `translate(${sh * 4 * w} ${-sh * 3 * Math.abs(w2)})`);
      P[3].q('#vaso2').setAttribute('transform', `translate(${sh * 4 * w2} ${-sh * 3 * Math.abs(w)})`);
      P[3].q('#cuadro4').setAttribute('transform', `rotate(${sh * 6 * Math.sin(t * 9) + sh * 5} 155 60)`);
      P[3].q('#pantalla').setAttribute('transform', `rotate(${sh * 9 * Math.sin(t * 7)} 760 110)`);
      P[3].q('#salon').setAttribute('transform', `translate(0 ${sh * 2.5 * w})`);
      P[3].q('#temblor').setAttribute('opacity', sh * (.6 + .4 * Math.sin(t * 30)));
    }
    // 5 · zona con mucha vida: neon flickers, sound rises, the clock runs, the pillow presses down
    if (t > FLIP[3] - .2 && t < FLIP[4] + FD) {
      const fl = (s, f) => (Math.sin(t * f + s) > -.6 ? 1 : .25);
      P[4].q('#n1').setAttribute('opacity', fl(0, 13)); P[4].q('#n2').setAttribute('opacity', fl(2, 9)); P[4].q('#n3').setAttribute('opacity', fl(4, 17));
      const mins = 3 * 60 + 47 + Math.floor(E.io(seg(t, FLIP[3] + .4, T.dormir + .5)) * 132);
      P[4].q('#reloj').textContent = String(Math.floor(mins / 60)).padStart(2, '0') + ':' + String(mins % 60).padStart(2, '0');
      this.ondas.forEach((n, i) => {
        const ph = ((t * .9 + i / 3) % 1); const cx = 144 + (i % 3) * 286; const y = 280 - ph * 150; const rr = 30 + ph * 60;
        n.setAttribute('d', `M ${cx - rr} ${y} Q ${cx} ${y - rr * .45} ${cx + rr} ${y}`);
        n.setAttribute('stroke', ['#ff4fa3', '#4fe3ff', '#c6ff4f'][i % 3]); n.setAttribute('opacity', (1 - ph) * .9);
      });
      const bounce = Math.abs(Math.sin(t * 8)) * 4;
      P[4].q('#camav').setAttribute('transform', `translate(0 ${-bounce})`);
      const press = E.back(seg(t, T.dormir - .1, T.dormir + .35));
      P[4].q('#almohada').setAttribute('transform', `translate(148 126) scale(${1 + press * .25} ${1 - press * .35}) translate(-148 -126)`);
    }
  }
});

// ---------------------------------------------------------------- the agency web (last page of the book)
const HEAD = 'Trato personalizado.';
function Web(p) {
  p.innerHTML = `<div class="barra"><i></i><i></i><i></i><b></b></div>
    <div class="nav"><div class="logo">INMO</div><div class="menu txt">Comprar · Alquilar · Vender · Contacto</div></div>
    <div class="hero"><div class="edif"></div><div class="velo"></div>
      <div class="h1 txt"><span class="tx"></span><span class="caret"></span></div>
      <div class="sub txt">Tu casa es nuestra prioridad.</div><div class="btn txt">Contactar</div></div>
    <div class="fichas">${[0, 1, 2].map(() => '<div class="ficha"><div class="ft"></div><div class="fl"></div><div class="fl2"></div></div>').join('')}</div>`;
  const ed = p.querySelector('.edif'); const g = rng(3);
  for (let i = 0; i < 7; i++) { const h = 200 + g() * 230, w = 90 + g() * 70; const b = css(el('div', 'bloque', ed), { left: i * 128 - 20 + 'px', height: h + 'px', width: w + 'px', background: ['#c98f6e', '#e2c39a', '#9fb1c4', '#d7a27c', '#b8c7a6', '#e8d4b0', '#a7a3c0'][i] });
    for (let k = 0; k < 10; k++) css(el('i', 'ventanita', b), { left: 14 + (k % 3) * (w - 30) / 3 + 'px', top: 20 + Math.floor(k / 3) * 52 + 'px' }); }
  const tx = p.querySelector('.h1 .tx'), caret = p.querySelector('.caret'), h1 = p.querySelector('.h1');
  return {
    p, ed, update(t) {
      let n = HEAD.length;
      if (t > T.no) n = Math.round(HEAD.length * (1 - E.io2(seg(t, T.no + .05, T.poner + .2))));
      tx.textContent = HEAD.slice(0, n);
      const empty = n === 0;
      caret.style.opacity = (t > T.no ? (Math.floor(t * 2.6) % 2 ? 0 : 1) : 0);
      h1.classList.toggle('vacio', empty);
      const hl = inout(t, T.trato - .05, T.no - .1, .25, .2);
      h1.style.setProperty('--hl', hl);
    }
  };
}

// ---------------------------------------------------------------- nine identical webs, a random pick, then ours
Reel.scene({
  name: 'mosaico', z: 20,
  build(r) {
    const m = this.m = el('div', 'mosaico', r);
    this.c = [];
    for (let i = 0; i < 9; i++) {
      const c = el('div', 'carta', m); c.style.left = (i % 3) * 312 + 'px'; c.style.top = Math.floor(i / 3) * 286 + 'px';
      c.innerHTML = `<div class="cb"></div><div class="ch"><div class="ced"></div><div class="ct txt">Trato<br>personalizado.</div></div><div class="cf"></div><div class="cf2"></div>`;
      const n = el('div', 'nuestra', c, `<div class="nb"></div><div class="nk txt">NUEVO</div><div class="nt txt">¿Vendes tu piso<br>en Chamberí?</div><div class="nm"></div><div class="nbtn txt">Te lo valoramos</div>`);
      this.c.push({ c, n });
    }
    this.marco = el('div', 'marco', m);
    this.cursor = el('div', 'cursor', m, '<svg viewBox="0 0 40 56" width="54" height="76"><path d="M4 2 L4 46 L16 35 L24 54 L32 50 L24 32 L38 32 Z" fill="#fff" stroke="#04051C" stroke-width="3" stroke-linejoin="round"/></svg>');
    // the pick: a random-looking sequence that lands on card 7
    this.seq = [4, 0, 8, 2, 6, 1, 5, 3, 7];
  },
  update(t, r) {
    const on = t > T.grid; r.style.display = on ? 'block' : 'none'; if (!on) return;
    const PICK = 7;
    this.c.forEach((q, i) => {
      const d = Math.abs((i % 3) - 1) + Math.abs(Math.floor(i / 3) - 1);
      const k = i === 4 ? E.io(seg(t, T.grid, T.grid + .55)) : E.expo(seg(t, T.grid + .2 + d * .12, T.grid + .75 + d * .12));
      const drift = Math.sin(t * .8 + i) * 4;
      q.c.style.opacity = i === 4 ? (k > .7 ? 1 : 0) : k;
      q.c.style.transform = `translate(${(1 - k) * ((i % 3) - 1) * 120}px,${(1 - k) * (Math.floor(i / 3) - 1) * 110 + drift}px) scale(${.6 + .4 * k})`;
      // after the pick, all grey except ours
      const g = E.io(seg(t, T.nuestra, T.nuestra + .4));
      q.c.style.filter = i === PICK ? '' : `grayscale(${g}) brightness(${1 - g * .35})`;
      const nk = i === PICK ? E.io(seg(t, T.nuestra, T.nuestra + .5)) : 0;
      q.n.style.opacity = nk; if (i === PICK) q.c.querySelector('.ct').style.opacity = 1 - seg(nk, 0, .3); q.n.style.transform = `rotateY(${(1 - nk) * 90}deg)`;
      if (i === PICK) q.c.style.transform += ` scale(${1 + .08 * nk + .015 * nk * Math.sin(t * 3)})`;
      q.c.style.zIndex = i === PICK ? 5 : 1;
    });
    // roulette: fast at first, slower at the end, lands with the voice on «azar»
    const a = T.elige - .15, b = T.azar + .35;
    let cur = -1;
    if (t > a) { const u = E.out(seg(t, a, b)); cur = this.seq[Math.min(8, Math.floor(u * 8.999))]; }
    const show = t > a;
    this.marco.style.display = show ? 'block' : 'none';
    if (show) {
      const done = t > b;
      const x = (cur % 3) * 312, y = Math.floor(cur / 3) * 286;
      this.marco.style.transform = `translate(${x}px,${y}px) scale(${done ? 1 + .04 * Math.sin(Math.PI * seg(t, b, b + .3)) : 1})`;
      this.marco.style.opacity = 1 - E.io(seg(t, T.nuestra + .2, T.nuestra + .6));
    }
    // the pointer drifts in and hovers, it does not choose: the pick is random
    const ck = E.out(seg(t, T.mismo - .2, T.elige + .2));
    this.cursor.style.opacity = ck * (1 - E.io(seg(t, T.nuestra, T.nuestra + .4)));
    this.cursor.style.transform = `translate(${1000 - ck * 560 + Math.sin(t * 2.2) * 30}px,${900 - ck * 420 + Math.cos(t * 1.7) * 26}px)`;
    // behind the call to action the mosaic keeps moving slowly
    const up = E.io(seg(t, T.cta - .4, T.cta + 3.5));
    this.m.style.transform = `translateY(${-up * 40 + Math.sin(t * .7) * 6}px)`;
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

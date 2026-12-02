// =====================================================================
//  15 · No seguro
//  Mundo: puerta de cristal de un local de noche, muy de cerca: lluvia en el cristal,
//  farola ámbar reflejada, tirador de latón con una cadena y un candado abierto.
//  Hilo: una barra de dirección inventada (nunca la de un navegador real) arriba.
//  Pieza protagonista: candado de latón que se cierra con un clic (Piezas.Candado).
// =====================================================================

const A = {
  no: W(1, 'No').start, es: W(1, 'Es').start,
  lo: W(2, 'Lo').start, nav: W(2, 'navegador').start, cert: W(2, 'certificado').start,
  candado: W(2, 'candado').start, izq: W(2, 'izquierda').start, l2end: L(2).end,
  pero: W(3, 'Pero').start, nombre: W(3, 'quien').start, tel: W(3, 'teléfono').start, form: W(3, 'formulario').start,
  ahora: W(3, 'ahora').start, duda: W(3, 'duda').start, l3end: L(3).end,
  mira: W(4, 'Mira').start, movil: W(4, 'móvil').start, bien: W(4, 'bien').start,
  cert2: W(4, 'certificado').start, desde: W(4, 'desde', 1).start, dia: W(4, 'día').start,
  aviso: W(4, 'aviso').start, desap: W(4, 'desaparece').start, l4end: L(4).end,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- music and sound marks ----------
Reel.section(0, A.lo - 0.3, 'tension');
Reel.section(A.lo - 0.3, A.mira - 0.4, 'pulso');
Reel.section(A.mira - 0.4, CTA.end + 0.35, 'claro');
Reel.hit(A.no, 'thud', 0.9);
Reel.hit(A.es - 0.15, 'whoosh_rev');
Reel.hit(A.cert, 'knock'); Reel.hit(A.candado, 'tick'); Reel.hit(A.izq, 'tick');
Reel.hit(A.pero - 0.35, 'whoosh');
[0, 1, 2, 3, 4].forEach(i => Reel.hit(A.tel + 0.12 + i * 0.16, 'tick', 0.5));
Reel.hit(A.ahora, 'thud', 0.8);
Reel.hit(A.mira - 0.3, 'whoosh');
Reel.hit(A.cert2, 'click', 1.2); Reel.hit(A.cert2 + 0.02, 'hit', 0.7);
Reel.hit(A.desde, 'whoosh_rev');
Reel.hit(A.aviso, 'pluck');
Reel.hit(A.cta - 0.3, 'rise');

// ---------- camera over the door (all in base coordinates, transform-origin 0 0) ----------
// lock body centre in base coords ~ (718, 1236)
const CAM = [
  [-9, 1.8, -752, -1240],          // macro of the open lock
  [A.es - 0.1, 1.15, -206, -360],  // pull back: the door and the lock
  [A.mira - 0.2, 1.3, -663, -545], // the lock moves left, the phone comes in on the right
];
function cam(t) {
  let s = CAM[0][1], x = CAM[0][2], y = CAM[0][3];
  for (let i = 1; i < CAM.length; i++) {
    const k = E.io(seg(t, CAM[i][0], CAM[i][0] + 1.1));
    s = lerp(s, CAM[i][1], k); x = lerp(x, CAM[i][2], k); y = lerp(y, CAM[i][3], k);
  }
  return { s, x, y };
}
const LOCK = { x: 718, y: 900 };   // pivot (top of the chain, round the handle)

let door, camEl, street, lock, drops = [];
Reel.scene({
  name: 'puerta', z: 1,
  build(root) {
    door = el('div', 'door', root);
    // the street reflected in the glass (behind, slower parallax)
    street = el('div', 'street', door);
    el('div', 'sky', street); el('div', 'farola', street); el('div', 'farolaPost', street);
    el('div', 'sign', street); el('div', 'wetroad', street);
    const r = rng(15);
    for (let i = 0; i < 22; i++) {
      const b = el('i', 'bk', street); const s = 40 + r() * 140;
      css(b, { left: r() * 1300 - 100 + 'px', top: 300 + r() * 1500 + 'px', width: s + 'px', height: s + 'px',
        background: `radial-gradient(circle,rgba(${r() < .55 ? '255,186,90' : '120,160,255'},${.12 + r() * .22}),transparent 70%)` });
    }
    // the glass plane: frame, handle, drops, the lock (moves with the camera)
    camEl = el('div', 'cam', door);
    el('div', 'glassTint', camEl);
    el('div', 'frameV', camEl); el('div', 'frameV2', camEl); el('div', 'rail', camEl); el('div', 'kick', camEl);
    el('div', 'streak s1', camEl); el('div', 'streak s2', camEl);
    const hd = el('div', 'handle', camEl); el('div', 'mount m1', camEl); el('div', 'mount m2', camEl);
    for (let i = 0; i < 110; i++) {
      const d = el('i', 'drop', camEl); const s = 5 + Math.pow(r(), 2.2) * 22;
      css(d, { left: r() * 1500 - 200 + 'px', top: r() * 2400 - 200 + 'px', width: s + 'px', height: s * (1 + r() * .35) + 'px' });
      drops.push({ d, v: r() < .12 ? 30 + r() * 60 : 0, y0: 0 });
    }
    lock = Piezas.Candado(camEl, { x: LOCK.x, y: LOCK.y - 8, w: 230, cadena: 110 });
    el('div', 'loop', camEl);   // chain loop round the handle (drawn over the first link)
  },
  update(t) {
    const c = cam(t);
    camEl.style.transform = `translate(${c.x}px,${c.y}px) scale(${c.s})`;
    street.style.transform = `translate(${c.x * 0.35 + Math.sin(t * .2) * 10}px,${c.y * 0.3}px) scale(${1 + (c.s - 1) * 0.3})`;
    // depth of field: the door goes soft while the browser talks and during the form
    const soft = inout(t, A.lo - 0.1, A.candado - 0.25, .5, .5) * 1 + inout(t, A.pero - 0.5, A.mira - 0.3, .5, .6) * 1;
    const sharpen = inout(t, A.candado - 0.25, A.l2end + 0.3, .4, .5);
    const b = clamp(soft) * 7 * (1 - sharpen * 0.85);
    camEl.style.filter = b > 0.2 ? `blur(${b}px) brightness(${1 - clamp(soft) * 0.3})` : '';
    street.style.filter = `blur(${10 + b * 0.6}px)`;
    // a few drops run down the glass
    drops.forEach(p => { if (p.v) p.d.style.transform = `translateY(${(t * p.v) % 600}px)`; });
    // the lock swings; it closes on the second "certificado"
    lock.update(t, { swing: 9, damp: 0.28, close: A.cert2, lift: 56, turn: 38, kicks: [[-1.2, 9], [A.cert2, 4]] });
    const g = seg(t, A.cert2, A.cert2 + 0.4);
    lock.el.style.filter = g > 0 ? `drop-shadow(16px 24px 22px rgba(0,0,0,.6)) drop-shadow(0 0 ${8 + 22 * g}px rgba(156,200,255,${0.55 * g}))` : '';
  }
});

// ---------- the address bar (the thread of the whole video) ----------
const BAR = { x: 80, y: 470, w: 920, h: 112 };
const WARN_SVG = '<svg width="40" height="36" viewBox="0 0 40 36"><path d="M20 3 L38 33 H2 Z" fill="none" stroke="#FFB547" stroke-width="3.5" stroke-linejoin="round"/><rect x="18.2" y="13" width="3.6" height="10" rx="1.5" fill="#FFB547"/><circle cx="20" cy="27.5" r="2.2" fill="#FFB547"/></svg>';
let bar, slot, slotLock, warn, sep, url1, sLet, url2, tag1, httpP, gap, certLab, guide, lupa;
Reel.scene({
  name: 'barra', z: 40,
  build(root) {
    bar = el('div', 'bar', root); css(bar, { left: BAR.x + 'px', top: BAR.y + 'px', width: BAR.w + 'px', height: BAR.h + 'px' });
    slot = el('div', 'slot', bar); slotLock = el('div', 'slotLock', slot, Piezas.Candado.mini('#04051C', 44));
    warn = el('div', 'warn', bar); el('div', 'wi', warn, WARN_SVG); el('div', 'wt txt', warn, 'No seguro');
    sep = el('div', 'sep', bar);
    url1 = el('div', 'url txt', bar); url1.innerHTML = 'http<span class="s">s</span>://tunegocio.es'; sLet = url1.querySelector('.s');
    url2 = el('div', 'url url2 txt', bar, 'amperizaserviciosinmobiliarios.com');
    // under the bar: who writes the warning, and the missing "s"
    tag1 = el('div', 'tag glass txt', root, 'AVISO DEL PROPIO NAVEGADOR');
    httpP = el('div', 'httpP glass', root);
    certLab = el('div', 'lab txt', httpP, 'SIN CERTIFICADO DE SEGURIDAD');
    const big = el('div', 'big txt', httpP); big.dataset.text = 'http://';
    big.innerHTML = '<span>http</span><span class="gap"></span><span>://</span>'; gap = big.querySelector('.gap');
    // dashed guide from the empty slot to the brass lock
    guide = el('div', 'guide', root);
    guide.innerHTML = '<svg width="1080" height="1920"><path d="M136 590 C 150 770, 430 720, 620 824" fill="none" stroke="#9CC8FF" stroke-width="4" stroke-dasharray="14 12" stroke-linecap="round"/><circle cx="620" cy="824" r="10" fill="#9CC8FF"/></svg>';
    // magnifier lines from the big bar to the phone's tiny bar
    lupa = el('div', 'lupa', root);
    lupa.innerHTML = '<svg width="1080" height="1920"><path d="M100 582 L586 712 M980 582 L934 712" stroke="rgba(156,200,255,.55)" stroke-width="2.5" stroke-dasharray="6 8"/></svg>';
  },
  update(t) {
    // bar: present from the first frame, a slow breath
    const pulse = Math.exp(-Math.max(0, t - A.ahora) * 2.2) * (t > A.ahora ? 1 : 0);
    const brW = 0.5 + 0.5 * Math.sin(t * 4);
    warn.querySelector('.wt').style.textShadow = `0 0 ${18 + 20 * pulse + 6 * brW}px rgba(255,181,71,${0.35 + 0.5 * pulse})`;
    bar.style.transform = `translateY(${Math.sin(t * .7) * 3}px) scale(${1 + 0.04 * pulse})`;
    // the slot asks for its lock (on "candado ... izquierda")
    const ask = inout(t, A.candado - 0.1, A.l2end + 0.6, .3, .5);
    slot.style.boxShadow = `0 0 0 ${3 + 5 * ask * (0.6 + 0.4 * Math.sin(t * 9))}px rgba(255,181,71,${0.25 + 0.6 * ask})`;
    // the small lock lands in the slot after the flight
    const land = clamp(E.back(seg(t, A.desde + 0.62, A.desde + 0.95)));
    slotLock.style.opacity = seg(t, A.desde + 0.6, A.desde + 0.7);
    slotLock.style.transform = `scale(${land})`;
    slot.style.background = t > A.desde + 0.62 ? '#9CC8FF' : 'rgba(255,181,71,.06)';
    slot.style.borderColor = t > A.desde + 0.62 ? '#9CC8FF' : 'rgba(255,181,71,.7)';
    // the "s" arrives with the click
    const sk = E.expo(seg(t, A.cert2 + 0.05, A.cert2 + 0.45));
    sLet.style.maxWidth = sk * 24 + 'px'; sLet.style.color = sk > 0 ? '#9CC8FF' : '';
    // the warning folds away; the url slides left and becomes the real site
    const wk = E.io(seg(t, A.aviso - 0.05, A.aviso + 0.5));
    warn.style.opacity = 1 - wk; warn.style.transform = `scaleX(${1 - wk})`;
    sep.style.opacity = 1 - wk;
    const sw = E.io(seg(t, A.aviso + 0.35, A.aviso + 0.75));
    url1.style.left = lerp(444, 112, wk) + 'px'; url1.style.opacity = 1 - sw;
    url2.style.opacity = sw; url2.style.transform = `translateY(${(1 - sw) * 20}px)`;
    // under the bar
    const k1 = inout(t, A.lo, A.cert - 0.25, .45, .3);
    tag1.style.opacity = k1; tag1.style.transform = `translateY(${(1 - E.expo(seg(t, A.lo, A.lo + .5))) * -30}px)`;
    const hk = E.expo(seg(t, A.cert - 0.2, A.cert + 0.35)), ho = E.io(seg(t, A.candado + 0.15, A.candado + 0.5));
    httpP.style.opacity = hk * (1 - ho);
    httpP.style.transform = `translateY(${(1 - hk) * 50 + ho * 40}px) scale(${0.95 + 0.05 * hk})`;
    gap.style.opacity = Math.floor(t * 2.4) % 2 ? 0.25 : 1;
    const gk = E.io(seg(t, A.candado + 0.3, A.izq + 0.3)), go = 1 - E.io(seg(t, A.pero - 0.7, A.pero - 0.3));
    guide.style.clipPath = `inset(0 ${100 - gk * 100}% 0 0)`; guide.style.opacity = go;
    lupa.style.opacity = E.io(seg(t, A.movil - 0.1, A.movil + 0.4)) * (1 - E.io(seg(t, A.cta - 0.6, A.cta - 0.2)));
  }
});

// ---------- the form: someone was about to leave a phone number ----------
const DIG = ['6', '1', '2', ' ', '4', '8', '3'];
let form, telV, caret, finger, sendB;
Reel.scene({
  name: 'formulario', z: 30,
  build(root) {
    form = el('div', 'form', root);
    el('div', 'ft txt', form, 'Pide presupuesto');
    el('div', 'fl l1 txt', form, 'NOMBRE'); const f1 = el('div', 'fi i1', form); el('div', 'fv txt', f1, 'Laura');
    el('div', 'fl l2 txt', form, 'TELÉFONO'); const f2 = el('div', 'fi i2', form); telV = el('div', 'fv txt', f2, '');
    caret = el('i', 'caret', f2);
    sendB = el('div', 'send txt', form, 'Enviar');
    finger = el('div', 'finger', form);
  },
  update(t) {
    const k = E.expo(seg(t, A.pero - 0.4, A.pero + 0.3)), out = E.in2(seg(t, A.l3end + 0.25, A.l3end + 0.7));
    form.style.opacity = k * (1 - out);
    form.style.transform = `translateY(${(1 - k) * 320 + out * 260}px) rotate(${(1 - k) * 2}deg)`;
    // digits typed one by one, then deleted when the doubt arrives
    const typed = Math.floor(clamp((t - A.tel) / 0.16, 0, DIG.length));
    const del = Math.floor(clamp((t - (A.ahora + 0.15)) / 0.1, 0, DIG.length));
    const n = Math.max(0, typed - del);
    telV.textContent = DIG.slice(0, n).join('');
    caret.style.left = 30 + telV.offsetWidth + 4 + 'px';
    caret.style.opacity = Math.floor(t * 2.5) % 2 ? 0.15 : 1;
    // the finger comes to "Enviar", stays, and pulls back without pressing
    const fi = E.expo(seg(t, A.form - 0.1, A.form + 0.5)), fo = E.io(seg(t, A.duda, A.duda + 0.5));
    finger.style.opacity = fi * (1 - fo) * 0.95;
    finger.style.transform = `translate(${(1 - fi) * 160 + fo * 120}px,${(1 - fi) * 140 + fo * 160 + Math.sin(t * 3) * 4}px)`;
    sendB.style.filter = t > A.duda ? `saturate(${1 - 0.7 * seg(t, A.duda, A.duda + 0.4)}) brightness(${1 - 0.25 * seg(t, A.duda, A.duda + 0.4)})` : '';
  }
});

// ---------- the phone: check it today; the generic site, then a real one ----------
const PH = { x: 560, y: 640, w: 400 };
let phone, mala, mbar, mWarn, mUrl, mUrl2, mLock;
Reel.scene({
  name: 'movil', z: 35,
  build(root) {
    phone = Piezas.Movil(root, { x: PH.x, y: PH.y, w: PH.w, web: 'amperiza' });
    phone.img.style.top = '112px';
    mala = el('div', 'mala', phone.screen);
    mala.innerHTML = '<div class="mh txt">Tu Negocio</div><div class="mi"></div><div class="ml" style="top:520px;width:300px"></div><div class="ml" style="top:556px;width:250px"></div><div class="ml" style="top:592px;width:280px"></div><div class="mb txt">Pide presupuesto</div>';
    mbar = el('div', 'mbar', phone.screen);
    mLock = el('div', 'mlock', mbar, Piezas.Candado.mini('#0A22F1', 22));
    mWarn = el('div', 'mwarn txt', mbar, '⚠ No seguro');
    mUrl = el('div', 'murl txt', mbar, 'tunegocio.es');
    mUrl2 = el('div', 'murl txt', mbar, 'amperizaservicios…');
  },
  update(t) {
    const k = E.expo(seg(t, A.mira - 0.25, A.mira + 0.55)), out = E.in2(seg(t, A.cta - 0.6, A.cta - 0.1));
    phone.el.style.opacity = k * (1 - out);
    phone.el.style.transform = `translateY(${(1 - k) * 700 + out * 60}px) rotate(${(1 - k) * 5 + Math.sin(t * .6) * 0.6}deg)`;
    // the tiny bar follows the big one
    const lk = seg(t, A.desde + 0.62, A.desde + 0.75);
    mLock.style.opacity = lk; mWarn.style.opacity = 1 - E.io(seg(t, A.aviso, A.aviso + 0.4));
    const sw = E.io(seg(t, A.aviso + 0.35, A.aviso + 0.75));
    mUrl.style.left = lerp(148, 44, E.io(seg(t, A.aviso, A.aviso + 0.4))) + 'px';
    mUrl.style.opacity = 1 - sw; mUrl2.style.opacity = sw; mUrl2.style.left = '44px';
    // the generic page is wiped away from the top and the real site shows
    const wipe = E.io(seg(t, A.aviso + 0.25, A.desap + 0.45));
    mala.style.clipPath = `inset(${wipe * 100}% 0 0 0)`;
    phone.img.style.transform = `translateY(${-mv(t, A.desap + 0.5, 2.2, 0, 120, E.io)}px)`;
  }
});

// ---------- the small lock that flies from the brass lock to the bar ----------
let fly;
Reel.scene({
  name: 'vuelo', z: 45,
  build(root) { fly = el('div', 'fly', root, Piezas.Candado.mini('#9CC8FF', 200)); },
  update(t) {
    const p = E.io(seg(t, A.desde, A.desde + 0.65));
    const on = t > A.desde - 0.05 && t < A.desde + 0.68;
    fly.style.display = on ? 'block' : 'none'; if (!on) return;
    const x0 = 270, y0 = 1020, x1 = 136, y1 = 526, cx = 90, cy = 780;
    const x = (1 - p) * (1 - p) * x0 + 2 * (1 - p) * p * cx + p * p * x1;
    const y = (1 - p) * (1 - p) * y0 + 2 * (1 - p) * p * cy + p * p * y1;
    const s = lerp(1.1, 0.22, p);
    fly.style.transform = `translate(${x - 100}px,${y - 100}px) scale(${s})`;
    fly.style.opacity = Math.min(seg(t, A.desde - 0.05, A.desde + 0.1), 1 - seg(t, A.desde + 0.6, A.desde + 0.68));
  }
});

// ---------- a flash of light on the click ----------
let flash;
Reel.scene({
  name: 'destello', z: 44,
  build(root) { flash = el('div', 'flash', root); },
  update(t) {
    const f = Math.exp(-Math.max(0, t - A.cert2) * 5) * (t >= A.cert2 ? 1 : 0);
    flash.style.opacity = f * 0.9;
    flash.style.transform = `scale(${0.6 + 0.6 * (1 - f)})`;
  }
});

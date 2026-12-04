// =====================================================================
//  17 · Gris claro
//  Mundo: consulta de óptica de barrio por la mañana (luz blanca de ventana,
//  mostrador de madera, gafas de cerca) y, en la pantalla partida, la calle al sol.
//  Pieza protagonista: optotipo (tabla de letras) que pierde el contraste y se
//  convierte en la web gris; contador de contraste con el mínimo recomendado (4,5:1).
//  La web «gris» es inventada (Fisioterapia Lumen no existe). Web real: Amperiza.
// =====================================================================

const A = {
  sesenta: W(1, 'sesenta').start, gris: W(1, 'gris').start, web1: W(1, 'web').start,
  morph: L(1).end + 0.05,
  fina: W(2, 'fina').start, grisc: W(2, 'gris').start, peq: W(2, 'pequeña').start,
  eleg: W(2, 'elegante').start, orden: W(2, 'ordenador').start, dis: W(2, 'diseñó').start,
  pero: L(3).start, movil: W(3, 'móvil').start, sol: W(3, 'sol').start, gafas: W(3, 'gafas').start,
  dist: W(3, 'distingue').start, tel: W(3, 'teléfono').start,
  sol0: L(4).start, ellos: W(4, 'ellos').start, letra: W(4, 'letra').start, grande: W(4, 'grande').start,
  contraste: W(4, 'contraste').start, fuerte: W(4, 'fuerte').start, botones: W(4, 'botones').start,
  pulsan: W(4, 'pulsan').start, apuntar: W(4, 'apuntar').start,
  back: L(4).end - 0.35,
  cta: CTA.start,
};
Object.entries(A).forEach(([k, v]) => Reel.anchor(k, v));

// ---------- music and sound marks ----------
Reel.section(0, A.morph, 'tension');
Reel.section(A.morph, A.pero - 0.2, 'calma');
Reel.section(A.pero - 0.2, A.sol0 - 0.3, 'pulso');
Reel.section(A.sol0 - 0.3, CTA.end + 0.35, 'claro');
Reel.hit(0.05, 'knock', 0.6);
Reel.hit(A.gris, 'thud', 0.8);
Reel.hit(A.morph + 0.1, 'whoosh');
[A.fina, A.grisc, A.peq].forEach(t => Reel.hit(t, 'tick'));
Reel.hit(A.pero, 'hit');
Reel.hit(A.sol, 'whoosh_rev', 0.7);
Reel.hit(A.gafas, 'knock');
Reel.hit(A.tel, 'thud', 0.8);
Reel.hit(A.sol0, 'whoosh');
Reel.hit(A.grande, 'tick'); Reel.hit(A.contraste, 'tick');
Reel.hit(A.botones, 'pluck');
Reel.hit(A.pulsan + 0.1, 'click');
Reel.hit(A.cta - 0.4, 'rise');

// divider of the split screen: x position in px (1080 = no split, 0 = right side fills)
const DIV = t => t < A.pero ? 1080 : t < A.sol0 ? mv(t, A.pero, 0.55, 1080, 540) : mv(t, A.sol0, 0.6, 540, 0, E.io);
const hx = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
const mix = (a, b, k) => { const p = hx(a), q = hx(b); return `rgb(${p.map((v, i) => Math.round(lerp(v, q[i], clamp(k)))).join(',')})`; };

// ---------- 1. the optician's room ----------
let room, glassesFg;
Reel.scene({
  name: 'consulta', z: 1,
  build(root) {
    room = el('div', 'room', root);
    el('div', 'wall', room); el('div', 'win', room); el('div', 'winbar', room); el('div', 'beam', room);
    const sh = el('div', 'shelf', room);
    const r = rng(17);
    for (let row = 0; row < 4; row++) {
      el('div', 'plank', sh).style.top = 120 + row * 210 + 'px';
      for (let i = 0; i < 3; i++) {
        const g = el('div', 'frm', sh); css(g, { left: 18 + i * 96 + r() * 10 + 'px', top: 70 + row * 210 + 'px', opacity: .55 + r() * .4 });
        el('i', '', g); el('i', '', g); el('b', '', g);
      }
    }
    el('div', 'lbglow', room);
    el('div', 'counter', room); el('div', 'counterTop', room);
    const pl = el('div', 'plant', room); for (let i = 0; i < 7; i++) { const l = el('i', '', pl); l.style.transform = `rotate(${-50 + i * 17}deg)`; }
    glassesFg = el('div', 'gfg', root);
    glassesFg.innerHTML = `<svg width="560" height="260" viewBox="0 0 560 260">
      <defs><linearGradient id="tort" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5a3216"/><stop offset=".45" stop-color="#2a160a"/><stop offset=".7" stop-color="#7a4a22"/><stop offset="1" stop-color="#1c0e06"/></linearGradient>
      <radialGradient id="lens" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="rgba(255,255,255,.35)"/><stop offset=".5" stop-color="rgba(180,200,230,.08)"/><stop offset="1" stop-color="rgba(120,140,180,.18)"/></radialGradient></defs>
      <path d="M20 70 L-40 40" stroke="url(#tort)" stroke-width="14" stroke-linecap="round"/>
      <ellipse cx="140" cy="130" rx="118" ry="96" fill="url(#lens)" stroke="url(#tort)" stroke-width="20"/>
      <ellipse cx="410" cy="130" rx="118" ry="96" fill="url(#lens)" stroke="url(#tort)" stroke-width="20"/>
      <path d="M252 104 Q275 80 298 104" fill="none" stroke="url(#tort)" stroke-width="14"/>
      <path d="M520 70 L600 30" stroke="url(#tort)" stroke-width="14" stroke-linecap="round"/></svg>`;
  },
  update(t) {
    const push = 0.05 * E.io(seg(t, A.eleg - 0.3, A.pero));
    room.style.transform = `translate(${Math.sin(t * .21) * 10}px,${Math.cos(t * .16) * 7}px) scale(${1.03 + push})`;
    const gk = 1 - E.io(seg(t, A.morph, A.morph + 0.8));
    glassesFg.style.opacity = 0.35 + 0.65 * gk;
    glassesFg.style.transform = `translate(${-30 * (1 - gk) + Math.sin(t * .3) * 6}px,${120 * (1 - gk)}px) rotate(-8deg) scale(${1.15 - 0.2 * (1 - gk)})`;
    glassesFg.style.filter = `blur(${lerp(7, 3, 1 - gk)}px)`;
  }
});

// ---------- 2. the eye chart that becomes the grey website in a laptop ----------
const ROWS = [['E'], ['F', 'P'], ['T', 'O', 'Z'], ['L', 'P', 'E', 'D'], ['P', 'E', 'C', 'F', 'D'], ['E', 'D', 'F', 'C', 'Z', 'P'], ['F', 'E', 'L', 'O', 'P', 'Z', 'D'], ['D', 'E', 'F', 'P', 'O', 'T', 'E', 'C']];
const SIZES = [160, 112, 86, 68, 54, 44, 36, 30];
const ACU = ['0,1', '0,2', '0,3', '0,4', '0,5', '0,6', '0,8', '1,0'];
const R0 = { x: 230, y: 450, w: 620, h: 840 };      // light box on the wall
const R1 = { x: 138, y: 618, w: 804, h: 468 };      // laptop screen
let grp, lb, chart, rows = [], gweb, real, lid, base, callouts = [], cursor, lines;
Reel.scene({
  name: 'tabla', z: 10,
  build(root) {
    grp = el('div', 'grp', root);
    lid = el('div', 'lid', grp); css(lid, { left: R1.x - 18 + 'px', top: R1.y - 18 + 'px', width: R1.w + 36 + 'px', height: R1.h + 36 + 'px' });
    el('div', 'cam', lid);
    base = el('div', 'lbase', grp); css(base, { left: R1.x - 70 + 'px', top: R1.y + R1.h + 18 + 'px', width: R1.w + 140 + 'px' });
    lb = el('div', 'lb', grp);
    chart = el('div', 'chart', lb);
    let y = 40;
    ROWS.forEach((r, i) => {
      const row = el('div', 'crow txt', chart, r.join(' ')); css(row, { top: y + 'px', fontSize: SIZES[i] + 'px', lineHeight: SIZES[i] + 'px', letterSpacing: SIZES[i] * 0.42 + 'px' });
      const ac = el('div', 'acu', chart, ACU[i]); css(ac, { top: y + SIZES[i] / 2 - 10 + 'px' });
      rows.push({ row, ac }); y += SIZES[i] + 16;
    });
    const duo = el('div', 'duo', chart); el('i', 'r', duo); el('i', 'g', duo);
    // the grey website (invented), desktop layout drawn at 1200 x 700
    gweb = el('div', 'gweb', lb);
    gweb.innerHTML = `<div class="nav"><span class="brand">fisioterapia lumen</span><span class="nv">Inicio&nbsp;&nbsp;&nbsp;&nbsp;Servicios&nbsp;&nbsp;&nbsp;&nbsp;Equipo&nbsp;&nbsp;&nbsp;&nbsp;Contacto</span></div>
      <div class="h1">Cuidamos de<br>tu bienestar</div>
      <div class="p">Fisioterapia, readaptación y ejercicio terapéutico<br>en el centro. Primera visita con valoración completa.</div>
      <div class="btn">Pide cita</div><div class="tel">Tel. 910 000 000</div>
      <div class="pic"><i></i><b></b></div>
      <div class="f1"></div><div class="f2"></div><div class="f3"></div>`;
    real = el('img', 'real', lb); real.src = ASSET('webs/escritorio/amperiza.jpg');
    // callouts while the voice names the faults
    lines = el('div', 'clines', grp, '<svg width="1080" height="1920"><path id="cl0"/><path id="cl1"/><path id="cl2"/></svg>');
    [['LETRA FINA', '· PESO 200', 70, 462], ['GRIS CLARO', '· 1,9 : 1', 70, 540], ['PEQUEÑA', '· 14 PX', 560, 1150]].forEach(([a, b, x, yy]) => {
      const c = el('div', 'call glass txt', grp, `<b>${a}</b> ${b}`); css(c, { left: x + 'px', top: yy + 'px' }); callouts.push(c);
    });
    cursor = el('div', 'cursor', grp, '<svg width="40" height="56" viewBox="0 0 40 56"><path d="M3 3 L3 44 L13 34 L20 52 L27 49 L20 31 L35 31 Z" fill="#fff" stroke="#04051C" stroke-width="3" stroke-linejoin="round"/></svg>');
    this.tag = el('div', 'tagReal glass txt', root, 'WEB DE SABERIUM · AMPERIZA');
  },
  update(t) {
    // chart: close and slightly zoomed at frame 0, rows fade from row 3 down
    const hookZ = 1.16 - 0.16 * E.io(seg(t, 0, A.morph));
    rows.forEach((q, i) => {
      let k = i < 2 ? 0.25 * E.io(seg(t, A.gris - 0.2, A.web1 + 0.3)) : clamp(seg(t, -1.6 + 0.42 * i, 0.4 + 0.42 * i));
      q.row.style.color = mix('#0d0e14', '#e3e6ea', k * 0.97);
      q.row.style.filter = `blur(${(i > 3 ? 0.6 : 0) * k}px)`;
    });
    // morph: light box -> laptop screen
    const m = E.io(seg(t, A.morph, A.morph + 1.0));
    const R = { x: lerp(R0.x, R1.x, m), y: lerp(R0.y, R1.y, m), w: lerp(R0.w, R1.w, m), h: lerp(R0.h, R1.h, m) };
    css(lb, { left: R.x + 'px', top: R.y + 'px', width: R.w + 'px', height: R.h + 'px', borderRadius: lerp(10, 8, m) + 'px' });
    chart.style.opacity = 1 - E.io(seg(t, A.morph, A.morph + 0.45));
    chart.style.transform = `scale(${hookZ})`;
    const wk = E.io(seg(t, A.morph + 0.1, A.morph + 0.6));
    gweb.style.opacity = wk;
    gweb.style.transform = `scale(${R.w / 1200})`;
    const bz = E.expo(seg(t, A.morph + 0.5, A.morph + 1.1));
    lid.style.opacity = bz; base.style.opacity = bz;
    lb.classList.toggle('screen', m > 0.6);
    // group camera: push in on "elegante", to the left half on "Pero", back on the wrap-up
    const sp = E.expo(seg(t, A.pero, A.pero + 0.6));
    const bk = E.io(seg(t, A.back, A.back + 0.7));
    const push = 0.05 * E.io(seg(t, A.eleg - 0.3, A.pero));
    const sc = lerp(lerp(1 + push, 0.56, sp), 0.5, bk);
    const cx = lerp(540, lerp(270, 300, bk), Math.max(sp, bk)), cy = lerp(852, lerp(800, 760, bk), Math.max(sp, bk));
    grp.style.transformOrigin = '540px 852px';
    grp.style.transform = `translate(${cx - 540}px,${cy - 852}px) scale(${sc})`;
    // the real Saberium site appears in the laptop at the end
    const rk = E.io(seg(t, A.back + 0.2, A.back + 0.6));
    real.style.opacity = rk; gweb.style.visibility = rk > 0.99 ? 'hidden' : 'visible';
    this.tag.style.opacity = E.expo(seg(t, A.back + 0.5, A.back + 0.9));
    // callouts
    [A.fina, A.grisc, A.peq].forEach((t0, i) => {
      const k = E.expo(seg(t, t0 - 0.05, t0 + 0.4)) * (1 - E.io(seg(t, A.dis - 0.1, A.dis + 0.3)));
      callouts[i].style.opacity = k; callouts[i].style.transform = `translateX(${(1 - k) * (i < 2 ? -40 : 40)}px)`;
      const p = lines.querySelector('#cl' + i);
      const tg = [[R1.x + 70, R1.y + 150], [R1.x + 70, R1.y + 230], [R1.x + 330, R1.y + 412]][i];
      const src = [[330, 498], [330, 576], [610, 1150]][i];
      p.setAttribute('d', `M${src[0]} ${src[1]} L${tg[0]} ${tg[1]}`);
      p.style.opacity = k; p.style.strokeDasharray = 600; p.style.strokeDashoffset = 600 * (1 - k);
    });
    // the designer's cursor admires the page
    const ck = inout(t, A.eleg - 0.2, A.pero - 0.4, 0.4, 0.3);
    cursor.style.opacity = ck;
    const cxp = lerp(lerp(820, R1.x + 250, E.expo(seg(t, A.eleg - 0.2, A.eleg + 0.6))), R1.x + 120, E.io(seg(t, A.dis - 0.2, A.dis + 0.5)));
    const cyp = lerp(lerp(1000, R1.y + 175, E.expo(seg(t, A.eleg - 0.2, A.eleg + 0.6))), R1.y + 332, E.io(seg(t, A.dis - 0.2, A.dis + 0.5)));
    cursor.style.transform = `translate(${cxp}px,${cyp}px)`;
  }
});

// ---------- 3. contrast meter (frosted glass) ----------
let meter, mval, msub, mbar;
Reel.scene({
  name: 'contraste', z: 30,
  build(root) {
    meter = el('div', 'meter glass', root);
    el('div', 'lab txt', meter, 'CONTRASTE');
    mval = el('div', 'mval txt', meter, '21,0 : 1');
    msub = el('div', 'msub txt', meter, 'MÍNIMO RECOMENDADO 4,5 : 1');
    const b = el('div', 'mtrack', meter); el('i', 'mmin', b); mbar = el('i', 'mfill', b);
  },
  update(t) {
    // 21 -> 1,9 on the hook; 1,9 -> 17,8 on "contraste fuerte"
    let v = lerp(21, 1.9, E.out(seg(t, 0.5, A.web1 + 0.2)));
    v = lerp(v, 17.8, E.out5(seg(t, A.contraste, A.contraste + 0.8)));
    mval.textContent = fmt(v, 1) + ' : 1';
    mval.style.color = v < 4.5 ? '#c9ccd6' : '#fff';
    mbar.style.width = clamp(v / 21) * 100 + '%';
    mbar.style.background = v < 4.5 ? '#8a90a8' : '#9CC8FF';
    msub.style.opacity = E.expo(seg(t, A.grisc, A.grisc + 0.4)) * (v < 4.5 ? 1 : 0.7);
    const on = (1 - E.io(seg(t, A.pero - 0.4, A.pero))) + E.expo(seg(t, A.contraste - 0.35, A.contraste + 0.1)) * (1 - E.io(seg(t, A.back, A.back + 0.4)));
    meter.style.opacity = clamp(on);
    meter.style.transform = `translateY(${t > A.pero ? (1 - E.expo(seg(t, A.contraste - 0.35, A.contraste + 0.2))) * -30 : 0}px)`;
  }
});

// ---------- 4. hook line on screen ----------
let hook;
Reel.scene({
  name: 'gancho', z: 31,
  build(root) { hook = el('div', 'hook glass txt', root, '¿Tus clientes leen tu <em>gris</em>?'); },
  update(t) {
    const k = E.expo(seg(t, 0, 0.25)) * (1 - E.io(seg(t, A.morph - 0.1, A.morph + 0.3)));
    hook.style.opacity = k;
    hook.querySelector('em').style.color = mix('#9CC8FF', '#5b6070', seg(t, A.gris, A.web1 + 0.3));
  }
});

// ---------- 5. split screen: the street in the sun, with the customer's phone ----------
let sun, divider, phone, pweb, glare, telBox, labs = [], ripple;
const PW = 460;
Reel.scene({
  name: 'calle', z: 40,
  build(root) {
    sun = el('div', 'sun', root);
    el('div', 'sky', sun); el('div', 'bld b1', sun); el('div', 'bld b2', sun); el('div', 'bld b3', sun);
    el('div', 'awn', sun); el('div', 'pave', sun); el('div', 'sunball', sun);
    [[870, 620, 90], [700, 900, 50], [560, 1180, 130]].forEach(([x, y, s]) => css(el('i', 'flare', sun), { left: x + 'px', top: y + 'px', width: s + 'px', height: s + 'px' }));
    const ph = el('div', 'phwrap', root);
    phone = Piezas.Movil(ph, { x: 540 - PW / 2, y: 420, w: PW });
    phone.img.style.display = 'none';
    pweb = el('div', 'pweb', phone.screen);
    pweb.innerHTML = `<div class="st">10:42</div><div class="bar"><span class="pb">fisioterapia lumen</span><span class="hb"><i></i><i></i><i></i></span></div>
      <div class="hero"><i></i><b></b></div>
      <div class="col"><div class="h1">Cuidamos de tu bienestar</div>
      <div class="p">Fisioterapia y readaptación en el centro de la ciudad.</div>
      <div class="b1"><span class="tl">Tel. 910 000 000</span><span class="cl">Llamar · 910 000 000</span></div>
      <div class="b2">Pide cita</div></div>`;
    telBox = el('div', 'telbox', phone.screen, '<span>¿TELÉFONO?</span>');
    ripple = el('div', 'ripple', phone.screen);
    glare = el('div', 'glare', phone.screen);
    this.ph = ph;
    divider = el('div', 'divider', root, '<b>‹&nbsp;&nbsp;›</b>');
    [['EN SU ESTUDIO', 270], ['EN LA CALLE, AL SOL', 810]].forEach(([s, x]) => { const d = el('div', 'plab glass txt', root, s); d.style.left = x + 'px'; labs.push(d); });
  },
  update(t) {
    const D = DIV(t);
    const clip = `inset(0 0 0 ${D}px)`;
    sun.style.clipPath = clip; this.ph.style.clipPath = D > 0 ? clip : 'none';
    const sk = E.io(seg(t, A.back, A.back + 0.6));
    sun.style.opacity = 1 - sk;
    sun.style.transform = `translate(${Math.sin(t * .25) * 8}px,${Math.cos(t * .2) * 6}px)`;
    sun.style.display = D >= 1080 ? 'none' : 'block'; this.ph.style.display = D >= 1080 ? 'none' : 'block';
    // phone: right half during the split, centre on the solution, to the right on the wrap-up
    const s1 = E.expo(seg(t, A.sol0, A.sol0 + 0.7));
    const cx = lerp(lerp(810, 540, s1), 790, sk), cy = lerp(lerp(840, 860, s1), 820, sk), sc = lerp(lerp(0.78, 0.92, s1), 0.66, sk);
    const tilt = (1 - s1) * -3 + Math.sin(t * 1.1) * 0.6;
    phone.el.style.transform = `translate(${cx - 540}px,${cy - 899}px) scale(${sc}) rotate(${tilt}deg)`;
    // the page on the phone: grey -> large, strong contrast, buttons
    const kS = E.io(seg(t, A.letra - 0.05, A.grande + 0.3));
    const kC = E.io(seg(t, A.contraste - 0.05, A.fuerte + 0.2));
    const kB = E.expo(seg(t, A.botones - 0.05, A.botones + 0.45));
    const q = s => pweb.querySelector(s);
    css(q('.h1'), { fontSize: lerp(30, 50, kS) + 'px', lineHeight: lerp(38, 58, kS) + 'px', fontWeight: kS > .5 ? 700 : 200, fontFamily: kS > .5 ? 'Poppins' : 'Inter', color: mix('#bdbdbd', '#14162B', kC), letterSpacing: kS > .5 ? '-1px' : '0' });
    css(q('.p'), { fontSize: lerp(15, 25, kS) + 'px', lineHeight: lerp(24, 36, kS) + 'px', fontWeight: kS > .5 ? 500 : 300, color: mix('#c8c8c8', '#23263a', kC), marginTop: lerp(14, 20, kS) + 'px' });
    css(q('.pb'), { fontSize: lerp(20, 27, kS) + 'px', fontWeight: kS > .5 ? 700 : 200, fontFamily: kS > .5 ? 'Poppins' : 'Inter', color: mix('#c4c4c4', '#14162B', kC) });
    q('.st').style.color = mix('#b8b8b8', '#14162B', kC);
    [...q('.hb').children].forEach(i => { i.style.background = mix('#cfcfcf', '#14162B', kC); i.style.height = lerp(2, 4, kS) + 'px'; });
    const b1 = q('.b1'), b2 = q('.b2');
    css(b1, { height: lerp(30, 100, kB) + 'px', marginTop: lerp(16, 26, kS) + 'px', borderRadius: lerp(0, 24, kB) + 'px', background: `rgba(10,34,241,${kB})`, boxShadow: `0 ${14 * kB}px ${30 * kB}px rgba(10,34,241,${.4 * kB})` });
    css(q('.tl'), { opacity: 1 - kB, fontSize: lerp(14, 24, kS) + 'px', color: mix('#c8c8c8', '#23263a', kC) });
    css(q('.cl'), { opacity: kB });
    css(b2, { height: lerp(34, 100, kB) + 'px', width: lerp(110, 372, kB) + 'px', marginTop: lerp(12, 18, kB) + 'px', borderRadius: lerp(2, 24, kB) + 'px', fontSize: lerp(13, 30, kB) + 'px', lineHeight: lerp(32, 94, kB) + 'px', fontWeight: kB > .5 ? 700 : 300, fontFamily: kB > .5 ? 'Poppins' : 'Inter', color: mix('#c4c4c4', '#0A22F1', kB), borderWidth: lerp(1, 3, kB) + 'px', borderColor: mix('#d6d6d6', '#0A22F1', kB) });
    // the press on "pulsan"
    const pr = seg(t, A.pulsan, A.pulsan + 0.6);
    b1.style.transform = `scale(${1 - 0.04 * Math.sin(Math.PI * clamp(pr * 2))})`;
    css(ripple, { opacity: pr > 0 && pr < 1 ? 0.7 * (1 - pr) : 0, transform: `scale(${0.2 + 2.2 * E.out(pr)})` });
    // sun glare and the missing reading glasses
    const gl = 0.66 * E.io(seg(t, A.sol - 0.1, A.sol + 0.5)) * lerp(1, 0.55, E.io(seg(t, A.sol0, A.ellos + 0.3)));
    glare.style.opacity = gl;
    const bl = 2.6 * E.io(seg(t, A.gafas, A.gafas + 0.5)) * (1 - E.io(seg(t, A.sol0, A.ellos + 0.2)));
    pweb.style.filter = `blur(${bl}px)`;
    // "ni tu teléfono": a dashed box looks for it
    const tk = inout(t, A.tel - 0.1, A.sol0 - 0.2, 0.3, 0.3);
    const shake = t > A.tel ? Math.sin((t - A.tel) * 34) * 6 * (1 - seg(t, A.tel, A.tel + 0.5)) : 0;
    const b1t = 360 + b1.offsetTop; telBox.style.top = b1t - 17 + 'px'; ripple.style.top = b1t + lerp(15, 50, kB) - 70 + 'px';
    telBox.style.opacity = tk; telBox.style.transform = `translateX(${shake}px)`;
    // divider and labels
    css(divider, { left: D - 4 + 'px', display: D > 0 && D < 1080 ? 'block' : 'none' });
    labs.forEach((l, i) => {
      const k = E.expo(seg(t, A.movil - 0.2 + i * 0.15, A.movil + 0.3 + i * 0.15)) * (1 - E.io(seg(t, A.sol0 - 0.2, A.sol0 + 0.2)));
      l.style.opacity = k; l.style.transform = `translateX(-50%) translateY(${(1 - k) * 20}px)`;
    });
  }
});

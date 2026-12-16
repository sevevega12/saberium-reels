// =====================================================================
//  20 · Bono regalo
//  La imagen entera es una escena 3D (3d/escena.py, Blender): work/fr/NNNN.jpg.
//  Aquí solo se coloca, se oscurece detrás del texto y se deja el regalo a la vista en el cierre.
// =====================================================================
const BORRADOR = window.PLACA_BORRADOR;                 // 3d/borrador.sh: fotogramas de 3 en 3
const C0 = Math.ceil((CTA.start + .45) * 30 / 6) * 6, FN = Math.floor(DUR * 30);
let placa;
Reel.config({ ctaTop: 810, grain: true });
Reel.scene({
  name: 'local', z: 1,
  build(root) {
    placa = Piezas.Placa(root, BORRADOR ? { dir: 'frb', pasos: [[0, 814, 3]] } : { dir: 'fr', pasos: [[0, C0, 1], [C0, FN + 6, 6]] });
  },
  update(t) {
    placa.el.style.transform = `scale(${1 + .035 * E.io2(seg(t, C0 / 30 - .2, DUR + 1))})`;   // acercamiento lento mientras la cámara 3D está quieta
    $('#capScrim').style.opacity = 1 - E.io(seg(t, CTA.start - .5, CTA.start + .2));        // el regalo del cierre queda limpio
    return placa.update(t);
  }
});

// cuando el móvil entra o cae por detrás del subtítulo, un velo evita el blanco sobre blanco
Reel.scene({
  name: 'velo', z: 88,
  build(root) { this.v = css(el('div', '', root), { left: 0, top: '1060px', width: '1080px', height: '860px', background: 'linear-gradient(180deg,rgba(4,5,28,0),rgba(4,5,28,.30) 16%,rgba(4,5,28,.74) 36%,rgba(4,5,28,.78) 60%,rgba(4,5,28,.45))' }); },
  update(t) {
    const p = (a, b) => inout(t, a, b, .12, .22, E.io2), f = W(3, 'acaba').start, m2 = L(4).start - .45, g = W(4, 'y').start;
    this.v.style.opacity = Math.max(.82 * inout(t, L(1).end - .35, W(2, 'ciudad').end - .1, .7, .3, E.io2),   // escaparate: la arista dorada del mostrador queda detrás del texto
      p(f - .06, f + .34), p(m2 + .25, m2 + .50), p(g - .22, g + .34));
  }
});

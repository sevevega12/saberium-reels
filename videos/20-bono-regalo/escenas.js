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

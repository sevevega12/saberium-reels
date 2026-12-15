// Animación determinista: el capturador llama a window.frame(t) con t en segundos y a window.scrollToY(px).
const E = {
  out: x => 1 - Math.pow(1 - Math.min(Math.max(x, 0), 1), 3),
  inout: x => { x = Math.min(Math.max(x, 0), 1); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2 },
  clamp: x => Math.min(Math.max(x, 0), 1),
};
const lerp = (a, b, k) => a + (b - a) * k;
// aparición de un elemento: sube y se hace visible entre t0 y t0+d
function rise(el, t, t0, d = .6, dy = 28) {
  const k = E.out((t - t0) / d);
  el.style.opacity = k; el.style.transform = `translateY(${(1 - k) * dy}px)`;
}
window.scrollToY = y => { document.getElementById('page').style.transform = `translateY(${-y}px)`; };

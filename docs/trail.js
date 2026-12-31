// A thin line and dots that follow the mouse and fade out; the tip grows over anything clickable. Light theme only, and
// nothing runs while the mouse is still. Touch and reduced motion get none.
(function () {
  const LIFE = 520, MAX = 18, TARGET = 'a[href], button:not(:disabled), summary';
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', 'trail');
  svg.setAttribute('aria-hidden', 'true');
  svg.setAttribute('preserveAspectRatio', 'none');
  svg.innerHTML = `<path/><g>${'<circle/>'.repeat(MAX)}</g><circle class="tip"/>`;
  document.body.append(svg);
  const line = svg.querySelector('path'), dots = [...svg.querySelectorAll('g circle')], tip = svg.querySelector('.tip');
  let points = [], frame = 0;  // newest first

  function draw() {
    const now = performance.now();
    points = points.filter(p => now - p.t < LIFE);
    line.setAttribute('d', points.length > 1 ? 'M' + points.map(p => `${p.x} ${p.y}`).join('L') : '');
    dots.forEach((dot, i) => {
      const p = points[i + 1], k = 1 - (i + 1) / MAX;
      dot.style.opacity = p ? .7 * k : 0;
      if (!p) return;
      dot.setAttribute('cx', p.x); dot.setAttribute('cy', p.y); dot.setAttribute('r', Math.max(.6, 2.6 * k));
    });
    frame = points.length ? requestAnimationFrame(draw) : 0;
  }

  addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse' || still.matches || document.documentElement.dataset.theme !== 'light') return;
    if (!frame) {  // draw in mouse coordinates, whatever the page zoom (html{zoom})
      const r = svg.getBoundingClientRect();
      svg.setAttribute('viewBox', `0 0 ${r.width} ${r.height}`);
    }
    points = [{ x: e.clientX, y: e.clientY, t: performance.now() }, ...points].slice(0, MAX);
    tip.setAttribute('cx', e.clientX); tip.setAttribute('cy', e.clientY);
    tip.classList.add('on');
    tip.classList.toggle('over', !!e.target.closest?.(TARGET));
    frame ||= requestAnimationFrame(draw);
  }, { passive: true });
  document.documentElement.addEventListener('pointerleave', () => tip.classList.remove('on'));
})();

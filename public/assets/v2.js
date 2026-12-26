(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const root = document.documentElement, moving = () => root.dataset.motion === 'on', clamp = v => Math.min(1, Math.max(0, v));
  root.classList.add('has-js');
  // menus
  const bar = $('.bar');
  if (bar) {
    const gs = $$('.mg > button', bar), wide = matchMedia('(min-width:1081px)'), m = $('.bar__m', bar);
    const only = b => gs.forEach(x => x.setAttribute('aria-expanded', x === b && x.getAttribute('aria-expanded') !== 'true'));
    gs.forEach(b => b.addEventListener('click', () => only(b)));
    const open = v => { bar.classList.toggle('open', v); m.setAttribute('aria-expanded', v); m.textContent = v ? m.dataset.close : m.dataset.open; document.body.style.overflow = v ? 'hidden' : ''; };
    m.addEventListener('click', () => open(!bar.classList.contains('open')));
    document.addEventListener('click', e => { if (wide.matches && !e.target.closest('.mg')) only(null); });
    document.addEventListener('keydown', e => { if (e.key !== 'Escape') return; const b = gs.find(x => x.getAttribute('aria-expanded') === 'true'); only(null); if (b) b.focus(); if (bar.classList.contains('open')) { open(false); m.focus(); } });
    wide.addEventListener('change', () => { only(null); open(false); });
  }
  // sections: mark the one being read, and let its leaf pop once
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -18% 0px' });
  $$('.sec.band,.stripes').forEach(s => io.observe(s));
  const toc = $('.toc > div');
  if (toc) {
    const as = $$('a', toc), ss = as.map(a => document.getElementById(a.hash.slice(1))); let cur = -1;
    const mark = () => { let i = -1; ss.forEach((s, n) => { if (s.getBoundingClientRect().top < innerHeight * .4) i = n; }); if (i === cur) return; cur = i; as.forEach((a, n) => a.classList.toggle('on', n === i)); const a = as[i]; if (a) toc.scrollTo({ left: a.offsetLeft - toc.clientWidth / 2 + a.offsetWidth / 2, behavior: moving() ? 'smooth' : 'auto' }); };
    addEventListener('scroll', mark, { passive: true }); mark();
  }
  // home: drawings that follow the scroll
  const chs = $$('.ch'); if (!chs.length) return;
  const pin = $('.pinned'), lg = $('.lg'), kin = $('.kin'); let tick = 0;
  const draw = () => {
    tick = 0;
    if (pin) {
      const r = pin.parentNode.getBoundingClientRect(), p = moving() ? clamp(-(r.top - 66) / (r.height - innerHeight)) : 1, set = (k, v) => lg.style.setProperty(k, v.toFixed(3));
      set('--r', clamp(p / .25)); set('--d', clamp((p - .28) / .14)); set('--t', clamp((p - .5) / .22)); set('--w', clamp((p - .68) / .2)); pin.dataset.s = p < .27 ? 0 : p < .6 ? 1 : 2;
    }
    if (kin) { const r = kin.getBoundingClientRect(); if (r.top < innerHeight && r.bottom > 0) kin.style.setProperty('--x', moving() ? ((innerHeight - r.top) / (innerHeight + r.height) * 24 - 12).toFixed(2) : 0); }
    guide();
  };
  const ask = () => { tick ||= requestAnimationFrame(draw); };
  // Dr. Mint's faces
  const mt = $('.mt');
  if (mt) {
    const im = $('.mt__f img', mt);
    $('.mt__b', mt).addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; $$('button', b.parentNode).forEach(x => x.setAttribute('aria-pressed', x === b)); im.dataset.mo = b.dataset.f; im.src = comnt.face(b.dataset.f); $('.mt__d', mt).textContent = b.dataset.t; if (moving()) im.animate([{ transform: 'none' }, { transform: 'translateY(-26px) scale(.98,1.03)' }, { transform: 'none' }], { duration: 380, easing: 'ease-out' }); });
    mt.addEventListener('pointermove', e => { if (!moving() || e.pointerType === 'touch') return; const r = im.getBoundingClientRect(); im.style.rotate = Math.max(-7, Math.min(7, (e.clientX - r.left - r.width / 2) / 90)) + 'deg'; });
    $$('.mt__b button', mt).forEach(b => b.setAttribute('aria-pressed', b.dataset.f === 'laugh'));
  }
  $$('.stripes .sw').forEach(b => b.addEventListener('click', e => { if (!e.target.closest('[data-copy]')) comnt.put(b.dataset.hex); }));
  // the tour: Dr. Mint walks you from one chapter to the next
  const gd = $('.gd'), gp = $('[data-gp]', gd), gn = $('[data-gn]', gd), next = gn.textContent, stops = chs.filter(c => c.dataset.say); let on = false, at = -2;
  const where = () => { let i = -1; stops.forEach((c, n) => { if (c.getBoundingClientRect().top < innerHeight * .5) i = n; }); return i; };
  const guide = () => {
    if (!on) return; const i = Math.max(0, where()); if (i === at) return; at = i; const c = stops[i];
    $('p', gd).textContent = c.dataset.say; gd.classList.toggle('solo', c.classList.contains('solo'));
    const f = $('.gd__f', gd); f.dataset.mo = c.dataset.mood; f.src = comnt.face(c.dataset.mood); $$('.gd__p i', gd).forEach((d, n) => d.classList.toggle('on', n <= i));
    gp.disabled = i === 0; gn.textContent = i === stops.length - 1 ? gn.dataset.end : next;
  };
  const go = i => { const c = stops[i]; if (!c) return; const y = c.getBoundingClientRect().top + scrollY - ($('.bar').offsetHeight - 2) + (c.classList.contains('ch--logo') && moving() ? (c.offsetHeight - innerHeight) * 0 : 0); scrollTo({ top: y, behavior: moving() ? 'smooth' : 'auto' }); };
  const stop = () => { on = false; gd.hidden = true; document.body.classList.remove('has-guide'); };
  let play = 0;
  const step = d => { // the logo is a small film: play it to the end before moving on
    cancelAnimationFrame(play); const i = Math.max(0, where()), c = stops[i];
    if (d > 0 && i === stops.length - 1) return stop();
    if (d > 0 && moving() && c.classList.contains('ch--logo')) { const r = c.getBoundingClientRect(), end = scrollY + r.bottom - innerHeight; if (end - scrollY > 60) return film(end); }
    go(i + d);
  };
  const film = end => { const s = scrollY, t0 = performance.now(), T = Math.max(900, (end - s) / innerHeight * 1700); const f = t => { const k = clamp((t - t0) / T); scrollTo({ top: s + (end - s) * k, behavior: 'instant' }); if (k < 1) play = requestAnimationFrame(f); }; play = requestAnimationFrame(f); };
  ['wheel', 'touchstart'].forEach(e => addEventListener(e, () => cancelAnimationFrame(play), { passive: true }));
  $('[data-guide]').addEventListener('click', () => { on = true; at = -2; gd.hidden = false; document.body.classList.add('has-guide'); guide(); go(0); gn.focus({ preventScroll: true }); if (moving()) setTimeout(() => { if (on && where() === 0) step(1); }, 1300); });
  gp.addEventListener('click', () => { cancelAnimationFrame(play); go(Math.max(0, where()) - 1); }); gn.addEventListener('click', () => step(1)); $('[data-gx]', gd).addEventListener('click', stop);
  document.addEventListener('keydown', e => { if (!on || e.target.matches('input,textarea')) return; if (e.key === 'Escape') stop(); const f = root.dir === 'rtl' ? 'ArrowLeft' : 'ArrowRight', b = root.dir === 'rtl' ? 'ArrowRight' : 'ArrowLeft'; if (e.target.closest('.seg')) return; if (e.key === f) step(1); if (e.key === b) go(Math.max(0, where()) - 1); });
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); document.addEventListener('motionchange', () => { at = -2; draw(); }); draw();
})();

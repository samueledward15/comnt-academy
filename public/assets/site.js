(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const toast = $('.toast'); let timer;
  const say = m => { toast.textContent = m; toast.classList.add('on'); clearTimeout(timer); timer = setTimeout(() => toast.classList.remove('on'), 1600); };
  const put = async (text) => { try { await navigator.clipboard.writeText(text); say(toast.dataset.ok); } catch { say(toast.dataset.no); } };
  // copy a value, or the source of an SVG file
  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-copy],[data-copysvg]'); if (!b) return;
    if (b.dataset.copy) return put(b.dataset.copy);
    try { put(await (await fetch(b.dataset.copysvg)).text()); } catch { say(toast.dataset.no); }
  });
  // mobile menu
  const m = $('.menu'), side = $('.side');
  const open = v => { side.classList.toggle('open', v); m.setAttribute('aria-expanded', v); m.textContent = v ? m.dataset.close : m.dataset.open; document.body.style.overflow = v ? 'hidden' : ''; };
  m.addEventListener('click', () => open(!side.classList.contains('open')));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && side.classList.contains('open')) { open(false); m.focus(); } });
  matchMedia('(min-width:961px)').addEventListener('change', () => open(false));
  // age switch: one poster, three levels
  $$('[data-ages]').forEach(g => g.addEventListener('change', e => { $('#' + g.dataset.ages).dataset.age = e.target.value; }));
  // ground picker: shows the right logo file for the ground
  const gp = $('[data-grounds]');
  if (gp) gp.addEventListener('change', e => {
    const o = e.target, s = $('#ground');
    s.className = 'stage on-' + o.value; $('img', s).src = '/assets/logo/comnt-' + $('[data-word]').dataset.word + '-' + o.dataset.v + '.svg';
    $('#gfile').textContent = 'comnt-' + $('[data-word]').dataset.word + '-' + o.dataset.v; $('#gwhy').textContent = o.dataset.why;
  });
  // logo animation replay
  const r = $('[data-replay]');
  if (r) r.addEventListener('click', () => $$('.anim').forEach(i => { i.src = i.src.split('?')[0] + '?' + Date.now(); }));
  // type tester
  const t = $('.tester');
  if (t) { const out = $('.tester__out p', t);
    $('input[type=text]', t).addEventListener('input', e => { out.textContent = e.target.value || e.target.placeholder; });
    $('.seg', t).addEventListener('change', e => { out.style.font = e.target.dataset.font; }); }
})();

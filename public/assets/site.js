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
  // motion: the reader's choice beats the device setting
  const root = document.documentElement, osOff = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const moving = () => root.dataset.motion === 'on';
  const dir = () => moving() ? (osOff ? 'live' : 'face') : 'still';
  const faceSrc = n => `/assets/mint/${dir()}/${n}.svg`;
  const logoSrc = n => `/assets/logo/${moving() ? 'live/' : 'still/'}${n}.svg`;
  const sync = () => {
    $$('.motion-btn').forEach(b => { b.textContent = moving() ? toast.dataset.soff : toast.dataset.son; });
    $$('img[data-mo]').forEach(i => { const s = faceSrc(i.dataset.mo); if (i.getAttribute('src') !== s) i.src = s; });
    $$('img[data-logo]').forEach(i => { i.src = logoSrc(i.dataset.logo); });
  };
  sync();
  document.addEventListener('click', e => {
    if (!e.target.closest('.motion-btn')) return;
    root.dataset.motion = moving() ? 'off' : 'on';
    try { localStorage.setItem('comnt-motion', root.dataset.motion); } catch { /* private mode: lasts for this page only */ }
    sync(); document.dispatchEvent(new Event('motionchange'));
  });
  // leaves fly out of the point you touched
  const L = 'M6 60C6 34 24 14 53 14c10 8 16 10 24 20 8 4 14 8 20 10-8 4-10 12-14 14-6 8-8 14-8 16-6 6-8 14-9 13-20 6-60 4-60-27z';
  const burst = (x, y, colors = ['#7BB526', '#347403', '#F0F7E1', '#22375C']) => {
    if (!moving()) return;
    for (let i = 0; i < 14; i++) {
      const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), a = Math.PI * 2 * i / 14 + Math.random() * .4, d = 90 + Math.random() * 130;
      s.setAttribute('viewBox', '0 7 102 96'); s.setAttribute('class', 'burst'); s.style.left = x + 'px'; s.style.top = y + 'px';
      s.innerHTML = `<path d="${L}" fill="${colors[i % colors.length]}" stroke="#22375C" stroke-width="5"/>`; document.body.append(s);
      s.animate([{ transform: 'scale(0)' }, { transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d - 40}px) rotate(${Math.random() * 200 - 100}deg) scale(1)`, offset: .45 }, { transform: `translate(${Math.cos(a) * d * 1.15}px,${Math.sin(a) * d + 150}px) rotate(${Math.random() * 400 - 200}deg) scale(.5)`, opacity: 0 }], { duration: 1000 + Math.random() * 400, easing: 'cubic-bezier(.2,.7,.4,1)' }).onfinish = () => s.remove();
    }
  };
  // home: comments type themselves once through, then wait for a tap
  const talk = $('.talk');
  if (talk) {
    const msgs = JSON.parse(talk.dataset.msgs), m = $('.talk__m', talk), f = $('.talk__face', talk); let i = 0, t1, t2;
    msgs.forEach(x => { new Image().src = faceSrc(x[1]); });
    const show = (n, quick) => {
      clearTimeout(t1); clearTimeout(t2); i = n % msgs.length;
      const done = () => { talk.classList.remove('typing'); m.textContent = msgs[i][0]; m.classList.toggle('long', msgs[i][0].length > 17 && i > 0); m.classList.remove('in'); f.dataset.mo = msgs[i][1]; f.src = faceSrc(msgs[i][1]); f.classList.remove('hop'); void m.offsetWidth; m.classList.add('in'); f.classList.add('hop'); };
      if (!moving()) return done();
      talk.classList.add('typing'); t1 = setTimeout(done, quick ? 550 : 1300);
    };
    const auto = () => { if (moving()) t2 = setTimeout(() => { const n = i + 1; show(n); if (n < msgs.length) setTimeout(auto, 1300); }, 3200); };
    auto();
    $('.talk__b').addEventListener('click', e => { const r = e.currentTarget.getBoundingClientRect(); burst(e.clientX || r.left + r.width / 2, e.clientY || r.top + r.height / 2); show(i + 1, true); $('.talk__b').setAttribute('aria-live', 'polite'); });
    talk.addEventListener('pointermove', e => { if (!moving() || e.pointerType === 'touch') return; const r = talk.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .3; f.style.rotate = x * 9 + 'deg'; f.style.translate = x * 16 + 'px 0'; });
    document.addEventListener('motionchange', () => { clearTimeout(t1); clearTimeout(t2); talk.classList.remove('typing'); if (moving()) show(i + 1, true); });
  }
  // Dr. Mint playground
  const play = $('#play');
  if (play) {
    const im = $('.play__s img', play);
    play.addEventListener('click', e => { const b = e.target.closest('[data-face]'); if (!b) return; $$('[data-face]', play).forEach(x => x.setAttribute('aria-pressed', x === b)); im.dataset.mo = b.dataset.face; im.src = faceSrc(b.dataset.face); $('h3', play).textContent = b.dataset.t; $('.play__c p', play).textContent = b.dataset.d; if (moving()) im.animate([{ transform: 'none' }, { transform: 'translateY(-22px) scale(.98,1.03)' }, { transform: 'none' }], { duration: 380, easing: 'ease-out' }); });
    $('[data-mg]', play).addEventListener('change', e => { $('.play__s', play).className = 'play__s on-' + e.target.value; });
  }
  // icon library
  const ics = $('.ics');
  if (ics) {
    const all = $$('button', ics), find = $('.find'); let kind = 'all'; const norm = s => s.toLowerCase().replace(/[أإآ]/g, 'ا').replace(/ة/g, 'ه').replace(/ى/g, 'ي');
    const run = () => { const q = norm(find.value.trim()); let n = 0; all.forEach(b => { const ok = (kind === 'all' || b.dataset.k === kind) && norm(b.dataset.s).includes(q); b.hidden = !ok; n += ok; }); $('.icnone').hidden = n > 0; };
    find.addEventListener('input', run); $('[data-ick]').addEventListener('change', e => { kind = e.target.value; run(); });
    ics.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const s = $('svg', b).cloneNode(true); s.removeAttribute('class'); s.removeAttribute('aria-hidden'); s.setAttribute('xmlns', 'http://www.w3.org/2000/svg'); if (b.dataset.k === 'line') Object.entries({ fill: 'none', stroke: 'currentColor', 'stroke-width': 2.4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }).forEach(([k, v]) => s.setAttribute(k, v)); put(s.outerHTML); });
  }
  // the leaf as a window
  const lens = $('[data-lens]');
  if (lens) lens.addEventListener('change', e => $$('.lens .sc').forEach(g => g.classList.toggle('on', g.dataset.sc === e.target.value)));
  // pattern maker: leaves wrap around the tile edges, so it repeats without a seam
  const mk = $('#maker');
  if (mk) {
    const G = { mint: ['#7BB526', ['#347403', '#F0F7E1', '#22375C']], navy: ['#22375C', ['#7BB526', '#FFFBF3', '#AECBEA']], cream: ['#F3EAD7', ['#7BB526', '#347403', '#22375C']], sky: ['#AECBEA', ['#FFFBF3', '#347403', '#22375C']] };
    let ground = 'mint', seed = 7, svg = ''; const S = 360, out = $('.maker__o', mk);
    const draw = () => {
      let s = seed; const rnd = () => (s = s * 16807 % 2147483647) / 2147483647, n = +$('[name=den]', mk).value, w = +$('[name=siz]', mk).value, pts = [];
      const gap = (a, b) => { const d = v => Math.min(Math.abs(v), S - Math.abs(v)); return Math.hypot(d(a.x - b.x), d(a.y - b.y)); };
      for (let i = 0; i < n; i++) { let best, bd = -1; for (let k = 0; k < 40; k++) { const p = { x: rnd() * S, y: rnd() * S }, d = pts.length ? Math.min(...pts.map(q => gap(p, q))) : 1; if (d > bd) { bd = d; best = p; } } if (pts.length && bd < w * .8) break; best.r = rnd() * 30 - 15; best.c = G[ground][1][i % 3]; best.w = w * (.75 + rnd() * .45); pts.push(best); }
      const one = (p, x, y) => `<g transform="translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${p.r.toFixed(1)}) scale(${(p.w / 92).toFixed(3)}) translate(-51 -55)" fill="${p.c}"><path d="${mk.dataset.leaf}"/><path d="${mk.dataset.tail}"/></g>`;
      const body = pts.map(p => [-S, 0, S].flatMap(dx => [-S, 0, S].map(dy => [p.x + dx, p.y + dy])).filter(([x, y]) => x > -80 && x < S + 80 && y > -80 && y < S + 80).map(([x, y]) => one(p, x, y)).join('')).join('');
      svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${S}" height="${S}" viewBox="0 0 ${S} ${S}"><rect width="${S}" height="${S}" fill="${G[ground][0]}"/>${body}</svg>`;
      out.style.backgroundImage = `url("data:image/svg+xml,${encodeURIComponent(svg)}")`;
    };
    draw(); mk.addEventListener('input', draw); $('[data-pg]', mk).addEventListener('change', e => { ground = e.target.value; draw(); });
    $('[data-mix]', mk).addEventListener('click', () => { seed = 1 + Math.floor(Math.random() * 1e9); draw(); });
    $('[data-save]', mk).addEventListener('click', () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([svg], { type: 'image/svg+xml' })); a.download = 'comnt-pattern.svg'; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000); });
  }
  // motion page: replay one demo
  document.addEventListener('click', e => { const b = e.target.closest('[data-again]'); if (!b) return; if (!moving()) return say(toast.dataset.son); const s = $('.stage', b.closest('.box')), c = s.innerHTML; s.innerHTML = ''; void s.offsetWidth; s.innerHTML = c; });
  // copying a color throws leaves of that color
  document.addEventListener('click', e => { const b = e.target.closest('.sw [data-copy]'); if (b) burst(e.clientX, e.clientY, [b.dataset.copy]); });
  // logo animation replay: a fresh query restarts the file
  const r = $('[data-replay]');
  if (r) r.addEventListener('click', () => $$('.anim').forEach(i => { i.src = logoSrc(i.dataset.logo) + '?' + Date.now(); }));
  // type tester
  const t = $('.tester');
  if (t) { const out = $('.tester__out p', t);
    $('input[type=text]', t).addEventListener('input', e => { out.textContent = e.target.value || e.target.placeholder; });
    $('.seg', t).addEventListener('change', e => { out.style.font = e.target.dataset.font; }); }
})();

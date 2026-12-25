(() => {
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)], root = document.documentElement, rtl = root.dir === 'rtl';
  root.classList.add('js');
  const moving = () => root.dataset.motion === 'on', st = $$('.st'), bar = $('.tf'), line = $('.tf__p'), face = $('.tf__m img'), fwd = $('[data-fwd]'), back = $('[data-back]'), n = st.length;
  const G = { mint: '#7BB526', paper: '#FFFBF3', sky: '#AECBEA', cream: '#F3EAD7', navy: '#22375C', mintcream: '#F0F7E1' };
  const L = 'M6 60C6 34 24 14 53 14c10 8 16 10 24 20 8 4 14 8 20 10-8 4-10 12-14 14-6 8-8 14-8 16-6 6-8 14-9 13-20 6-60 4-60-27z';
  let i = -1, busy = false;
  const c = () => window.comnt; // site.js: faces, leaves, motion
  const mood = (f, text) => { face.dataset.mo = f; face.src = c().face(f); if (text) line.textContent = text; if (moving()) face.animate([{ transform: 'none' }, { transform: 'translateY(-20px) scale(.97,1.04)' }, { transform: 'scale(1.04,.96)' }, { transform: 'none' }], { duration: 460, easing: 'ease-out' }); };
  const show = (k, focus) => {
    i = k; st.forEach((s, j) => s.classList.toggle('on', j === k)); const s = st[k]; s.scrollTop = 0; document.body.className = 'tour on-' + s.dataset.g;
    root.style.setProperty('--p', (k + 1) / n); $('[data-count]').textContent = `${k + 1} / ${n}`; $('.pg').setAttribute('aria-label', `${k + 1} / ${n}`);
    back.hidden = k === 0; bar.classList.toggle('solo', k === 0 || k === n - 1); fwd.textContent = s.dataset.next; mood(s.dataset.face, s.dataset.line); history.replaceState(null, '', k ? '#' + (k + 1) : location.pathname);
    if (focus) $('h1,h2', s).focus({ preventScroll: true });
    if (k === n - 1) setTimeout(() => { if (i === n - 1) c().burst(innerWidth / 2, innerHeight / 2.4); }, 500);
  };
  const go = (k, x = innerWidth / 2, y = innerHeight) => {
    if (busy || k === i) return; if (k >= n) { location.href = 'https://comnt.samueledward.com/'; return; } if (k < 0) return;
    if (!moving()) return show(k, true);
    busy = true; const w = document.createElementNS('http://www.w3.org/2000/svg', 'svg'), z = Math.hypot(innerWidth, innerHeight) * 4.2;
    w.setAttribute('viewBox', '0 7 102 96'); w.setAttribute('class', 'wipe'); w.innerHTML = `<path d="${L}" fill="${G[st[k].dataset.g]}" stroke="#22375C" stroke-width=".7"/>`; w.style.cssText = `width:${z}px;left:${x - z * .42}px;top:${y - z * .46}px;transform-origin:42% 48%`; document.body.append(w);
    const done = () => { show(k, true); w.remove(); busy = false; };
    w.animate([{ transform: 'scale(0) rotate(-40deg)' }, { transform: 'scale(1) rotate(0)' }], { duration: 620, easing: 'cubic-bezier(.55,.05,.4,1)', fill: 'forwards' }).finished.then(done, done);
  };
  const at = e => e.clientX ? [e.clientX, e.clientY] : [innerWidth / 2, innerHeight];
  fwd.addEventListener('click', e => go(i + 1, ...at(e))); back.addEventListener('click', e => go(i - 1, ...at(e)));
  document.addEventListener('keydown', e => { if (e.target.matches('input,textarea') || e.altKey || e.ctrlKey || e.metaKey) return; const f = rtl ? 'ArrowLeft' : 'ArrowRight', b = rtl ? 'ArrowRight' : 'ArrowLeft'; if (e.key === f && i < n - 1) go(i + 1); if (e.key === b) go(i - 1); });
  let sx, sy, skip; addEventListener('touchstart', e => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; skip = e.touches.length > 1 || !!e.target.closest('input,.aps,.tf'); }, { passive: true });
  addEventListener('touchend', e => { if (skip) return; const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy; if (Math.abs(dx) < 70 || Math.abs(dx) < 2 * Math.abs(dy)) return; const k = i + ((dx > 0) === rtl ? 1 : -1); if (k < n) go(k); }, { passive: true });
  $('.tf__m').addEventListener('click', e => { mood(['laugh', 'wink', 'wow', 'starry'][Math.floor(Math.random() * 4)]); c().burst(...at(e)); });
  // 2: three words, one name
  const wd = $('[data-words]'); wd.addEventListener('click', e => {
    const b = e.target.closest('.wd'); if (!b) return; const first = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', 'true');
    if (first && $$('[aria-expanded=false]', wd).length === 0) { const l = $('.words__logo'); l.classList.add('in'); $('img', l).src = c().logo('comnt-logo-animated') + '?' + Date.now(); mood('starry', wd.dataset.done); setTimeout(() => l.scrollIntoView({ block: 'nearest', behavior: moving() ? 'smooth' : 'auto' }), 60); } else if (first) mood('happy');
  });
  // 3: a real projectile: 20 m/s, g = 9.8, 9 units per metre, flag 35.35 m away
  const gm = $('[data-throw]'), ang = $('input', gm), ball = $('.gm__b', gm), dots = $('.gm__t', gm), msg = $('.gm__m', gm), hit = new Set(); let run;
  const V = 20, GR = 9.8, M = 9, X0 = 30, Y0 = 180, flag = 318 / M;
  const aim = () => { $('[data-deg]', gm).textContent = ang.value + '°'; $('.gm__a', gm).setAttribute('transform', `rotate(${-ang.value} 30 180)`); };
  ang.addEventListener('input', aim);
  $('button', gm).addEventListener('click', () => {
    cancelAnimationFrame(run); const a = ang.value * Math.PI / 180, T = 2 * V * Math.sin(a) / GR, R = V * V * Math.sin(2 * a) / GR, p = t => [X0 + V * Math.cos(a) * t * M, Y0 - (V * Math.sin(a) * t - GR * t * t / 2) * M]; dots.innerHTML = '';
    const put = t => { const [x, y] = p(t); ball.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(t * 220).toFixed(0)})`); }, mark = t => { const [x, y] = p(t); dots.insertAdjacentHTML('beforeend', `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.6"/>`); };
    const end = () => { put(T); const d = R - flag; if (Math.abs(d) < 1.2) { hit.add(ang.value); msg.textContent = hit.size > 1 ? gm.dataset.both : gm.dataset.hit; mood(hit.size > 1 ? 'starry' : 'wow'); const r = ball.getBoundingClientRect(); c().burst(r.x, r.y); } else { msg.textContent = d < 0 ? gm.dataset.short : gm.dataset.long; mood('think'); } };
    if (!moving()) { for (let t = .15; t < T; t += .15) mark(t); return end(); }
    const s = performance.now(); let last = 0; const step = now => { const t = Math.min((now - s) / 1000 * 2.2, T); while (last + .15 < t) mark(last += .15); put(t); if (t < T) run = requestAnimationFrame(step); else end(); }; run = requestAnimationFrame(step);
  });
  aim();
  // 5: three sips, three facts
  const kh = $('.kh'), facts = JSON.parse(kh.dataset.facts), sipB = $('.btn', kh), tea = $('.kh__t', kh), out = $('.kh__f', kh), first = [out.textContent, sipB.textContent]; let sips = 0;
  const sip = () => {
    if (sips === facts.length) { sips = 0; tea.style.transform = ''; out.textContent = first[0]; sipB.textContent = first[1]; return mood('tea'); }
    out.textContent = facts[sips++]; tea.style.transform = `translateY(${sips * 45}px)`; sipB.textContent = sips === facts.length ? kh.dataset.fill : kh.dataset.more; mood(['wow', 'laugh', 'starry'][sips - 1]);
    if (moving()) { $('.kh__g', kh).animate([{ transform: 'none' }, { transform: `rotate(${rtl ? -16 : 16}deg)` }, { transform: 'none' }], { duration: 620, easing: 'ease-in-out' }); out.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 420, easing: 'ease-out' }); }
  };
  sipB.addEventListener('click', sip); $('.kh__g', kh).addEventListener('click', sip);
  // 6: the logo dresses for its ground
  const lk = $('[data-look]'); lk.addEventListener('click', e => { const b = e.target.closest('[data-g]'); if (!b) return; $$('[data-g]', lk).forEach(x => x.setAttribute('aria-pressed', x === b)); const s = $('.lk__s', lk), im = $('img', s); s.className = 'lk__s on-' + b.dataset.g; im.src = '/assets/logo/comnt-primary-' + b.dataset.v + '.svg'; $('p', lk).textContent = b.dataset.w; if (moving()) im.animate([{ transform: 'scale(.8)' }, { transform: 'scale(1.06)' }, { transform: 'none' }], { duration: 380, easing: 'ease-out' }); });
  // 7: send the tour on
  const sh = $('[data-share]'); sh.addEventListener('click', async () => { const url = sh.dataset.share; if (navigator.share) { try { await navigator.share({ title: sh.dataset.t, url }); } catch { /* closed the sheet */ } } else c().put(url); });
  const nm = $('.by input'); nm.addEventListener('focus', () => nm.select());
  const start = () => { const k = parseInt(location.hash.slice(1), 10); show(k >= 1 && k <= n ? k - 1 : 0); };
  document.addEventListener('DOMContentLoaded', start); addEventListener('hashchange', start);
})();

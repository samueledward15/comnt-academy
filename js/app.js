// Comnt Academy Hub — tiny hash router, catalog-driven.
// Add a new app = add one item to data/catalog.json. Nothing else.
import { ART, STAGE_ICON, GLASS } from './art.js';
import { SPOT, LEAF, TAIL } from './brand.js';

// Arabic counted noun: 3–10 take the plural, 1–2 and 11+ the singular.
const arCount = (n, one, many) => (n >= 3 && n <= 10 ? many : one);

// ---------- Strings (Arabic default, English toggle) ----------
const T = {
  ar: {
    skip: 'تخطّى للمحتوى', theme: 'الوضع الليلي',
    'nav.home': 'الرئيسية', 'nav.explore': 'استكشف', 'nav.shelf': 'رفّي', 'nav.about': 'عن Comnt',
    'hero.eyebrow': 'كومنت أكاديمي · مجانًا',
    'hero.title': 'اتعلّم <mark>بإيدك</mark><br>مش بعينك بس.',
    'hero.lead': 'دروس ومعامل وألعاب تفاعلية في مكان واحد. شرح بالعامية المصرية، وتجارب تحرّكها بنفسك، وأسئلة زي الامتحان.',
    'hero.cta': 'يلا نستكشف', 'tour': 'خد لفة مع دكتور نعناع', 'tour.short': 'الجولة', 'motion.on': 'شغّل الحركة', 'motion.off': 'وقّف الحركة',
    'hero.bubble': 'أهلًا بيك!<br>يلا نجرّب سوا؟',
    'stat.apps': n => arCount(n, 'تطبيق', 'تطبيقات'), 'stat.labs': n => arCount(n, 'معمل', 'معامل'), 'stat.games': n => arCount(n, 'لعبة', 'ألعاب'),
    'stages.eyebrow': 'اختار مرحلتك', 'stages.title': 'إنت في سنة كام؟',
    'stages.prep': 'قريبًا', 'stages.count': n => n === 1 ? 'تطبيق واحد' : n === 2 ? 'تطبيقين' : `${n} تطبيقات`,
    'cat.eyebrow': 'المكتبة', 'cat.title': 'جاهز تتعلّم دلوقتي', 'cat.all': 'شوف الكل',
    'how.eyebrow': 'إزاي بتتعلّم هنا', 'how.title': 'أربع خطوات، وكل خطوة بإيدك',
    'how.1.t': 'افهم بالعامية', 'how.1.p': 'شرح بسيط بلغتك، والمصطلحات بالإنجليزي زي الامتحان.',
    'how.2.t': 'جرّب في المعمل', 'how.2.p': 'حرّك وغيّر وشوف النتيجة بنفسك بدل ما تحفظها.',
    'how.3.t': 'العب', 'how.3.p': 'ألعاب قصيرة بتثبّت الفكرة من غير ما تحس إنك بتذاكر.',
    'how.4.t': 'اختبر نفسك', 'how.4.p': 'أسئلة بالحل والتلميح، وفخاخ الامتحان متعلّم عليها.',
    'kh.title': 'شاي في الخمسينة', 'kh.more': 'كمان واحدة',
    'soon.eyebrow': 'على النار', 'soon.title': 'قريبًا في Comnt',
    'band.t': 'عايز مادة مش موجودة؟', 'band.p': 'سيب كومنت وقولّنا تحب نعمل إيه بعد كده.', 'band.btn': 'اقترح مادة على واتساب', 'band.msg': 'أهلًا Comnt! عايز أقترح مادة: ',
    'band.p.none': 'تابعنا عشان تعرف أول ما ننزّل حاجة جديدة.',
    'explore.title': 'استكشف', 'explore.lead': 'كل دروس ومعامل وألعاب Comnt في مكان واحد. فلتر حسب المرحلة أو المادة.',
    'f.search': 'دوّر على مادة أو درس…', 'f.stage': 'المرحلة', 'f.subject': 'المادة', 'f.type': 'النوع', 'f.all': 'الكل',
    'empty': 'مفيش حاجة هنا لسه… بس دكتور نعناع شغال عليها!',
    'card.open': 'افتح', 'card.soon': 'قريبًا', 'card.free': 'مجاني', 'card.fav': 'احفظ في رفّي', 'card.unfav': 'شيل من رفّي',
    'lang.ar': 'عربي', 'lang.en': 'English',
    'shelf.title': 'رفّي', 'shelf.lead': 'التطبيقات اللي فتحتها أو حفظتها. كل ده متخزّن على جهازك إنت بس.',
    'shelf.favs': 'محفوظ عندي', 'shelf.recent': 'فتحتها قريب', 'shelf.none': 'لسه مافتحتش حاجة. ابدأ من «استكشف».',
    'shelf.nofav': 'دوس على القلب في أي كارت عشان تحفظه هنا.',
    'shelf.data': 'بياناتي', 'shelf.data.p': 'لو هتغيّر موبايلك، صدّر بياناتك من هنا وارجع استوردها على الجهاز الجديد.',
    'shelf.export': 'صدّر بياناتي', 'shelf.import': 'استورد', 'shelf.imported': 'تمام، رجّعنا بياناتك', 'shelf.bad': 'الملف ده مش ملف Comnt',
    'shelf.note': 'تقدّمك جوه كل درس بيتحفظ في التطبيق نفسه.',
    'install': 'نزّل التطبيق', 'install.t': 'نزّل Comnt على موبايلك',
    'install.ios': ['افتح الموقع من Safari', 'دوس على زرار المشاركة (المربع اللي فيه سهم)', 'اختار «Add to Home Screen»'],
    'install.other': ['افتح قايمة المتصفح (⋮)', 'اختار «Install app» أو «Add to Home screen»'],
    'install.done': 'خلاص فهمت', 'installed': 'اتسطّب',
    'about.title': 'إحنا Comnt', 'about.lead': 'كومنت أكاديمي مكان بتتعلّم فيه بإيدك: تجرّب وتلعب وتسأل. هدفنا إن المذاكرة تبقى فهم، مش حفظ، ومن غير ما تدفع ولا مليم.',
    'about.name': 'يعني إيه Comnt؟',
    'np.co.t': 'مع بعض <bdi>(Co)</bdi>', 'np.co.p': 'بنتعلّم سوا: المدرّس والطالب والأصحاب.',
    'np.mint.t': 'نعناع <bdi>(Mint)</bdi>', 'np.mint.p': 'حاجة صغيرة بس أثرها كبير، زي معلومة صح في وقتها.',
    'np.cm.t': 'سيب كومنت <bdi>(Comment)</bdi>', 'np.cm.p': 'اسأل وعلّق على اللي بتتعلّمه. السؤال أول الفهم.',
    'about.values': 'بنشتغل إزاي',
    'v.1.t': 'الفهم قبل الشطارة', 'v.1.p': 'نشرح الفكرة الأول، والتريكات بعدين.',
    'v.2.t': 'العلم في حياتك', 'v.2.p': 'كل درس مربوط بحاجة بتشوفها كل يوم.',
    'v.3.t': 'فخاخ الامتحان', 'v.3.p': 'بنقولّك الغلط الشائع قبل ما تقع فيه.',
    'v.4.t': 'شغّال من غير نت', 'v.4.p': 'نزّل التطبيق مرة، وكمّل مذاكرة في أي حتة.',
    'about.mint': 'دكتور نعناع', 'about.mint.p': 'عالِم كبير وخبرة، بيحب شاي النعناع في الخمسينة، وهيكون معاك في كل درس.',
    'foot.tag': 'اتعلّم بإيدك، مش بعينك بس.', 'foot.made': 'معمول بحب في مصر', 'foot.wa': 'كلّمنا على واتساب', 'foot.wa.msg': 'أهلًا Comnt! ',
  },
  en: {
    skip: 'Skip to content', theme: 'Dark mode',
    'nav.home': 'Home', 'nav.explore': 'Explore', 'nav.shelf': 'My shelf', 'nav.about': 'About',
    'hero.eyebrow': 'Comnt Academy · Free',
    'hero.title': 'Learn with your <mark>hands</mark>,<br>not just your eyes.',
    'hero.lead': 'Interactive lessons, labs and games in one place. Explained in Egyptian Arabic, with experiments you move yourself and exam-style questions.',
    'hero.cta': 'Start exploring', 'tour': 'Tour with Dr. Mint', 'tour.short': 'The tour', 'motion.on': 'Turn motion on', 'motion.off': 'Turn motion off',
    'hero.bubble': 'Hello!<br>Shall we try it together?',
    'stat.apps': n => n === 1 ? 'app' : 'apps', 'stat.labs': n => n === 1 ? 'lab' : 'labs', 'stat.games': n => n === 1 ? 'game' : 'games',
    'stages.eyebrow': 'Pick your stage', 'stages.title': 'What year are you in?',
    'stages.prep': 'Coming soon', 'stages.count': n => n === 1 ? '1 app' : `${n} apps`,
    'cat.eyebrow': 'Library', 'cat.title': 'Ready to learn now', 'cat.all': 'See all',
    'how.eyebrow': 'How you learn here', 'how.title': 'Four steps, all hands-on',
    'how.1.t': 'Understand it', 'how.1.p': 'Plain explanations in your language, exam terms in English.',
    'how.2.t': 'Try it in the lab', 'how.2.p': 'Move, change and see the result instead of memorising it.',
    'how.3.t': 'Play', 'how.3.p': 'Short games that lock the idea in.',
    'how.4.t': 'Test yourself', 'how.4.p': 'Questions with hints and solutions, exam traps flagged.',
    'kh.title': 'Tea in a khamseena', 'kh.more': 'Another one',
    'soon.eyebrow': 'Brewing', 'soon.title': 'Coming soon to Comnt',
    'band.t': 'Missing a subject?', 'band.p': 'Leave a comment and tell us what to build next.', 'band.btn': 'Suggest one on WhatsApp', 'band.msg': 'Hi Comnt! I’d like to suggest a subject: ',
    'band.p.none': 'Follow us to hear first when something new lands.',
    'explore.title': 'Explore', 'explore.lead': 'All Comnt lessons, labs and games in one place. Filter by stage or subject.',
    'f.search': 'Search a subject or lesson…', 'f.stage': 'Stage', 'f.subject': 'Subject', 'f.type': 'Type', 'f.all': 'All',
    'empty': 'Nothing here yet… but Dr. Mint is working on it!',
    'card.open': 'Open', 'card.soon': 'Soon', 'card.free': 'Free', 'card.fav': 'Save to my shelf', 'card.unfav': 'Remove from my shelf',
    'lang.ar': 'عربي', 'lang.en': 'English',
    'shelf.title': 'My shelf', 'shelf.lead': 'Apps you opened or saved. Stored only on this device.',
    'shelf.favs': 'Saved', 'shelf.recent': 'Recently opened', 'shelf.none': 'Nothing opened yet. Start from Explore.',
    'shelf.nofav': 'Tap the heart on any card to save it here.',
    'shelf.data': 'My data', 'shelf.data.p': 'Changing phones? Export your data here and import it on the new device.',
    'shelf.export': 'Export my data', 'shelf.import': 'Import', 'shelf.imported': 'Done, your data is back', 'shelf.bad': 'That is not a Comnt file',
    'shelf.note': 'Progress inside each lesson is saved in that app.',
    'install': 'Install app', 'install.t': 'Install Comnt on your phone',
    'install.ios': ['Open the site in Safari', 'Tap the Share button (square with an arrow)', 'Choose “Add to Home Screen”'],
    'install.other': ['Open the browser menu (⋮)', 'Choose “Install app” or “Add to Home screen”'],
    'install.done': 'Got it', 'installed': 'Installed',
    'about.title': 'We are Comnt', 'about.lead': 'Comnt Academy is where you learn with your hands: try, play and ask. Our goal is understanding, not memorising, and it costs nothing.',
    'about.name': 'What does Comnt mean?',
    'np.co.t': 'Co · together', 'np.co.p': 'We learn together: teacher, student and friends.',
    'np.mint.t': 'Mint · small leaf, big effect', 'np.mint.p': 'Something small with a big effect, like the right fact at the right time.',
    'np.cm.t': 'Comment · speak up', 'np.cm.p': 'Ask and comment on what you learn. Questions come first.',
    'about.values': 'How we work',
    'v.1.t': 'Clear before clever', 'v.1.p': 'The idea first, the tricks later.',
    'v.2.t': 'Science in real life', 'v.2.p': 'Every lesson ties to something you see every day.',
    'v.3.t': 'Exam traps', 'v.3.p': 'We show you the common mistake before you make it.',
    'v.4.t': 'Works offline', 'v.4.p': 'Install once and keep studying anywhere.',
    'about.mint': 'Dr. Mint', 'about.mint.p': 'A seasoned scientist who loves mint tea in a khamseena glass. He’s with you in every lesson.',
    'foot.tag': 'Learn with your hands, not just your eyes.', 'foot.made': 'Made with love in Egypt', 'foot.wa': 'WhatsApp us', 'foot.wa.msg': 'Hi Comnt! ',
  },
};

// ---------- Storage ----------
const K_PREFS = 'comnt-hub:prefs', K_DATA = 'comnt-hub:data';
const load = (k, d) => { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch { return d; } };
const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
const prefs = load(K_PREFS, {});
const data = Object.assign({ favs: [], opened: {} }, load(K_DATA, {}));
const saveData = () => save(K_DATA, data);

const lang = () => (prefs.lang === 'en' ? 'en' : 'ar');
const t = (k, ...a) => { const v = T[lang()][k] ?? T.ar[k] ?? k; return typeof v === 'function' ? v(...a) : v; };
const L = o => (o ? String(o[lang()] ?? o.ar).replace(/الـ /g, 'الـ\u00A0') : '');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

// ---------- Data ----------
let CAT = null, FACTS = [];
async function getJSON(url) { const r = await fetch(url, { cache: 'no-cache' }); return r.json(); }

// ---------- Small UI helpers ----------
const $ = (s, el = document) => el.querySelector(s);
const app = $('#app');
function toast(msg) { const el = $('#toast'); el.textContent = msg; el.classList.add('show'); clearTimeout(toast.t); toast.t = setTimeout(() => el.classList.remove('show'), 2200); }
const ICON = {
  arrow: '<svg viewBox="0 0 24 24" class="flip"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
  heart: '<svg viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0 1 12 7.6 4.2 4.2 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/></svg>',
  search: '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
  download: '<svg viewBox="0 0 24 24"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
  upload: '<svg viewBox="0 0 24 24"><path d="M12 20V9M7 14l5-5 5 5M5 4h14"/></svg>',
};

// ---------- Brand helpers ----------
const moving = () => document.documentElement.dataset.motion !== 'off';
const mintSrc = pose => `assets/mint/${moving() ? 'live' : 'still'}/${pose}.svg`;
const leaf = cls => `<svg class="leaf ${cls}" viewBox="0 7 102 96" aria-hidden="true"><path d="${TAIL}"/><path d="${LEAF}"/><g stroke="none"><path d="${TAIL}"/><path d="${LEAF}"/></g></svg>`;
const tourUrl = () => `https://brand.comnt.samueledward.com${lang() === 'en' ? '/en' : ''}/tour/`;
const motionBtn = cls => `<button class="${cls}" type="button" data-motion-btn>${t(moving() ? 'motion.off' : 'motion.on')}</button>`;

// ---------- Card ----------
function card(it) {
  const soon = it.status !== 'live';
  const fav = data.favs.includes(it.id);
  const sub = CAT.subjects.find(s => s.id === it.subject);
  const statTypes = it.stats.map(s => ({ lessons: 'lessons', labs: 'labs', games: 'games' })[s.en]).filter(Boolean);
  const typeChips = it.types.filter(ty => !statTypes.includes(ty)).map(ty => `<span class="chip chip--paper">${esc(L(CAT.types.find(x => x.id === ty)))}</span>`).join('');
  const stats = it.stats.map(s => `<span class="chip">${s.n} ${esc(L(s))}</span>`).join('');
  return `<article class="card ${soon ? 'card--soon' : ''}">
    <div class="card__art bg-${it.color}">
      ${ART[it.art] || ''}
      <span class="chip ${soon ? 'chip--paper' : 'chip--free'}">${soon ? t('card.soon') : t('card.free')}</span>
      <span class="chip chip--paper"><span class="en">${it.lang === 'en' ? 'EN' : 'AR'}</span></span>
    </div>
    <div class="card__body">
      <div class="card__level">${esc(L(sub))} · ${esc(L(it.level))}</div>
      <h3 class="card__title">${esc(L(it.title))}</h3>
      <div class="card__unit">${esc(L(it.unit))}</div>
      <p class="card__blurb">${esc(L(it.blurb))}</p>
      <div class="card__meta">${stats}${typeChips}</div>
      ${soon ? '' : `<div class="card__foot">
        <a class="btn" href="${esc(it.url)}" target="_blank" rel="noopener" data-open="${it.id}">${t('card.open')} ${ICON.arrow}</a>
        <button class="favbtn" type="button" data-fav="${it.id}" aria-pressed="${fav}" aria-label="${fav ? t('card.unfav') : t('card.fav')}">${ICON.heart}</button>
      </div>`}
    </div>
  </article>`;
}

// ---------- Views ----------
function viewHome() {
  const live = CAT.items.filter(i => i.status === 'live');
  const sum = key => live.reduce((n, i) => n + (i.stats.find(s => s.en === key)?.n || 0), 0);
  const stageCount = id => live.filter(i => i.stage === id).length;
  const fact = FACTS.length ? FACTS[dayIndex() % FACTS.length] : null;
  const hasContact = Object.values(CAT.contact || {}).some(Boolean);
  return `
  <section class="hero">
    ${leaf('leaf--a')}${leaf('leaf--b')}${leaf('leaf--c')}
    <div class="hero__text">
      <span class="eyebrow">${t('hero.eyebrow')}</span>
      <h1>${t('hero.title')}</h1>
      <p class="hero__lead">${t('hero.lead')}</p>
      <div class="hero__cta">
        <a class="btn" href="#/explore">${t('hero.cta')} ${ICON.arrow}</a>
        <a class="btn btn--secondary" href="${tourUrl()}">${t('tour')}</a>
      </div>
      <div class="stats">
        <span class="stat"><b>${live.length}</b> ${t('stat.apps', live.length)}</span>
        <span class="stat"><b>${sum('labs')}</b> ${t('stat.labs', sum('labs'))}</span>
        <span class="stat"><b>${sum('games')}</b> ${t('stat.games', sum('games'))}</span>
        ${moving() ? '' : motionBtn('stat stat--btn')}
      </div>
    </div>
    <div class="hero__mint">
      <div class="hero__bubble">${leaf('')}<span>${t('hero.bubble')}</span></div>
      <img src="${mintSrc('wave')}" alt="${t('about.mint')}" width="333" height="378">
    </div>
  </section>

  <section class="section">
    <div class="section__head"><div><span class="eyebrow">${t('stages.eyebrow')}</span><h2 class="h-section">${t('stages.title')}</h2></div></div>
    <div class="stages">
      ${CAT.stages.map(s => { const n = stageCount(s.id); return `
        <a class="stage" href="#/explore?stage=${s.id}">
          <span class="spot">${SPOT[STAGE_ICON[s.id]]}</span>
          <b>${esc(L(s))}</b><small>${n ? t('stages.count', n) : t('stages.prep')}</small>
        </a>`; }).join('')}
    </div>
  </section>

  <section class="section">
    <div class="section__head">
      <div><span class="eyebrow">${t('cat.eyebrow')}</span><h2 class="h-section">${t('cat.title')}</h2></div>
      <a class="btn btn--secondary btn--sm" href="#/explore">${t('cat.all')} ${ICON.arrow}</a>
    </div>
    <div class="grid">${live.map(card).join('')}</div>
  </section>

  <section class="section">
    <div class="section__head"><div><span class="eyebrow">${t('how.eyebrow')}</span><h2 class="h-section">${t('how.title')}</h2></div></div>
    <div class="steps">
      ${[['books', 1], ['magnet', 2], ['games', 3], ['review', 4]].map(([ic, n]) => `<div class="step"><span class="spot">${SPOT[ic]}</span><b>${t(`how.${n}.t`)}</b><p>${t(`how.${n}.p`)}</p></div>`).join('')}
    </div>
  </section>

  ${fact ? `<section class="section">
    <div class="khamseena">
      ${GLASS}
      <div><div class="khamseena__k">${t('kh.title')}</div><p class="khamseena__t" id="fact">${esc(L(fact))}</p>
      <span class="chip chip--paper khamseena__tag" id="factTag">${esc(L(CAT.subjects.find(s => s.id === fact.s)))}</span></div>
      <button class="btn btn--sm" type="button" id="moreFact">${t('kh.more')}</button>
    </div>
  </section>` : ''}

  <section class="section">
    <div class="section__head"><div><span class="eyebrow">${t('soon.eyebrow')}</span><h2 class="h-section">${t('soon.title')}</h2></div></div>
    <div class="grid">${CAT.items.filter(i => i.status !== 'live').map(card).join('')}</div>
  </section>

  ${hasContact ? `<section class="section">
    <div class="band">
      <div><h3>${t('band.t')}</h3><p>${t('band.p')}</p>
      ${CAT.contact.whatsapp ? `<p style="margin-top:14px"><a class="btn btn--secondary" href="${waLink(t('band.msg'))}" target="_blank" rel="noopener">${t('band.btn')}</a></p>`
        : CAT.contact.email ? `<p style="margin-top:14px"><a class="btn btn--secondary" href="mailto:${esc(CAT.contact.email)}?subject=Comnt%20suggestion">${t('band.btn')}</a></p>` : ''}</div>
      <img src="${mintSrc('think')}" alt="" width="120" height="195">
    </div>
  </section>` : ''}`;
}

function parseQuery() { const q = location.hash.split('?')[1] || ''; return Object.fromEntries(new URLSearchParams(q)); }
const filt = { stage: 'all', subject: 'all', type: 'all', q: '' };

function viewExplore() {
  const q = parseQuery();
  if (q.stage) filt.stage = q.stage;
  if (q.subject) filt.subject = q.subject;
  const row = (key, list) => `<div class="frow" role="group" aria-label="${t('f.' + key)}">
    <span class="frow__label">${t('f.' + key)}</span>
    <button class="fbtn" type="button" data-f="${key}" data-v="all" aria-pressed="${filt[key] === 'all'}">${t('f.all')}</button>
    ${list.map(x => `<button class="fbtn" type="button" data-f="${key}" data-v="${x.id}" aria-pressed="${filt[key] === x.id}">${esc(L(x))}</button>`).join('')}
  </div>`;
  return `
  <div class="section__head"><div><h1 class="h-section">${t('explore.title')}</h1><p class="muted" style="margin-top:8px">${t('explore.lead')}</p></div></div>
  <div class="filters">
    <label class="search">${ICON.search}<span class="sr">${t('f.search')}</span><input id="q" type="search" placeholder="${t('f.search')}" value="${esc(filt.q)}"></label>
    ${row('stage', CAT.stages)}${row('subject', CAT.subjects)}${row('type', CAT.types)}
  </div>
  <div id="results"></div>`;
}
function renderResults() {
  const q = filt.q.trim().toLowerCase();
  const list = CAT.items.filter(i =>
    (filt.stage === 'all' || i.stage === filt.stage) &&
    (filt.subject === 'all' || i.subject === filt.subject) &&
    (filt.type === 'all' || i.types.includes(filt.type)) &&
    (!q || [i.title, i.level, i.unit, i.blurb].some(o => (o.ar + ' ' + o.en).toLowerCase().includes(q))))
    .sort((a, b) => (a.status === 'live' ? 0 : 1) - (b.status === 'live' ? 0 : 1));
  $('#results').innerHTML = list.length ? `<div class="grid">${list.map(card).join('')}</div>`
    : `<div class="empty"><img src="${mintSrc('think')}" alt="" width="120" height="195"><p>${t('empty')}</p></div>`;
}

function viewShelf() {
  const byId = id => CAT.items.find(i => i.id === id);
  const favs = data.favs.map(byId).filter(Boolean);
  const recent = Object.entries(data.opened).sort((a, b) => b[1] - a[1]).map(([id, ts]) => [byId(id), ts]).filter(([i]) => i).slice(0, 8);
  const fmt = ts => new Intl.DateTimeFormat(lang() === 'ar' ? 'ar-EG' : 'en-GB', { day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit' }).format(ts);
  const link = (i, sub) => `<a href="${esc(i.url)}" target="_blank" rel="noopener" data-open="${i.id}"><span class="dot bg-${i.color}"></span><span><b>${esc(L(i.title))}</b><small>${sub}</small></span></a>`;
  return `
  <div class="section__head"><div><h1 class="h-section">${t('shelf.title')}</h1><p class="muted" style="margin-top:8px">${t('shelf.lead')}</p></div></div>
  <div class="panel"><h2>${t('shelf.favs')}</h2>
    ${favs.length ? `<div class="grid">${favs.map(card).join('')}</div>` : `<p class="muted">${t('shelf.nofav')}</p>`}</div>
  <div class="panel"><h2>${t('shelf.recent')}</h2>
    ${recent.length ? `<div class="recent">${recent.map(([i, ts]) => link(i, esc(L(i.level)) + ' · ' + fmt(ts))).join('')}</div>` : `<p class="muted">${t('shelf.none')}</p>`}
    <p class="note">${t('shelf.note')}</p></div>
  <div class="panel"><h2>${t('shelf.data')}</h2><p class="muted">${t('shelf.data.p')}</p>
    <div class="row" style="margin-top:14px">
      <button class="btn btn--secondary btn--sm" type="button" id="exportBtn">${ICON.download} ${t('shelf.export')}</button>
      <label class="btn btn--secondary btn--sm">${ICON.upload} ${t('shelf.import')}<input type="file" id="importIn" accept="application/json,.json" hidden></label>
      <button class="btn btn--sm" type="button" id="installBtn2">${t('install')}</button>
    </div></div>`;
}

function viewAbout() {
  return `
  <div class="about-hero">
    <img src="${mintSrc('tea')}" alt="${t('about.mint')}" width="180" height="362">
    <div><span class="eyebrow">Comnt Academy · كومنت أكاديمي</span><h1>${t('about.title')}</h1><p>${t('about.lead')}</p>
      <div class="hero__cta"><a class="btn" href="#/explore">${t('hero.cta')} ${ICON.arrow}</a><a class="btn btn--secondary" href="${tourUrl()}">${t('tour')}</a><button class="btn btn--secondary" type="button" id="installBtn3">${t('install')}</button></div></div>
  </div>
  <section class="section">
    <h2 class="h-section" style="margin-bottom:20px">${t('about.name')}</h2>
    <div class="name-parts">
      <div class="name-part np-co"><span class="big">Co</span><b>${t('np.co.t')}</b><p>${t('np.co.p')}</p></div>
      <div class="name-part np-mint"><span class="big">mnt</span><b>${t('np.mint.t')}</b><p>${t('np.mint.p')}</p></div>
      <div class="name-part np-comment"><img class="big" src="icons/favicon.svg" alt="" width="44" height="44" style="height:44px;width:auto"><b>${t('np.cm.t')}</b><p>${t('np.cm.p')}</p></div>
    </div>
  </section>
  <section class="section">
    <h2 class="h-section" style="margin-bottom:20px">${t('about.values')}</h2>
    <div class="values">
      ${[['brain', 1], ['house', 2], ['shield', 3], ['phone', 4]].map(([ic, n]) => `<div class="value"><span class="spot">${SPOT[ic]}</span><div><b>${t(`v.${n}.t`)}</b><p>${t(`v.${n}.p`)}</p></div></div>`).join('')}
    </div>
  </section>
  <section class="section">
    <div class="band" style="background:var(--mint)"><div><h3>${t('about.mint')}</h3><p>${t('about.mint.p')}</p></div><img src="${mintSrc('explain')}" alt="" width="120" height="138"></div>
  </section>`;
}

// WhatsApp chat link with a ready first message (number from catalog.json contact.whatsapp, international format, no +)
const waLink = msg => `https://wa.me/${encodeURIComponent(CAT.contact.whatsapp)}?text=${encodeURIComponent(msg)}`;

function footer() {
  const c = CAT?.contact || {};
  const social = [['youtube', 'YouTube'], ['facebook', 'Facebook'], ['instagram', 'Instagram'], ['tiktok', 'TikTok']].filter(([k]) => c[k]);
  if (c.whatsapp) social.unshift(['whatsapp', t('foot.wa')]);
  $('#footer').innerHTML = `<div class="footer__in">
    <div><img src="${logoSrc()}" alt="${lang() === 'ar' ? 'كومنت أكاديمي' : 'Comnt Academy'}" width="150" height="40"><p style="margin-top:8px">${t('foot.tag')}</p></div>
    <div class="row"><a href="${tourUrl()}">${t('tour.short')}</a>${social.map(([k, n]) => `<a href="${k === 'whatsapp' ? waLink(t('foot.wa.msg')) : esc(c[k])}" target="_blank" rel="noopener">${n}</a>`).join('')}
      <button class="btn btn--sm" type="button" id="installBtn">${t('install')}</button>${motionBtn('btn btn--sm btn--secondary')}</div>
    <p>© ${new Date().getFullYear()} Comnt Academy · ${t('foot.made')}</p>
  </div>`;
}

// ---------- Router ----------
const ROUTES = { '': ['home', viewHome], explore: ['explore', viewExplore], shelf: ['shelf', viewShelf], about: ['about', viewAbout] };
function route() {
  const key = location.hash.replace(/^#\/?/, '').split('?')[0];
  const [name, view] = ROUTES[key] || ROUTES[''];
  app.innerHTML = view();
  if (name === 'explore') renderResults();
  document.querySelectorAll('[data-nav]').forEach(a => a.dataset.nav === name ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'));
  document.title = (name === 'home' ? '' : t('nav.' + name) + ' · ') + (lang() === 'ar' ? 'كومنت أكاديمي · Comnt Academy' : 'Comnt Academy · كومنت أكاديمي');
  if (route.prev !== undefined && route.prev !== name) { window.scrollTo(0, 0); app.focus({ preventScroll: true }); }
  route.prev = name;
  syncInstall();
}

// ---------- Global events (delegated) ----------
document.addEventListener('click', e => {
  const open = e.target.closest('[data-open]');
  if (open) { data.opened[open.dataset.open] = Date.now(); saveData(); }
  const fav = e.target.closest('[data-fav]');
  if (fav) {
    const id = fav.dataset.fav, i = data.favs.indexOf(id);
    i >= 0 ? data.favs.splice(i, 1) : data.favs.push(id);
    saveData();
    document.querySelectorAll(`[data-fav="${id}"]`).forEach(b => { const on = data.favs.includes(id); b.setAttribute('aria-pressed', on); b.setAttribute('aria-label', on ? t('card.unfav') : t('card.fav')); });
    if (location.hash.startsWith('#/shelf')) route();
  }
  const f = e.target.closest('[data-f]');
  if (f) { filt[f.dataset.f] = f.dataset.v; document.querySelectorAll(`[data-f="${f.dataset.f}"]`).forEach(b => b.setAttribute('aria-pressed', b === f)); renderResults(); }
  if (e.target.closest('#moreFact')) {
    moreFact.i = ((moreFact.i ?? dayIndex()) + 1) % FACTS.length;
    const fct = FACTS[moreFact.i];
    $('#fact').textContent = L(fct); $('#factTag').textContent = L(CAT.subjects.find(s => s.id === fct.s));
  }
  if (e.target.closest('[data-motion-btn]')) {
    const next = moving() ? 'off' : 'on';
    document.documentElement.dataset.motion = next; prefs.motion = next; save(K_PREFS, prefs); footer(); route();
  }
  if (e.target.closest('#exportBtn')) exportData();
  if (e.target.closest('#installBtn, #installBtn2, #installBtn3')) install();
  if (e.target.closest('[data-close]')) e.target.closest('.sheet').hidden = true;
});
const moreFact = {};
document.addEventListener('input', e => { if (e.target.id === 'q') { filt.q = e.target.value; renderResults(); } });
document.addEventListener('change', e => { if (e.target.id === 'importIn') importData(e.target.files[0]); });

function dayIndex() { const d = new Date(); return Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5); }

// ---------- Export / import (for phone change or domain move) ----------
function exportData() {
  const blob = new Blob([JSON.stringify({ app: 'comnt-hub', v: 1, at: new Date().toISOString(), prefs, data }, null, 2)], { type: 'application/json' });
  const a = Object.assign(document.createElement('a'), { href: URL.createObjectURL(blob), download: `comnt-${new Date().toISOString().slice(0, 10)}.json` });
  a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
async function importData(file) {
  if (!file) return;
  try {
    const j = JSON.parse(await file.text());
    if (j.app !== 'comnt-hub' || !j.data) throw 0;
    data.favs = Array.from(new Set([...(data.favs || []), ...(j.data.favs || [])]));
    data.opened = Object.assign({}, j.data.opened, data.opened);
    saveData(); toast(t('shelf.imported')); route();
  } catch { toast(t('shelf.bad')); }
}

// ---------- Theme & language ----------
// Arabic UI uses the Arabic logo (كومنت); English UI uses the animated Comnt logo.
function logoSrc() {
  const dark = document.documentElement.dataset.theme === 'dark';
  return lang() === 'ar' ? `assets/logo/comnt-logo-arabic-${dark ? 'reverse' : 'color'}.svg`
    : `assets/logo/${dark ? 'comnt-logo-animated-reverse' : 'comnt-logo-animated'}.svg`;
}
function applyTheme() {
  const dark = document.documentElement.dataset.theme === 'dark';
  $('#logo').src = logoSrc(); $('#logo').alt = lang() === 'ar' ? 'كومنت أكاديمي' : 'Comnt Academy';
  $('meta[name="theme-color"]').content = dark ? '#22375C' : '#FFFBF3';
}
$('#themeBtn').addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next; prefs.theme = next; save(K_PREFS, prefs); applyTheme(); footer();
});
function applyLang() {
  const en = lang() === 'en', root = document.documentElement;
  root.lang = en ? 'en' : 'ar'; root.dir = en ? 'ltr' : 'rtl';
  $('#langBtn').textContent = en ? 'عربي' : 'EN';
  $('#langBtn').setAttribute('aria-label', en ? 'التحويل للعربي' : 'Switch to English');
  document.querySelectorAll('[data-i18n]').forEach(el => el.textContent = t(el.dataset.i18n));
  document.querySelectorAll('[data-i18n-aria]').forEach(el => el.setAttribute('aria-label', t(el.dataset.i18nAria)));
}
$('#langBtn').addEventListener('click', () => { prefs.lang = lang() === 'en' ? 'ar' : 'en'; save(K_PREFS, prefs); applyLang(); applyTheme(); footer(); route(); });

// ---------- Install (PWA) ----------
let deferred = null;
const standalone = () => matchMedia('(display-mode: standalone)').matches || navigator.standalone;
window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); deferred = e; syncInstall(); });
window.addEventListener('appinstalled', () => { deferred = null; toast(t('installed')); syncInstall(); });
function syncInstall() { document.querySelectorAll('#installBtn, #installBtn2, #installBtn3').forEach(b => b.hidden = !!standalone()); }
async function install() {
  if (deferred) { deferred.prompt(); await deferred.userChoice; deferred = null; return; }
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  let sheet = $('#sheet');
  if (!sheet) { sheet = Object.assign(document.createElement('div'), { id: 'sheet', className: 'sheet' }); document.body.append(sheet); sheet.addEventListener('click', e => { if (e.target === sheet) sheet.hidden = true; }); }
  sheet.innerHTML = `<div class="sheet__box" role="dialog" aria-modal="true" aria-labelledby="sheetT"><h2 id="sheetT">${t('install.t')}</h2>
    <ol>${t(ios ? 'install.ios' : 'install.other').map(s => `<li>${s}</li>`).join('')}</ol>
    <button class="btn" type="button" data-close>${t('install.done')}</button></div>`;
  sheet.hidden = false; sheet.querySelector('button').focus();
}
document.addEventListener('keydown', e => { if (e.key === 'Escape' && $('#sheet')) $('#sheet').hidden = true; });

// ---------- Boot ----------
(async function boot() {
  applyLang(); applyTheme();
  try { [CAT, FACTS] = await Promise.all([getJSON('data/catalog.json'), getJSON('data/khamseena.json')]); }
  catch { app.innerHTML = `<div class="empty"><img src="${mintSrc('think')}" alt="" width="120" height="195"><p>${t('empty')}</p></div>`; return; }
  footer(); route();
  window.addEventListener('hashchange', route);
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('sw.js');
})();

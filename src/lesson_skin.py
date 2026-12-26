"""Put the brand's look on an app built with the Comnt lesson engine (physics G11, physics G12, biology).
Usage: python3 src/lesson_skin.py ../comnt-bio
Writes comnt/comnt-skin.css, comnt/mint/{live,still}, the colored icons in comnt/comnt-icons.js and small hooks in the engine files.
Safe to run again: lessons, labs and questions are never touched."""
import sys,json,re,shutil,pathlib
sys.path.insert(0,'src'); import logos
app=pathlib.Path(sys.argv[1]); C=app/'comnt'; spot=json.load(open('src/icons.json'))['spot']
inner=lambda s: re.search(r'<svg[^>]*>(.*)</svg>',s,re.S)[1]
# icons: same names, newest drawings
p=C/'comnt-icons.js'; s=p.read_text(); i=s.index('const SPOT = {'); j=s.index('\n  };',i)
names=re.findall(r'^\s+"?([a-z0-9-]+)"?: ',s[i:j],re.M)
for n in('flask','target','games','tea','trophy'):
    if n not in names: names.append(n)
s=s[:i]+'const SPOT = {\n'+',\n'.join(f'    "{n}": {json.dumps(inner(spot[n]))}' for n in names)+s[j:]; p.write_text(s)
# Dr. Mint, moving and still
for m in('live','still'):
    d=C/'mint'/m; d.mkdir(parents=True,exist_ok=True)
    for n in('wave','explain','tea','think','wow','gotit','trap'): shutil.copy(f'public/assets/mint/{m}/pose-{n}.svg',d/f'{n}.svg')
    shutil.copy(f'src/app-poses/wink-{m}.svg',d/'wink.svg')
    for n in('wink','laugh','starry','think'): shutil.copy(f'public/assets/mint/{m}/{n}.svg',d/f'face-{n}.svg')
def patch(f,rules):
    p=C/f; s=p.read_text()
    for a,b,*mark in rules:
        if (mark[0] if mark else b) in s: continue
        if a not in s: print('  not found in',f,':',a[:70]); continue
        s=s.replace(a,b)
    p.write_text(s)
MINT="""  // Dr. Mint moves unless motion is off (the device setting, or the reader's own choice on the home page)
  const still = () => document.documentElement.dataset.motion ? document.documentElement.dataset.motion === 'off' : matchMedia('(prefers-reduced-motion: reduce)').matches;
  const MINT = pose => `${BASE}mint/${still() ? 'still' : 'live'}/${pose}.svg`;
"""
s=(C/'comnt-lesson.js').read_text()
if 'const still = ()' not in s:
    s=re.sub(r"  // Dr\. Mint: animated poses unless.*\n  const MINT = .*\n",'',s)
    m=re.search(r'^\s*const .*?\bBASE\s*=.*\n',s,re.M); assert m,'BASE'; s=s[:m.end()]+MINT+s[m.end():]
    s=re.sub(r"`\$\{BASE\}mint/\$\{(pose|course\.dataset\.mint \|\| 'wave')\}\.svg`",r'MINT(\1)',s)
    s=re.sub(r'"\$\{BASE\}mint/\$\{(course\.dataset\.mint \|\| \'wave\')\}\.svg"',r'"${MINT(\1)}"',s)
    s=s.replace("`${BASE}mint/tea.svg`","MINT('tea')").replace('"${BASE}mint/face-${face}.svg"','"${MINT(\'face-\' + face)}"')
    (C/'comnt-lesson.js').write_text(s)
LV='''const LEAF = '%s', TAIL = '%s';
  const leaf = c => `<svg class="cn-leaf cn-leaf--${c}" viewBox="0 7 102 96" aria-hidden="true"><path d="${TAIL}"/><path d="${LEAF}"/></svg>`;
  const leaves = leaf('a') + leaf('b') + leaf('c');
  const motionOff = () => document.documentElement.dataset.motion ? document.documentElement.dataset.motion === 'off' : matchMedia('(prefers-reduced-motion: reduce)').matches;
  const motionBtn = () => `<button class="cn-motion" type="button" data-cn-motion>${motionOff() ? (T.motionOn || 'شغّل الحركة') : (T.motionOff || 'وقّف الحركة')}</button>`;
  document.addEventListener('click', e => {
    if (!e.target.closest('[data-cn-motion]')) return;
    const v = motionOff() ? 'on' : 'off'; document.documentElement.dataset.motion = v; try { localStorage.setItem('comnt-motion', v); } catch (x) { /* this visit only */ }
    document.querySelectorAll('img[src*="/mint/live/"],img[src*="/mint/still/"]').forEach(i => { i.src = i.getAttribute('src').replace(/mint\\/(live|still)\\//, `mint/${v === 'off' ? 'still' : 'live'}/`); });
    document.querySelectorAll('[data-cn-motion]').forEach(b => { b.outerHTML = motionBtn(); });
  });
'''%(logos.LEAF,logos.TAIL)
s=(C/'comnt-nav.js').read_text()
if 'data-cn-motion' not in s:
    k=s.index("  const homeCrumb = {"); s=s[:k]+'  '+LV+s[k:]
    s=s.replace('<section class="cn-hero">','<section class="cn-hero">${leaves}',1)
    s=re.sub(r"(<p>\$\{esc\(H\.lead \|\| ''\)\}</p>)(</div>)",r"\1${motionBtn()}\2",s,count=1)
    # chapter cards: a picture panel for every big folder
    if '${f.scene ?' in s and 'cn-folder__art' in s:
        s=s.replace("""` : `<span class="cn-folder__icon" aria-hidden="true">${pic(f.icon)}</span>`}""","""` : f.big ? `<span class="cn-folder__art cn-pan" aria-hidden="true">${leaves}<i>${pic(f.icon)}</i></span>` : `<span class="cn-folder__icon" aria-hidden="true">${pic(f.icon)}</span>`}""",1).replace("${f.scene ? 'cn-folder--scene' : ''}","${f.scene || f.big ? 'cn-folder--scene' : ''}",1)
    else:
        s=s.replace("""<span class="cn-folder__icon" aria-hidden="true">${pic(f.icon)}</span>""","""${f.big ? `<span class="cn-folder__art cn-pan" aria-hidden="true">${leaves}<i>${pic(f.icon)}</i></span>` : `<span class="cn-folder__icon" aria-hidden="true">${pic(f.icon)}</span>`}""",1).replace("""${f.soon ? 'cn-folder--soon' : ''}" href""","""${f.soon ? 'cn-folder--soon' : ''} ${f.big ? 'cn-folder--scene' : ''}" href""",1)
    a='`<h1 class="cn-h2" style="margin-top:6px;font-size:28px">${esc(f.title)}</h1>${f.lead ? `<p class="cn-sub">${esc(f.lead)}</p>` : \'\'}'
    assert a in s; s=s.replace(a,'`<header class="cn-band">${leaves}<div><h1>${esc(f.title)}</h1>${f.lead ? `<p>${esc(f.lead)}</p>` : \'\'}</div><i class="cn-band__i" aria-hidden="true">${pic(f.icon)}</i></header>',1)
    (C/'comnt-nav.js').write_text(s)
s=(C/'comnt-lesson.js').read_text()
if 'motionOn' not in s: s=s.replace("text: AR ? {} : { home: 'Home',","text: AR ? {} : { home: 'Home', motionOn: 'Turn motion on', motionOff: 'Turn motion off',",1); assert 'motionOn' in s; (C/'comnt-lesson.js').write_text(s)
shutil.copy('src/lesson-skin.css',C/'comnt-skin.css'); shutil.copy('public/assets/leaf-mask.svg',C/'leaf-mask.svg')
# page: the skin loads after every other style sheet; motion is decided before the first paint
p=app/'index.html'; s=p.read_text(); V='1'
if 'comnt-skin.css' not in s:
    s=s.replace('</head>','''  <link rel="stylesheet" href="comnt/comnt-skin.css?v=1">
  <script>try { const m = localStorage.getItem('comnt-motion'); if (m) document.documentElement.dataset.motion = m; } catch (e) {}</script>
</head>''',1)
    for f in('comnt-icons.js','comnt-lesson.js','comnt-nav.js'): s=re.sub(re.escape(f)+r'\?v=(\d+)',lambda m:f'{f}?v={int(m[1])+1}',s)
    p.write_text(s)
    p=app/'sw.js'; s=p.read_text(); s,n=re.subn(r"(const V = '[^']*?v)(\d+)'",lambda m:f"{m[1]}{int(m[2])+1}'",s); assert n==1
    s=s.replace("'comnt/comnt-nav.css',","'comnt/comnt-nav.css', 'comnt/comnt-skin.css',",1); assert 'comnt-skin.css' in s
    s=re.sub(r"'comnt/mint/(wave|explain|tea|think|wow|gotit|trap|wink)\.svg'",r"'comnt/mint/live/\1.svg', 'comnt/mint/still/\1.svg'",s) if "'comnt/mint/live/" not in s else s
    s=re.sub(r"'comnt/mint/(live|still)/wink\.svg'(, )?",'',s); p.write_text(s)
print(app.name,'done')

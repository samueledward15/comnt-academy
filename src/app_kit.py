"""Copy the brand kit into a lesson app: js/brand.js (icons, scenes, leaf, motion helpers) and Dr. Mint in both states.
Usage: python3 src/app_kit.py ../comnt-statics icon1,icon2,... pose1,pose2,... scene1,..."""
import sys,json,shutil,pathlib
sys.path.insert(0,'src')
import art,logos
app=pathlib.Path(sys.argv[1]); ic,po,sc=[[x for x in a.split(',') if x] for a in sys.argv[2:5]]
spot=json.load(open('src/icons.json'))['spot']; q=lambda s:json.dumps(s,ensure_ascii=False)
FACES='confused glare happy laugh sad starry sweat talk tea think wink wow'.split()
js='// Generated from the brand repo (comnt-academy, branch brand-site, src/app_kit.py). Do not edit by hand.\n'
js+=f'const LEAF = {q(logos.LEAF)}, TAIL = {q(logos.TAIL)};\n'
js+='''export const moving = () => document.documentElement.dataset.motion !== 'off';
const mint = n => `assets/mint/${moving() ? 'live' : 'still'}/${n}.svg`;
export const FACE = n => mint(n);
export const POSE = n => mint('pose-' + n);
export const leaf = (cls = '') => `<svg class="leaf ${cls}" viewBox="0 7 102 96" aria-hidden="true"><path d="${TAIL}"/><path d="${LEAF}"/><g stroke="none"><path d="${TAIL}"/><path d="${LEAF}"/></g></svg>`;
'''
js+='export const SCENES = {\n'+''.join(f'  {n}: {q(art.svg(n))},\n' for n in sc)+'};\n'
js+='export const SPOT = {\n'+''.join(f'  {n}: {q(spot[n])},\n' for n in ic)+'};\n'
(app/'js/brand.js').write_text(js)
for m in('live','still'):
    d=app/'assets/mint'/m; shutil.rmtree(d,ignore_errors=True); d.mkdir(parents=True)
    for n in FACES+['pose-'+p for p in po]: shutil.copy(f'public/assets/mint/{m}/{n}.svg',d/f'{n}.svg')
print(len(js),'bytes')

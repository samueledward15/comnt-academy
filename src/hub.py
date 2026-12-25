"""Copy the parts of the brand that the hub (comnt.samueledward.com, branch main) uses.
Usage: python3 src/hub.py ../comnt-hub   Writes js/brand.js and assets/mint/{live,still}."""
import sys,json,shutil,pathlib
sys.path.insert(0,'src')
import art,logos
hub=pathlib.Path(sys.argv[1]); spot=json.load(open('src/icons.json'))['spot']
SC=['throw','cell','bridge','space']
IC=['plant','lamp','rocket','crane','books','magnet','games','review','brain','house','shield','phone']
q=lambda s:json.dumps(s,ensure_ascii=False)
def fit(n):  # hub cards are wide and carry chips in the top corners, so the sun moves to the middle
    s=art.svg(n); a='cx="334" cy="62" r="25"'
    if n=='throw': assert a in s; s=s.replace(a,'cx="200" cy="76" r="20"')
    return s
js='// Generated from the brand repo (branch brand-site, src/hub.py). Do not edit by hand.\n'
js+='export const LEAF = '+q(logos.LEAF)+';\nexport const TAIL = '+q(logos.TAIL)+';\n'
js+='export const SCENES = {\n'+''.join(f'  {n}: {q(fit(n))},\n' for n in SC)+'};\n'
js+='export const SPOT = {\n'+''.join(f'  {n}: {q(spot[n])},\n' for n in IC)+'};\n'
(hub/'js/brand.js').write_text(js)
for m in('live','still'):
    (hub/'assets/mint'/m).mkdir(parents=True,exist_ok=True)
    for p in('wave','think','tea','explain'): shutil.copy(f'public/assets/mint/{m}/pose-{p}.svg',hub/f'assets/mint/{m}/{p}.svg')
print(len(js),'bytes')

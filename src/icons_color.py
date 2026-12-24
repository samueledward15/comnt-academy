"""Recolors the icon library: icons.orig.json (as drawn in the apps) -> icons.json (brand + drawing colors).
First the shared swaps, then what each icon's old salmon becomes, then small per-icon changes. No salmon anywhere."""
import json, os
Y,O,R,B,V='#FFC929','#F58A1F','#D9472B','#4FA3E3','#9A7BD0'   # drawing colors: yellow, orange, tea red, blue, violet
M,D,K,C,N,P,W='#7BB526','#347403','#AECBEA','#B5743C','#22375C','#FFFBF3','#F0F7E1'
BASE={'#EFD349':Y,'#C9E6FF':B,'#2C9B5E':D,'#D82B35':R,'#A9713F':C,'#CFE7A6':'#B9DB84'}
SALMON=dict(hormone=O,flower=V,dna=O,protein=O,earth=R,plant=O,books=R,games=R,muscle=O,gland=V,brain=V,rocket=R,battery=M,magnet=R,tools=R,house=R,crane=R,car=R,
 induction=R,blocks=R,kidney=O,adrenal=O,uterus=V,ovary=V,heart=R,liver=O,stomach=O)
PER=dict(plane={'#C9E6FF':B},remote={'#C9E6FF':Y,'#2C9B5E':B},dna={'#2C9B5E':B},sine={'#2C9B5E':R,'#FFFBF3':'#FFE9A8'},loudspeaker={'#EFD349':O},plug={'#EFD349':M},bus={'#EFD349':O},multimeter={'#EFD349':Y},
 fan={'#C9E6FF':M},testis={'#C9E6FF':B},gallbladder={'#2C9B5E':M},cables={'#EFD349':Y},salt={'#EFD349':R},shield={'#C9E6FF':B},milk={'#EFD349':R},pancreas={'#EFD349':Y},maestro={'#2C9B5E':R},review={'#C9E6FF':Y},phone={'#C9E6FF':V},plate={'#EFD349':O})
def recolor(n,s):
    t={**BASE,'#EF8575':SALMON.get(n,R),**PER.get(n,{})}
    for i,(a,b) in enumerate(t.items()): s=s.replace(a,f'@{i}@')
    for i,b in enumerate(t.values()): s=s.replace(f'@{i}@',b)
    return s
if __name__=='__main__':
    h=os.path.dirname(os.path.abspath(__file__)); d=json.load(open(h+'/icons.orig.json'))
    d['spot']={n:recolor(n,s) for n,s in d['spot'].items()}; assert 'EF8575' not in json.dumps(d)
    json.dump(d,open(h+'/icons.json','w'),ensure_ascii=False)

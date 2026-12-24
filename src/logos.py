"""Builds the whole Comnt logo family from one set of paths, so every file matches."""
import re, os, subprocess, zipfile
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'logo-source','')
SRC=open(A+'comnt-logo-animated.svg').read(); AR=open(A+'comnt-logo-arabic-color.svg').read()
LEAF=re.search(r'<path d="(M6\.0 60\.0[^"]+)"',SRC).group(1)
TAIL="M20 68 C 19 79, 14 88, 6 96 C 20 95, 33 88, 42 78 Z"
N="181.09"
CO="M75.1 29.9 A 39 39 0 1 0 75.1 86.1 M103.1 74 a 25 25 0 1 0 50 0 a 25 25 0 1 0 -50 0"
MNT=' '.join(re.findall(r'class="l l[345]" pathLength="1" d="([^"]+)"',SRC))
ACAD=re.search(r'class="ac"><path d="([^"]+)"',SRC).group(1)
arp=re.findall(r'<path d="([^"]+)" stroke="(#\w+)" fill="none" stroke-width="(18|7)"',AR)
KAF_SIGN=[p for p in arp if p[2]=='7'][0][0]
AR_KO=' '.join(p[0] for p in arp if p[1]=='#347403' and p[2]=='18')
AR_MNT=' '.join(p[0] for p in arp if p[1]=='#22375C')
AR_LEAF=re.search(r'<path d="(M132\.0 48\.0[^"]+Z)"',AR).group(1)
AR_VEINS=re.findall(r'<path d="([^"]+)" stroke="#347403" stroke-width="([\d.]+)" stroke-linecap="round" fill="none"',AR)
MINT,DEEP,NAVY,PAPER,SKY='#7BB526','#347403','#22375C','#FFFBF3','#AECBEA'
# leaf, dots, co, mnt, academy, nun-leaf, veins
C={'color':(MINT,PAPER,DEEP,NAVY,NAVY,MINT,DEEP),
   'reverse':(MINT,NAVY,MINT,PAPER,SKY,MINT,DEEP),
   'on-mint':(PAPER,MINT,NAVY,NAVY,NAVY,PAPER,MINT),
   'mono-navy':(NAVY,None,NAVY,NAVY,NAVY,NAVY,None),
   'mono-white':('#FFFFFF',None,'#FFFFFF','#FFFFFF','#FFFFFF','#FFFFFF',None)}
def mark(c,t=''):
    leaf,dots=C[c][0],C[c][1]
    s=f'stroke-width="2.4" stroke-linejoin="round"'
    if dots: d=''.join(f'<circle cx="{x}" cy="53" r="6.4" fill="{dots}"/>' for x in(30.9,45.9,60.9)); hole=''
    else:  # real holes: the ground shows through in one-colour print
        d=''; r=7.6; hole=''.join(f' M{x-r:.1f} 53 a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0 Z' for x in(30.9,45.9,60.9))
    return f'<g transform="{t}"><path fill-rule="evenodd" d="{LEAF}{hole}" fill="{leaf}" stroke="{leaf}" {s}/><path d="{TAIL}" fill="{leaf}" stroke="{leaf}" {s}/>{d}</g>'
def st(d,c,w=18): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def word(c): return st(CO,C[c][2])+st(MNT,C[c][3])
def acad(c,x,y): return f'<g transform="translate({x} {y})">{st(ACAD,C[c][4],4.5)}</g>'
def arword(c):
    k=C[c]; v=''.join(st(d,k[6],w) for d,w in AR_VEINS if not d.startswith('M132.0 48.0 Q')) if k[6] else ''
    stem=''.join(st(d,k[6] or k[5],w) for d,w in AR_VEINS if d.startswith('M132.0 48.0 Q'))
    return st(KAF_SIGN,k[2],7)+st(AR_KO,k[2])+st(AR_MNT,k[3])+f'<path d="{AR_LEAF}" fill="{k[5]}"/>{v}{stem}'+''.join(f'<circle cx="{x}" cy="70" r="8.5" fill="{k[3]}"/>' for x in(96,114))
def svg(vb,b,title): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img"><title>{title}</title>{b}</svg>'
M1='translate(-150 -6) scale(1.42)'
def primary(c): return svg('-156 0 568 150',mark(c,M1)+word(c)+acad(c,240.4,122),'Comnt Academy')
def horizontal(c): return svg('-156 4 568 134',mark(c,M1)+word(c),'Comnt')
def stacked(c): return svg('-24 -178 446 330',mark(c,'translate(104 -190) scale(1.9)')+word(c)+acad(c,120.2,124),'Comnt Academy')
def arabic(c): return svg('29 -16 476 160',arword(c)+mark(c,'translate(355 -2) scale(1.42)'),'كومنت')
def bilingual(c):
    div=f'<path d="M440 16 V118" stroke="{C[c][3]}" stroke-width="4" stroke-linecap="round" opacity=".35"/>'
    return svg('-156 -16 948 160',mark(c,M1)+word(c)+div+f'<g transform="translate(436 0)">{arword(c)}</g>','Comnt كومنت')
def wordmark(c): return svg('-2 8 412 104',word(c),'Comnt')
def markonly(c): return svg('0 7 102 96',mark(c),'Comnt')
def icon(bg,c,r=120): return svg('0 0 512 512',f'<rect width="512" height="512" rx="{r}" fill="{bg}"/>'+mark(c,'translate(56 34) scale(4)'),'Comnt')
FAM={}
for fam,fn in dict(primary=primary,horizontal=horizontal,stacked=stacked,arabic=arabic,bilingual=bilingual,wordmark=wordmark,mark=markonly).items():
    for c in C: FAM[f'comnt-{fam}-{c}']=fn(c)
FAM['comnt-icon-navy']=icon(NAVY,'color').replace(PAPER,PAPER); FAM['comnt-icon-mint']=icon(MINT,'on-mint')
W=dict(primary=2000,horizontal=2000,stacked=1400,arabic=1800,bilingual=2400,wordmark=1600,mark=1024,icon=1024)
def build(out):
    os.makedirs(out,exist_ok=True)
    for n,s in FAM.items():
        open(f'{out}/{n}.svg','w').write(s)
        subprocess.run(['rsvg-convert','-w',str(W[n.split('-')[1]]),f'{out}/{n}.svg','-o',f'{out}/{n}.png'],check=True)
if __name__=='__main__':
    o='public/assets/logo'; build(o)

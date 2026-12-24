"""Comnt illustration set: flat fills, navy outline, brand colors only. Classes a-* carry motion (see site.css)."""
import math, logos
YE,OR,TR,BL='#FFC929','#F58A1F','#D9472B','#4FA3E3'  # drawing colors
N,M,D,MC,P,CR,K,B,S='#22375C','#7BB526','#347403','#F0F7E1','#FFFBF3','#F3EAD7','#AECBEA','#7B4B2A','#EF8575'
o=f'stroke="{N}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
o2=f'stroke="{N}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
def leaf(x,y,w,fill,rot=0,extra=''): 
    k=w/92; return f'<g transform="translate({x} {y}) rotate({rot}) scale({k:.3f}) translate(-6 -96)" {extra}><path d="{logos.LEAF}" fill="{fill}" stroke="{N}" stroke-width="{3/k:.1f}" stroke-linejoin="round"/></g>'
def space():
    stars=''.join(f'<circle class="a-twinkle" style="animation-delay:{i*.4}s" cx="{x}" cy="{y}" r="{r}" fill="{P}"/>' for i,(x,y,r) in enumerate([(48,52,4),(92,200,3),(338,54,3),(362,186,4),(300,250,3),(130,36,3),(40,130,3)]))
    return f'<rect class="bg" width="400" height="300" fill="{N}"/>{stars}<ellipse cx="200" cy="158" rx="158" ry="46" fill="none" stroke="{K}" stroke-width="3" stroke-dasharray="3 11" stroke-linecap="round" transform="rotate(-14 200 158)"/><circle cx="200" cy="158" r="80" fill="{K}" stroke="{P}" stroke-width="4"/><path d="M132 128c22-10 34 4 52-4s20-30 6-44c-30 2-52 22-58 48zM206 236c-6-22 8-30 4-46s18-24 36-14 26 6 32-6c4 34-28 66-72 66zM128 178c14 0 24 10 22 22-10-4-18-12-22-22z" fill="{M}" stroke="{N}" stroke-width="3" stroke-linejoin="round"/><g class="a-orbit"><circle cx="352" cy="120" r="19" fill="{YE}" stroke="{P}" stroke-width="4"/><circle cx="346" cy="115" r="4" fill="{N}" opacity=".35"/><circle cx="358" cy="126" r="3" fill="{N}" opacity=".35"/></g>'
def cell():
    mito=lambda x,y,r,d:f'<g transform="translate({x} {y}) rotate({r})"><g class="a-drift" style="animation-delay:{d}s"><rect x="-29" y="-15" width="58" height="30" rx="15" fill="{OR}" {o2}/><path d="M-16 -6v10M-6 6V-6M5 -6v10M16 6V-6" fill="none" {o2}/></g></g>'
    rib=''.join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{D}"/>' for x,y in[(112,92),(130,226),(238,78),(252,222),(320,150),(112,206),(204,64),(236,250)])
    return f'<rect class="bg" width="400" height="300" fill="{MC}"/><g class="a-breathe"><path d="M96 66C146 20 270 22 320 74s46 128-14 172-176 42-224-8S46 112 96 66z" fill="{M}" {o}/><path d="M110 82C156 42 262 44 306 88s38 106-12 142-156 34-196-6S68 120 110 82z" fill="{MC}" {o2}/></g>{rib}<circle cx="196" cy="150" r="50" fill="{K}" {o}/><circle cx="206" cy="142" r="19" fill="{N}"/>{mito(284,190,-28,0)}{mito(118,146,82,.8)}{mito(276,112,24,1.5)}'
def bridge():
    xs=[60,130,200,270,340]; top=[(130,96),(200,96),(270,96)]
    m=[((60,186),(340,186)),((130,96),(270,96)),((60,186),(130,96)),((130,96),(200,186)),((200,186),(270,96)),((270,96),(340,186)),((130,96),(130,186)),((200,96),(200,186)),((270,96),(270,186))]
    l=''.join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{N}" stroke-width="15" stroke-linecap="round"/>' for a,b in m)+''.join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="{CR}" stroke-width="7" stroke-linecap="round"/>' for a,b in m)
    j=''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{M}" {o2}/>' for x,y in[(x,186) for x in xs]+top)
    car=f'<g class="a-drive"><path d="M170 170v-15c0-5 3-8 8-8h8l8-14h26l10 14h6c6 0 9 4 9 9v14z" fill="{TR}" {o2}/><path d="M199 147l5-9h12l6 9z" fill="{P}" {o2}/><circle cx="188" cy="171" r="8" fill="{P}" {o2}/><circle cx="228" cy="171" r="8" fill="{P}" {o2}/></g>'
    return f'<rect class="bg" width="400" height="300" fill="{K}"/><path d="M0 236q25-14 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0V306H-6V236z" fill="{P}" {o2}/><path d="M-3 262q25-12 50 0t50 0 50 0 50 0 50 0 50 0 50 0 50 0" fill="none" {o2}/><path d="M-4 192H62l-14 62H-4zM404 192h-66l14 62h52z" fill="{M}" {o}/>{l}{car}{j}'
def throw():
    pts=[(70+i*26, 206-(i*26*1.28-(i*26)**2*.00490)) for i in range(11)]
    dots=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="4.5" fill="{N}"/>' for x,y in pts[1:-1])
    return f'<rect class="bg" width="400" height="300" fill="{CR}"/><path d="M-6 228H406V306H-6z" fill="{M}" {o}/><circle cx="334" cy="62" r="25" fill="{YE}" {o}/>{dots}<g class="a-throw"><circle cx="70" cy="206" r="17" fill="{OR}" {o}/><path d="M56 199q14 9 28 0M56 214q14-9 28 0" fill="none" {o2}/></g><path d="M330 228v-52" {o} fill="none"/><path d="M330 178l34 11-34 13z" fill="{TR}" {o2}/>'
def dna():
    f=lambda x,p:150+52*math.sin(x/46+p); xs=range(20,381,5)
    path=lambda p:'M'+' L'.join(f'{x} {f(x,p):.1f}' for x in xs)
    rungs=''.join((lambda a,b:f'<g class="a-rung" style="animation-delay:{i*.12:.2f}s"><path d="M{x} {a:.0f}V{(a+b)/2:.0f}" stroke="{[YE,TR][i%2]}" stroke-width="10"/><path d="M{x} {(a+b)/2:.0f}V{b:.0f}" stroke="{[BL,OR][i%2]}" stroke-width="10"/></g>')(f(x,0),f(x,math.pi)) for i,x in enumerate(range(38,372,18)) if abs(f(x,0)-f(x,math.pi))>26)
    st=lambda p,c:f'<path d="{path(p)}" fill="none" stroke="{N}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><path d="{path(p)}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
    return f'<rect class="bg" width="400" height="300" fill="{N}"/><g transform="rotate(-16 200 150)"><g>{rungs}</g>'+st(math.pi,K).replace(f'stroke="{N}" stroke-width="17"',f'stroke="{P}" stroke-width="15"')+st(0,M).replace(f'stroke="{N}" stroke-width="17"',f'stroke="{P}" stroke-width="15"')+'</g>'
def tea():
    fl=''.join(f'<path d="M{x} 204V246" {o2} fill="none"/>' for x in(168,184,200,216,232))
    steam=''.join(f'<path class="a-steam" style="animation-delay:{i*.7}s" d="M{x} 74c-10-12 10-18 0-32s8-16 0-26" fill="none" stroke="{D}" stroke-width="5" stroke-linecap="round"/>' for i,x in enumerate((180,204,228)))
    return f'<rect class="bg" width="400" height="300" fill="{MC}"/><ellipse cx="200" cy="262" rx="112" ry="18" fill="{BL}" {o}/><path d="M144 92h112l-12 160q-1 8-10 8h-68q-9 0-10-8z" fill="{P}" {o}/><path d="M147 128h106l-9 122q-1 6-8 6h-72q-7 0-8-6z" fill="#9C3A1C" {o2}/>{fl}<g class="a-sway">{leaf(186,140,58,M,-24)}{leaf(196,144,50,D,22)}</g>{steam}'
SCENES=[('space',space,'القمر بيلف','The Moon in orbit'),('cell',cell,'خلية','A cell'),('bridge',bridge,'كوبري','A truss bridge'),('throw',throw,'رمية','A throw'),('dna',dna,'شريط الوراثة','DNA'),('tea',tea,'شاي في الخمسينة','Tea in a khamseena')]
def svg(name,cls='',alt='',attrs=''):
    f={s[0]:s[1] for s in SCENES}[name]; a=f'role="img" aria-label="{alt}"' if alt else 'aria-hidden="true"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" class="scene {cls}" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" {a} {attrs}>{f()}</svg>'

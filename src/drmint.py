"""Dr. Mint, redrawn as clean vector shapes over the approved design (same proportions and colors).
Origin: x = 0 is the middle of the face, y runs down; the figure is 1500 units tall."""
HAIR,LITE,BAND,STREAK,SKIN,NOSE='#AFB5BB','#DBDEE3','#BFCED5','#EBEFF0','#F6CDAC','#ECA78B'
NAVY,BOW,BOWD,WHITE,EYE='#1C2E4E','#1F385B','#182C4B','#FFFFFF','#4F301E'
RED,TONGUE,COAT,SLEEVE,SHIRT,SHIRTD='#B5322A','#F5565B','#F8FAF7','#EBEFF0','#ACCBE9','#94BAE0'
BROWN,DARK,GOLD='#7B4B2A','#4F301E','#DF9F51'
P=lambda d,f,x='':f'<path d="{d}" fill="{f}" {x}/>'
L=lambda d,c,w,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
mir=lambda s:f'<g transform="scale(-1 1)">{s}</g>'
both=lambda s:s+mir(s)
GX,GY,GR=126,422,95
def eyes(e):
    """returns (behind the frames, closed-lid layer for blinking, extra marks)"""
    clip=lambda x,s:f'<g clip-path="url(#lens{"L" if x<0 else "R"})">{s}</g>'
    def ball(x,dx,dy,rx=60,ry=74,lid=True,small=False,sy=0):
        w,h=(25,34) if small else (32,45); px,py=x+dx,GY+4+dy
        pupil=f'<g class="pu"><rect x="{px-w}" y="{py-h}" width="{2*w}" height="{2*h}" rx="{w}" fill="{EYE}"/><circle cx="{px-w*.42}" cy="{py-h*.5}" r="{w*.42}" fill="{WHITE}"/></g>'
        cheek=P(f'M{x-100} {GY+66}Q{x} {GY+30} {x+100} {GY+66}V{GY+120}H{x-100}Z',SKIN) if lid else ''
        return clip(x,f'<ellipse cx="{x}" cy="{GY+sy}" rx="{rx}" ry="{ry}" fill="{WHITE}"/>{pupil}{cheek}')
    arc=lambda x,up:L(f'M{x-46} {GY+(18 if up else -2)}Q{x} {GY+(-30 if up else 40)} {x+46} {GY+(18 if up else -2)}',NOSE,23)
    closed=arc(-GX,False)+arc(GX,False)
    if e in('happy','talk'): return ball(-GX,22,0)+ball(GX,-22,0),closed
    if e=='wow': return ball(-GX,14,0,60,74,False,True)+ball(GX,-14,0,60,74,False,True),closed
    if e=='think': return ball(-GX,24,-26,62,76,False)+ball(GX,24,-26,62,76,False),closed
    if e=='confused': return ball(-GX,-22,8)+ball(GX,-22,0,62,76,False),closed
    if e=='sweat': return ball(-GX,16,0,60,74,False)+ball(GX,-16,0,60,74,False),closed
    if e=='sad': return ball(-GX,18,16,60,72,False)+ball(GX,-18,16,60,72,False),closed
    if e=='laugh': return arc(-GX,True)+arc(GX,True),''
    if e=='tea': return closed,''
    if e=='wink': return ball(-GX,22,0)+arc(GX,True),''
    if e=='starry':
        import math
        def star(x): 
            pts=[(x+(50 if i%2==0 else 24)*math.sin(i*math.pi/5),GY+4-(50 if i%2==0 else 24)*math.cos(i*math.pi/5)) for i in range(10)]
            d='M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+'Z'
            return f'<circle cx="{x}" cy="{GY}" r="{GR-8}" fill="{WHITE}"/><g class="st"><path d="{d}" fill="#FDC50F" stroke="#FDC50F" stroke-width="16" stroke-linejoin="round"/></g>'
        return star(-GX)+star(GX),''
    if e=='glare':
        g=lambda x:clip(x,f'<circle cx="{x}" cy="{GY}" r="{GR}" fill="#F6DDCD"/>'+L(f'M{x-90} {GY+70}L{x+50} {GY-90}',WHITE,58,'style="stroke-linecap:butt"')+L(f'M{x-25} {GY+95}L{x+95} {GY-42}',WHITE,20,'style="stroke-linecap:butt"'))
        return g(-GX)+g(GX),''
def brows(e):
    a=lambda y1,y2,ym:L(f'M-168 {y1}Q-128 {ym} -92 {y2}',HAIR,46)
    r=lambda y1,y2,ym:mir(a(y1,y2,ym))
    up=(285,262,256)
    return {'glare':a(262,300,268)+r(262,300,268),'sad':a(290,248,258)+r(290,248,258),'sweat':a(290,250,258)+r(290,250,258),
      'think':a(312,312,296)+r(270,262,248),'confused':a(312,318,298)+r(272,258,250),'wow':a(262,242,234)+r(262,242,234),'wink':a(*up)+r(302,288,276),'starry':a(270,250,242)+r(270,250,242)}.get(e,a(*up)+r(*up))
def mouth(e):
    big=lambda w,b,t:P(f'M-{w} 598Q-{w*.5:.0f} 606 0 572Q{w*.5:.0f} 606 {w} 598Q{w*.86:.0f} {b} 0 {b}Q-{w*.86:.0f} {b} -{w} 598Z',RED,'class="mo"')+f'<g clip-path="url(#m{w})">{P(f"M-{w} {b+20}V{t+34}Q0 {t-26} {w} {t+34}V{b+20}Z",TONGUE)}</g><clipPath id="m{w}"><path d="M-{w} 598Q-{w*.5:.0f} 606 0 572Q{w*.5:.0f} 606 {w} 598Q{w*.86:.0f} {b} 0 {b}Q-{w*.86:.0f} {b} -{w} 598Z"/></clipPath>'
    o=lambda:f'<path d="M0 580C34 580 50 612 50 648C50 684 32 708 0 708C-32 708 -50 684 -50 648C-50 612 -34 580 0 580Z" fill="{RED}"/><clipPath id="mo"><path d="M0 580C34 580 50 612 50 648C50 684 32 708 0 708C-32 708 -50 684 -50 648C-50 612 -34 580 0 580Z"/></clipPath><ellipse cx="0" cy="704" rx="46" ry="42" fill="{TONGUE}" clip-path="url(#mo)"/>'
    if e in('happy','wink','starry'): return big(97,682,642)
    if e=='laugh': return big(124,706,664)
    if e=='talk': return f'<g class="m1">{o()}</g><g class="m2">{L("M-36 646Q0 662 36 646",NOSE,23)}</g>'
    if e=='wow': return o()
    if e=='tea': return L('M-50 646Q0 686 50 646',NOSE,24)
    if e=='glare': return L('M-48 648H48',NOSE,23)
    if e=='sad': return L('M-46 668Q0 628 46 668',NOSE,23)
    if e=='think': return L('M-22 664Q26 630 74 658',NOSE,23)
    if e=='confused': return L('M4 672Q34 630 78 654',NOSE,23)
    if e=='sweat': return L('M-86 652q21 -22 43 0t43 0 43 0 43 0',NOSE,20)
def extra(e):
    q=lambda x,y,s:f'<path class="tw" d="M{x} {y-s}Q{x+s*.2:.0f} {y-s*.2:.0f} {x+s} {y}Q{x+s*.2:.0f} {y+s*.2:.0f} {x} {y+s}Q{x-s*.2:.0f} {y+s*.2:.0f} {x-s} {y}Q{x-s*.2:.0f} {y-s*.2:.0f} {x} {y-s}Z" fill="#FDC50F"/>'
    if e=='confused': return f'<g class="fl">{L("M362 96C362 54 440 54 440 104C440 146 400 146 400 190",BOW,34)}<circle cx="400" cy="244" r="20" fill="{BOW}"/></g>'
    if e=='starry': return q(362,134,42)+q(-336,706,58)
    if e=='think': return ''.join(f'<ellipse class="tw" cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{LITE}"/>' for x,y,a,b in[(352,250,24,20),(390,176,36,30),(400,82,70,56)])
    if e=='wow': return both(''.join(L(d,BOW,20) for d in('M-386 312L-342 340','M-436 446H-376','M-386 580L-342 552')))
    if e=='sweat': return P('M272 196C300 240 316 262 316 290A44 44 0 0 1 228 290C228 262 246 240 272 196Z','#29B6F6','class="dr"')+f'<path d="M250 292a22 22 0 0 0 18 22" fill="none" stroke="{WHITE}" stroke-width="10" stroke-linecap="round" class="dr"/>'
    if e=='tea': return L('M330 76c-26 -30 22 -44 0 -78',LITE,16,'class="sm"')+L('M382 130c-26 -30 22 -44 0 -78',LITE,16,'class="sm"')
    return ''
def head(e,ex=True):
    hair=P('M-318 306C-322 236 -306 206 -268 178C-284 120 -276 82 -252 82C-240 82 -232 90 -226 98C-214 50 -186 10 -166 10C-148 10 -134 30 -112 38Q-74 48 -38 42C-10 34 14 30 38 30C112 30 162 84 188 146C262 152 322 212 320 306L252 296C242 244 208 200 162 190Q82 216 0 216Q-82 216 -162 190C-208 200 -242 244 -252 296Z',HAIR)
    face=P('M-254 306C-250 236 -214 190 -162 190Q-82 216 0 216Q82 216 162 190C214 190 250 236 254 306V480C254 548 200 592 146 592H-146C-200 592 -254 548 -254 480Z',SKIN)
    side=both(P('M-319 300Q-288 288 -252 292V332Q-288 332 -313 346Z',BAND)+P('M-313 340Q-288 328 -252 330V430H-298Z',LITE)+f'<ellipse cx="-282" cy="474" rx="62" ry="67" fill="{SKIN}"/>')
    beard=P('M-274 412H-254V478C-254 548 -200 592 -146 592H146C200 592 254 548 254 478V412H274V612C274 672 236 704 180 730L0 822L-180 730C-236 704 -274 672 -274 612Z',LITE)+both(P('M-275 412H-253V444L-275 474Z',HAIR))
    must=P('M0 575C-26 604 -72 608 -98 603C-134 598 -162 566 -167 546C-170 534 -156 534 -140 538C-112 540 -98 520 -62 508H62C98 520 112 540 140 538C156 534 170 534 167 546C162 566 134 598 98 603C72 608 26 604 0 575Z',STREAK)
    nose=P('M0 438C28 438 38 458 44 484C48 500 66 502 60 510C56 516 46 510 44 514C40 530 22 539 0 539C-22 539 -40 530 -44 514C-46 510 -56 516 -60 510C-66 502 -48 500 -44 484C-38 458 -28 438 0 438Z',NOSE)
    frames=both(f'<circle cx="{-GX}" cy="{GY}" r="{GR}" fill="none" stroke="{NAVY}" stroke-width="22"/>'+L('M-222 402H-276',NAVY,22))+f'<path d="M-32 412Q0 397 32 412" fill="none" stroke="{NAVY}" stroke-width="22"/>'
    ey,cl=eyes(e); streak=P('M-114 38C-140 84 -138 130 -112 160C-88 190 -58 208 -26 216H4C-36 184 -58 150 -58 112C-58 82 -50 62 -36 42Q-74 48 -114 38Z',STREAK)
    lids=f'<g class="ey">{ey}</g><g class="eb">{cl}</g>' if cl else ey
    low=e in('glare','confused','think','wink')  # brows sit partly behind the glasses
    crease=L('M-16 236q16 18 6 40',NOSE,16) if e=='confused' else ''
    return f'<g class="hd">{side}{face}{hair}{streak}{beard}{crease}{brows(e)}{lids}{must}{nose}{frames}{mouth(e)}</g>{extra(e) if ex else ""}'
def bow(y=824,r=0,sy=1):
    w=P('M-20 -18C-60 -48 -96 -58 -112 -56C-122 -54 -126 -44 -126 -30V34C-126 50 -112 60 -98 56C-72 48 -44 34 -20 20Z',BOW)+L('M-86 -18q16 18 0 36',BOWD,9)
    return f'<g transform="translate(0 {y}) rotate({r})">{both(w)}<rect x="-26" y="-28" width="52" height="56" rx="15" fill="{BOWD}"/></g>'
DEFS=f'<defs><clipPath id="lensL"><circle cx="{-GX}" cy="{GY}" r="{GR-6}"/></clipPath><clipPath id="lensR"><circle cx="{GX}" cy="{GY}" r="{GR-6}"/></clipPath></defs>'
ANIM='''<style>.hd{animation:bob 2.6s ease-in-out infinite}@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
.eb,.m2{opacity:0}.ey{animation:blink 4.2s infinite}.eb{animation:blinkc 4.2s infinite}@keyframes blink{0%,93%,100%{opacity:1}94.5%,97.5%{opacity:0}}@keyframes blinkc{0%,93%,100%{opacity:0}94.5%,97.5%{opacity:1}}
.m1{animation:talk .5s steps(1) infinite}.m2{animation:talkc .5s steps(1) infinite}@keyframes talk{0%{opacity:1}50%{opacity:0}}@keyframes talkc{0%{opacity:0}50%{opacity:1}}
.tw,.st,.dr,.fl,.sm{transform-box:fill-box;transform-origin:center}.tw{animation:tw 1.8s ease-in-out infinite}.st{animation:tw 1.2s ease-in-out infinite}.fl{animation:fl 1.8s ease-in-out infinite}.dr{animation:dr 1.8s ease-in infinite}.sm{animation:sm 2.4s ease-in-out infinite}
@keyframes tw{0%,100%{transform:scale(1)}50%{transform:scale(.8)}}@keyframes fl{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(9deg)}}@keyframes dr{0%{transform:translateY(-16px)}70%,100%{transform:translateY(26px)}}@keyframes sm{0%,100%{transform:translateY(8px)}50%{transform:translateY(-8px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.eb,.m2{opacity:0}}</style>'''
def face(e,anim=True):
    collar=both(P('M-164 738L-24 822L-58 884H-148L-190 794Z',SHIRT)+P('M-164 738L-34 816L-104 870L-190 794Z',SHIRTD))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-484 -11 970 893">{ANIM if anim else "<style>.eb,.m2{opacity:0}</style>"}{DEFS}{collar}{head(e)}{bow()}</svg>'

# ---------- body ----------
def legs(kind='stand'):
    if kind=='jump':
        leg=P('M-102 1096V1176L-168 1290L-236 1272Q-250 1268 -254 1282L-284 1384L-124 1432L-34 1212H2V1096Z',BROWN)+f'<g transform="translate(0 -8) rotate(17 -200 1420)">{P("M-292 1428C-292 1390 -270 1374 -236 1374H-118C-104 1374 -98 1390 -98 1412C-98 1442 -112 1452 -130 1452H-236C-270 1452 -292 1450 -292 1428Z",DARK)}</g>'
        return both(leg)
    return both(P('M-101 1096H2V1220H-22V1396Q-22 1414 -40 1414H-164Q-180 1414 -181 1398L-187 1270H-101Z',BROWN)+P('M-231 1454C-231 1424 -206 1413 -176 1413H-42C-34 1424 -31 1440 -31 1456C-31 1482 -44 1491 -62 1491H-190C-216 1491 -231 1478 -231 1454Z',DARK))
def torso(kind='stand',pens=True):
    shirt=P('M-150 730H150L102 880V1072H-102V880Z',SHIRT)+f'<rect x="-11" y="850" width="22" height="222" fill="{SHIRTD}"/>'+both(P('M-96 850L-20 862L-62 908Q-84 896 -96 850Z',SHIRTD))
    belt=f'<rect x="-102" y="1066" width="204" height="48" fill="{DARK}"/><rect x="-34" y="1066" width="68" height="50" rx="10" fill="none" stroke="{GOLD}" stroke-width="15"/>'
    if kind=='jump': coat=P('M-186 720C-250 742 -282 800 -286 880L-344 1230Q-348 1254 -326 1260L-196 1282Q-160 1286 -154 1256L-102 1060V860L-150 740Z',COAT); pk=P('M-304 1074L-214 1088Q-204 1090 -206 1102L-208 1110Q-210 1120 -222 1118L-312 1104Z',LITE)
    else: coat=P('M-186 720C-250 742 -298 800 -298 900V1262Q-298 1292 -268 1292H-132Q-102 1292 -102 1262V860L-150 740Z',COAT); pk=f'<rect x="-262" y="1098" width="92" height="36" rx="12" fill="{LITE}"/>'
    lapel=P('M-196 722L-140 740L-102 868V1056L-174 890L-150 846L-192 806Q-174 780 -196 722Z',LITE)
    side=both(coat+pk+lapel)
    pocket=(f'<rect x="193" y="860" width="27" height="70" rx="12" fill="{BOW}"/><rect x="232" y="868" width="25" height="66" rx="11" fill="{GOLD}"/>' if pens else '')+f'<path d="M172 914H276V990Q276 1016 250 1016H198Q172 1016 172 990Z" fill="{LITE}"/>'
    return shirt+belt+side+(pocket if pens else '')
def glass(x,y,handle=True):
    leaf=lambda cx,cy,r,s=1:f'<g transform="translate({cx} {cy}) rotate({r}) scale({s})"><path d="M0 26C-20 8 -14 -14 0 -28C14 -14 20 8 0 26Z" fill="#82B935"/><path d="M0 22V-16" stroke="#5E8F2A" stroke-width="4" stroke-linecap="round"/></g>'
    s=f'<g transform="translate({x} {y})">'
    s+=L('M44 -176c-20 -24 18 -34 0 -62','#FFFFFF',11,'class="sm"')
    s+=''.join(f'<path d="M{a} -92C{a-26} -118 {a-16} -146 {a+2} -160C{a+22} -142 {a+26} -116 {a} -92Z" fill="{c}" transform="rotate({r} {a} -92)"/>' for a,r,c in((24,-26,'#82B935'),(48,24,'#82B935'),(36,0,'#5E8F2A')))
    s+=P('M-98 -112H98L90 72Q88 104 58 104H-58Q-88 104 -90 72Z','#E3ECF3')
    s+=P('M-80 -62H80L74 62Q72 80 54 80H-54Q-72 80 -74 62Z','#A93E1E')+P('M-77 14Q-40 0 0 10T77 4L74 62Q72 80 54 80H-54Q-72 80 -74 62Z','#DF6532')
    s+=''.join(f'<path d="M{a} 40V70" stroke="#A93E1E" stroke-width="5" stroke-linecap="round" opacity=".55"/>' for a in(-48,-24,0,24,48))
    s+=leaf(-34,2,52,.95)+leaf(24,-18,18,.95)+f'<rect x="-104" y="-116" width="208" height="14" rx="7" fill="#C6D5E1"/>'+L('M-82 -84L-78 26','#FFFFFF',9)+'</g>'
    return s
def fingers(pts,w=46): return ''.join(L(f'M{a} {b}L{c} {d}',SKIN,w) for a,b,c,d in pts)
def openhand(x,y,r,s=1,m=1):
    """a clean open hand: palm plus four rounded fingers"""
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s*m} {s})"><ellipse cx="0" cy="-54" rx="62" ry="60" fill="{SKIN}"/>'+fingers([(-34,-80,-54,-142),(2,-90,2,-162),(36,-80,56,-140)],45)+L('M44 -36L92 -72',SKIN,43)+P('M-42 -30H42L36 16H-36Z',SKIN)+L('M-14 -40q18 -14 36 4',NOSE,7)+'</g>'
def fist(x,y,r,m=1):
    return f'<g transform="translate({x} {y}) rotate({r}) scale({m} 1)"><rect x="-78" y="-146" width="156" height="146" rx="62" fill="{SKIN}"/>'+L('M-44 -112Q-46 -84 -20 -80M-8 -124Q-12 -92 14 -84M30 -116Q26 -90 48 -82',NOSE,10)+L('M-50 -44Q0 -66 46 -40',NOSE,10)+'</g>'
def cuff(x,y,r,w=118): return f'<rect x="{-w/2}" y="-16" width="{w}" height="32" rx="12" fill="{LITE}" transform="translate({x} {y}) rotate({r})"/>'

# ---------- arms ----------
def arm(d,w=132,c=None): return L(d,c or SLEEVE,w)
def grip(x,y):
    """right hand round the mug handle: four stacked fingers in front of the handle"""
    return (f'<g transform="translate({x} {y})">'+L('M-88 -56H-128Q-150 -56 -150 -34V34Q-150 58 -128 58H-88','#D3DEE6',20)
      +f'<rect x="-206" y="-74" width="86" height="150" rx="42" fill="{SKIN}"/>'+fingers([(-160,-46,-112,-50),(-156,-10,-104,-12),(-156,26,-106,26),(-160,60,-114,60)],38)+L('M-116 -31H-140M-110 7H-140M-114 43H-140',NOSE,6)+'</g>')
def wrap(m=1):
    """a hand wrapped round the front of the glass"""
    return f'<g transform="scale({m} 1)"><rect x="-10" y="-76" width="120" height="152" rx="56" fill="{SKIN}"/>'+fingers([(40,-52,-34,-56),(40,-16,-44,-18),(40,20,-42,20),(40,54,-30,56)],40)+L('M-36 -37H6M-42 1H4M-36 38H6',NOSE,6)+'</g>'
def at(x,y,s,r=0): return f'<g transform="translate({x} {y}) rotate({r})">{s}</g>'
def pose(k):
    h=lambda e:head(e,False)+bow()
    vb={'tea':(-376,-10,752,1512),'explain':(-650,-10,1318,1512),'think':(-424,-22,940,1524),'wow':(-606,-10,1212,1512),'gotit':(-576,-10,1152,1512),'trap':(-376,-10,752,1512),'wave':(-664,-10,1332,1512)}[k]
    mug=grip(548,892)+glass(548,892)
    rightarm=arm('M214 806Q310 822 352 886',138)+arm('M214 880Q300 930 340 930',90)+at(364,900,cuff(0,0,84,138))
    if k=='explain':
        hand=at(-446,972,openhand(0,0,0,1.12),-122)
        b=arm('M-222 808Q-300 900 -416 962')
        return svg(vb,b+hand+at(-446,972,cuff(0,0,58,136))+rightarm+legs()+torso()+mug+h('happy'))
    if k=='wave':
        b=arm('M-214 800Q-400 826 -470 690')+at(-484,656,cuff(0,0,-22,134))
        wv=f'<g class="wv">{at(-496,626,openhand(0,0,0,1.12),-20)}</g>'
        return svg(vb,b+wv+rightarm+legs()+torso()+mug+h('wink'))
    if k=='wow':
        b=both(arm('M-222 808Q-392 910 -446 726')+at(-452,692,cuff(0,0,-12,134))+at(-458,660,openhand(0,0,0,1.12),-12))
        burst=both(''.join(L(d,BOW,20) for d in('M-424 262L-376 290','M-470 404H-412','M-368 142L-334 184')))
        return svg(vb,b+legs()+torso()+h('wow')+burst)
    if k=='gotit':
        b=both(arm('M-214 800Q-420 890 -452 720')+at(-456,688,cuff(0,0,-10,134))+at(-460,672,fist(0,0,0),-10))
        return svg(vb,b+legs('jump')+torso('jump')+h('laugh'))
    if k=='tea':
        # both forearms come in front of the coat and meet round the glass
        f=both(P('M-168 890L-322 962Q-300 1056 -150 1052Z',LITE)+P('M-340 900Q-344 1036 -240 1040L-146 1036V896L-206 900Q-232 900 -236 850Z',SLEEVE)+at(-150,966,cuff(0,0,90,152)))
        g=both(L('M-296 1064Q-250 1084 -150 1076',LITE,14)+P('M-186 716C-290 736 -346 830 -346 940Q-346 1072 -232 1072H-146V912H-190Q-214 912 -214 880L-196 800Z',SLEEVE)+at(-150,992,cuff(0,0,90,164)))
        return svg(vb,legs()+torso(pens=False)+g+h('tea')+glass(0,990)+at(86,994,wrap(1))+at(-86,994,wrap(-1)))
    if k=='trap':
        back=both(P('M-196 724C-296 744 -346 830 -346 930Q-346 1022 -262 1022L-196 900Z',SLEEVE))
        fr=L('M262 938Q250 1000 -110 948',LITE,136)+L('M262 926Q250 988 -110 936',SLEEVE,126)+at(-150,926,cuff(0,0,98,130))+at(-178,920,'<g transform="scale(.9)">'+wrap(-1)+'</g>',8)
        fr2=L('M-262 944Q-240 1014 130 930',LITE,136)+L('M-262 930Q-240 1000 130 916',SLEEVE,126)+at(150,908,cuff(0,0,78,130))+at(196,896,'<g transform="scale(.9)">'+f'<rect x="-46" y="-62" width="116" height="124" rx="54" fill="{SKIN}"/>'+fingers([(30,-38,92,-46),(34,-8,102,-14),(34,22,98,18)],38)+L('M94 -29H52M100 3H54',NOSE,6)+'</g>',-10)
        return svg(vb,back+legs()+torso(pens=False)+fr+fr2+h('glare'))
    if k=='think':
        down=P('M196 730C300 760 350 900 372 1080Q376 1106 350 1112L268 1120L200 900Z',SLEEVE); 
        dh=f'<rect x="262" y="1080" width="100" height="164" rx="50" fill="{SKIN}"/>'+L('M296 1150V1206',NOSE,7); 
        up=L('M-250 830Q-420 1010 -236 900L-190 852',LITE,140)+L('M-246 818Q-400 1000 -230 884L-196 842',SLEEVE,132)+at(-178,820,cuff(0,0,46,140))
        hand=at(-140,776,f'<rect x="-64" y="-70" width="128" height="132" rx="54" fill="{SKIN}"/>'+L('M-22 -40L-34 -112',SKIN,48)+L('M10 -34L128 -62',SKIN,46)+L('M22 0H62M22 34H56',NOSE,7))
        hd=head('think',False)
        cl=''.join(f'<ellipse class="tw" cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{LITE}"/>' for x,y,a,c in[(398,296,22,18),(434,222,34,28),(424,92,82,66)])
        return svg(vb,dh+down+at(0,0,cuff(312,1092,-6,112))+legs()+torso()+f'<g transform="rotate(7 0 720)">{hd}</g>'+bow(836,-10)+up+hand+cl)
EXTRA='.wv{transform-box:fill-box;transform-origin:50% 100%;animation:wv 1.1s ease-in-out infinite}@keyframes wv{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(11deg)}}'
def svg(vb,s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,vb))}">{ANIM.replace("@media",EXTRA+"@media",1)}{DEFS}{s}</svg>'
FACES='happy talk laugh wow wink think confused sweat glare sad starry tea'.split()
POSES='tea explain think wow gotit trap wave'.split()
if __name__=='__main__':
    import os
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mint-source')
    for e in FACES: open(f'{d}/faces/{e}.svg','w').write(face(e))
    for k in POSES: open(f'{d}/poses/{k}.svg','w').write(pose(k))

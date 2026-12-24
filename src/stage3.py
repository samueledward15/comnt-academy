"""Stage 3 pages: social, video, print, app components, subjects. Loaded by build.py and uses its helpers.
Every template is one SVG with live text. site.js re-wraps the text while the reader types and exports PNG or SVG."""
MINTSRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'mint-source')
FONT={'p':("Lalezar",400),'b':("Baloo Bhaijaan 2",800),'t':("DM Sans, IBM Plex Sans Arabic",500),'tb':("DM Sans, IBM Plex Sans Arabic",700)}
NV,MI,DP,MC_,PA,CE,SK,CI=H['navy'],H['mint'],H['mint-deep'],H['mint-cream'],H['paper'],H['cream'],H['sky'],H['cinnamon']
class Tpl:
    """x is written for the Arabic layout (text on the right); English is mirrored automatically."""
    def __init__(s,key,w,h,ground,name,use,scale=1):
        s.k,s.w,s.h,s.name,s.use,s.scale=key,w,h,name,use,scale; s.o=[]; s.e=[]
        if ground: s.o.append(f'<rect width="{w}" height="{h}" fill="{ground}"/>')
    def fx(s,x,w=0): return x if LANG=='ar' else s.w-x-w
    def raw(s,x): s.o.append(x); return s
    def rect(s,x,y,w,h,fill,r=0,sw=0,st=NV): return s.raw(f'<rect x="{s.fx(x,w)}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'+(f' stroke="{st}" stroke-width="{sw}"' if sw else '')+'/>')
    def leaf(s,x,y,w,fill,rot=0,sw=0,dots=''):
        k=w/102; X=s.fx(x,w); st=f' stroke="{NV}" stroke-width="{sw/k:.2f}" stroke-linejoin="round"' if sw else ''
        return s.raw(f'<g transform="translate({X} {y}) rotate({rot} {w/2} {w*.47:.0f}) scale({k:.4f}) translate(0 -7)">'+(f'<g{st}><path d="{logos.TAIL}"/><path d="{logos.LEAF}"/></g>' if sw else '')+f'<g fill="{fill}"><path d="{logos.LEAF}"/><path d="{logos.TAIL}"/></g>'+(''.join(f'<circle cx="{c}" cy="53" r="6.4" fill="{dots}"/>' for c in(30.9,45.9,60.9)) if dots else '')+'</g>')
    def mint(s,kind,n,x,y,h):
        t=open(f'{MINTSRC}/{kind}/{n}.svg').read(); vb=[float(v) for v in re.search(r'viewBox="([^"]+)"',t).group(1).split()]
        t=re.sub(r'<style>.*?</style>','',t,flags=re.S); t=re.sub(r'<g class="eb">.*?</g>','',t); t=re.sub(r'<g class="m2">.*?</g>','',t); t=re.sub(r' class="[^"]*"','',t)
        b=re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1); w=h*vb[2]/vb[3]; i=f'{s.k}{len(s.o)}'
        b=re.sub(r'id="(\w+)"',rf'id="{i}\1"',b); b=re.sub(r'url\(#(\w+)\)',rf'url(#{i}\1)',b)
        return s.raw(f'<svg x="{s.fx(x,w):.0f}" y="{y}" width="{w:.0f}" height="{h}" viewBox="{" ".join(map(str,vb))}">{b}</svg>')
    def logo(s,n,x,y,h,al='l'):
        t=open(f'{P}/assets/logo/comnt-{n}.svg').read(); vb=[float(v) for v in re.search(r'viewBox="([^"]+)"',t).group(1).split()]; w=h*vb[2]/vb[3]
        b=re.sub(r'<title>.*?</title>','',re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1)); x=x-w if al=='r' else x-w/2 if al=='c' else x
        return s.raw(f'<svg x="{s.fx(x,w):.0f}" y="{y}" width="{w:.0f}" height="{h}" viewBox="{" ".join(map(str,vb))}">{b}</svg>')
    def scene(s,n,x,y,w,h,leafed=False,edge=NV):
        b=re.search(r'<svg[^>]*>(.*)</svg>',re.sub(r' (class|style)="[^"]*"','',A.svg(n)),re.S).group(1); X=s.fx(x,w); i=f'c{s.k}'
        if leafed:
            k=w/102; hh=k*96; bg=re.search(r'fill="(#[0-9A-F]{6})"',b).group(1)
            return s.raw(f'<clipPath id="{i}">'+''.join(f'<path transform="translate({X} {y}) scale({k:.4f}) translate(0 -7)" d="{d}"/>' for d in(logos.LEAF,logos.TAIL))+'</clipPath>'
              +f'<g transform="translate({X} {y}) scale({k:.4f}) translate(0 -7)" fill="{bg}" stroke="{edge}" stroke-width="{16/k:.2f}" stroke-linejoin="round"><path d="{logos.TAIL}"/><path d="{logos.LEAF}"/><path d="{logos.TAIL}" stroke="none"/></g><g clip-path="url(#{i})"><rect x="{X}" y="{y}" width="{w}" height="{hh:.0f}" fill="{bg}"/><svg x="{X-w*.08:.0f}" y="{y}" width="{w*1.16:.0f}" height="{hh:.0f}" viewBox="0 0 400 300">{b}</svg></g>')
        return s.raw(f'<svg x="{X}" y="{y}" width="{w}" height="{h}" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice">{b}</svg>')
    def text(s,key,label,ar,en,x,y,size,w,font='p',fill=NV,an='start',mx=3,lh=1.12,va='m',one=None):
        """x: right edge (start) or centre. y: centre of the block, or its top with va='t'. '|' marks line breaks."""
        t=T(ar,en); f=font
        if LANG=='en' and font=='p': f='b'; size=round(size*.84); lh=max(lh*.96,1.0)
        fam,wt=FONT[f]; ln=t.split('|'); X=x if LANG=='ar' else s.w-x
        a={'x':X,'y':y,'size':size,'w':w,'an':an,'mx':mx,'lh':round(lh,3),'va':va,'fam':fam,'wt':wt}
        css="'Baloo Bhaijaan 2'" if 'Baloo' in fam else "'DM Sans','IBM Plex Sans Arabic'" if 'DM' in fam else fam
        st=y+size*.8 if va=='t' else y-(len(ln)-1)*size*lh/2+size*.34
        g=f'<g data-t="{key}" data-o="{escape(json.dumps(a),quote=True)}" font-family="{css}" font-weight="{wt}" font-size="{size}" fill="{fill}" text-anchor="{an if an!="start" else "start"}" direction="{T("rtl","ltr")}">'+''.join(f'<text x="{X}" y="{st+i*size*lh:.1f}">{escape(l)}</text>' for i,l in enumerate(ln))+'</g>'
        if label: s.e.append((key,label,t.replace('|',' ')))
        return s.raw(g)
    def url(s,x,y,fill=NV,size=34,an='start'):
        X=s.fx(x); a={'start':T('end','start'),'middle':'middle','end':T('start','end')}[an]
        return s.raw(f'<text x="{X}" y="{y}" font-family="DM Sans" font-weight="700" font-size="{size}" fill="{fill}" text-anchor="{a}" direction="ltr">comnt.samueledward.com</text>')
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" role="img" aria-label="{escape(s.name)}">{"".join(s.o)}</svg>'
    def card(s,ground='white',cls='',pdf=''):
        u_=f'comnt-{s.k}-{LANG}'
        inp=''.join(f'<label><span>{l}</span><input type="text" data-k="{k}" value="{escape(v,quote=True)}" maxlength="90" dir="auto" autocomplete="off"></label>' for k,l,v in s.e)
        return f'<div class="box tp {cls}" data-name="{u_}" data-scale="{s.scale}"><div class="tp__s on-{ground}">{s.svg()}</div><div class="cap"><strong>{s.name}</strong><p>{s.use} <bdi class="ltr" style="white-space:nowrap">{s.w*s.scale} × {s.h*s.scale}</bdi></p>{f"<div class=tp__f>{inp}</div>" if inp else ""}<div class="acts"><button class="btn btn--m" type="button" data-png>{T("نزّل صورة","Get PNG")}</button><button class="btn" type="button" data-svg>SVG</button>{f"<a class=btn href={pdf} download>PDF</a>" if pdf else ""}</div></div></div>'
L_=dict(q=('السؤال','Question'),h=('العنوان','Title'),s=('السطر الصغير','Small line'),f=('المعلومة','Fact'),n=('الرقم','Number'),name=('الاسم','Name'),b=('الكلام','Text'))
def lb(k): return T(*L_[k])

# ---------- social templates ----------
def t_question():
    t=Tpl('post-question',1080,1350,MI,T('بوست سؤال','Question post'),T('سؤال واحد، والإجابة في الكومنتات.','One question, answered in the comments.'))
    t.leaf(-190,1010,420,CE,-14); t.leaf(860,-90,330,SK,18)
    t.leaf(70,70,960,PA,0,14)
    t.text('q',lb('q'),'هي السمكة|بتعطش؟','Do fish|get thirsty?',545,520,142,560,an='middle',mx=3,lh=1.06)
    t.mint('faces','think',20,820,540); t.logo('horizontal-on-mint',1010,1120,112,'r'); return t.url(1010,1284)
def t_fact():
    t=Tpl('post-fact',1080,1350,NV,T('بوست في الخمسينة','In a Khamseena post'),T('معلومة صغيرة وطعمها كبير.','A small fact with a big taste.'))
    t.leaf(-230,760,820,MI,-10); t.leaf(-70,90,210,SK,-14)
    t.text('s','', 'في الخمسينة','In a Khamseena',1000,150,86,800,fill=MI,mx=1)
    t.text('f',lb('f'),'الموز فيه|إشعاع! بس|متقلقش منه.','Bananas are|radioactive!|A tiny bit.',1000,450,140,900,fill=PA,mx=4,lh=1.08)
    t.mint('poses','wow',30,770,640); t.logo('horizontal-reverse',1000,1120,112,'r'); return t.url(1000,1284,PA)
def t_lesson():
    t=Tpl('post-lesson',1080,1350,PA,T('بوست درس جديد','New lesson post'),T('الرسمة فوق، والعنوان تحت.','Drawing on top, title below.'))
    t.scene('throw',0,0,1080,700); t.rect(0,694,1080,12,NV)
    t.rect(660,760,350,92,MI,46,6); t.text('n',lb('n'),'الدرس الأول','Lesson one',835,806,46,300,'tb',an='middle',mx=1)
    t.text('h',lb('h'),'المقذوفات:|هتقع فين؟','Projectiles:|where will it land?',1010,1010,138,940,mx=2,lh=1.06)
    t.text('s',lb('s'),'فيزياء تانية ثانوي','Physics, Grade 11',1010,1245,44,560,'t',mx=1); return t.logo('horizontal-color',70,1190,100)
def t_slide():
    t=Tpl('carousel-slide',1080,1350,CE,T('شريحة كاروسيل','Carousel slide'),T('فكرة واحدة في الشريحة.','One idea per slide.'))
    t.leaf(-120,-110,430,SK,-12)
    t.text('n',lb('n'),'1','1',1000,230,300,300,'b',fill=DP,mx=1)
    t.text('h',lb('h'),'ارسم المتجهات|الأول','Draw the|vectors first',1000,545,122,900,mx=2,lh=1.08)
    t.text('b',lb('b'),'سهم لكل قوة، وطوله على قد|مقدارها. قبل أي قانون.','One arrow per force, as long as|the force is strong. Formulas later.',1000,790,52,880,'t',mx=5,lh=1.5)
    t.logo('horizontal-color',1000,1190,92,'r')
    for i in range(4): t.raw(f'<circle cx="{t.fx(90+i*46)}" cy="1240" r="13" fill="{NV if i==3 else CE}" stroke="{NV}" stroke-width="5"/>')
    return t
def t_end():
    t=Tpl('carousel-end',1080,1350,SK,T('آخر شريحة','Last slide'),T('بتقفل بيها أي كاروسيل.','Closes any carousel.'))
    t.leaf(780,930,520,MI,12); t.leaf(-90,-60,300,PA,-14)
    t.text('h',lb('h'),'سيب كومنت!','Leave a|Comment!',540,300,190,960,an='middle',mx=2,lh=1.02)
    t.text('s',lb('s'),'أنهي خطوة كانت أصعب؟','Which step was hardest?',540,500,56,900,'tb',an='middle',mx=2)
    t.mint('poses','wave',150,600,1000); return t.rect(0,1230,1080,120,NV).logo('horizontal-reverse',1010,1252,76,'r').url(70,1304,PA,an='end')
def t_storyq():
    t=Tpl('story-question',1080,1920,MI,T('ستوري سؤال','Question story'),T('حط ستيكر الأسئلة مكان المستطيل.','Drop the question sticker on the box.'))
    t.leaf(-170,-60,440,PA,-12); t.leaf(-160,1130,460,SK,-12)
    t.text('q',lb('q'),'إيه أغرب|سؤال في|دماغك؟','What’s the|weirdest question|in your head?',990,590,180,900,mx=3,lh=1.04)
    t.rect(150,900,780,250,PA,56,12); t.text('s','','مكان الستيكر','Sticker goes here',540,1025,46,600,'t',fill='#4A5D80',an='middle',mx=1)
    t.mint('poses','explain',60,1200,740); return t.logo('mark-on-mint',930,1450,150,'c')
def t_storyl():
    t=Tpl('story-lesson',1080,1920,PA,T('ستوري درس','Lesson story'),T('المشهد من جوّه الورقة.','A scene inside the leaf.'))
    t.leaf(-200,1560,560,CE,-10); t.leaf(830,1560,330,SK,14); t.scene('space',90,270,900,0,True)
    t.text('h',lb('h'),'القمر مش|بيقع ليه؟','Why doesn’t|the Moon fall?',540,1290,172,940,an='middle',mx=2,lh=1.04)
    return t.logo('primary-color',540,1500,170,'c')
def t_yt():
    t=Tpl('cover-youtube',2560,1440,MI,T('غلاف يوتيوب','YouTube cover'),T('اللوجو والجملة في النص، في المساحة اللي بتبان على الموبايل.','Logo and tagline sit in the middle, the part phones show.'))
    for x,y,w,c,r in[(-180,-140,820,PA,-12),(2010,820,860,NV,10),(700,-190,420,NV,16),(1880,-60,460,SK,18),(120,980,520,SK,14),(1100,1140,400,CE,-14)]: t.leaf(x,y,w,c,r)
    t.logo('bilingual-on-mint',1280,565,190,'c'); return t.text('h',lb('h'),'ورقة صغيرة.. أثر كبير.','Small leaf. Big flavor.',1280,850,104,1500,an='middle',mx=1)
def t_fb():
    t=Tpl('cover-facebook',1640,720,NV,T('غلاف فيسبوك','Facebook cover'),T('سيب الركن اللي تحت لصورة البروفايل.','Keep the lower corner clear for the profile picture.'))
    t.leaf(-170,-120,900,MI,-8); t.leaf(700,560,260,SK,14); t.mint('poses','tea',180,90,680)
    t.text('h',lb('h'),'جهّز الشاي|وتعالى نبدأ!','Grab your tea,|let’s start!',1560,290,142,800,fill=PA,mx=2,lh=1.06); return t.logo('horizontal-reverse',1560,480,96,'r')
def t_avatar():
    t=Tpl('avatar',1000,1000,NV,T('صورة البروفايل','Profile picture'),T('العلامة في النص، عشان القص الدايرة.','The mark is centered for the round crop.'))
    X=205; return t.raw(f'<g transform="translate({X} 225) scale(5.78) translate(0 -7)"><path d="{logos.LEAF}" fill="{MI}"/><path d="{logos.TAIL}" fill="{MI}"/>'+''.join(f'<circle cx="{c}" cy="53" r="6.4" fill="{PA}"/>' for c in(30.9,45.9,60.9))+'</g>')
SOCIAL=[t_question,t_fact,t_lesson,t_slide,t_end,t_storyq,t_storyl,t_yt,t_fb,t_avatar]
# ---------- video templates ----------
def t_thumb1():
    t=Tpl('thumb-face',1280,720,MI,T('صورة مصغّرة بوش','Thumbnail with a face'),T('للأسئلة والمعلومات الغريبة.','For questions and strange facts.'))
    t.leaf(-160,-60,760,PA,-8); t.mint('faces','wow',-20,130,610)
    t.text('h',lb('h'),'بنطفو|ليه؟','Why do|we float?',1220,370,250,620,mx=2,lh=.98); return t.logo('mark-on-mint',1220,40,86,'r')
def t_thumb2():
    t=Tpl('thumb-scene',1280,720,NV,T('صورة مصغّرة بمشهد','Thumbnail with a scene'),T('للدروس. غيّر الكلام لحد 4 كلمات.','For lessons. Four words at most.'))
    t.scene('bridge',20,70,590,0,True,PA); t.text('h',lb('h'),'الكوبري|واقف إزاي؟','How bridges|stand up',1230,300,170,610,fill=PA,mx=2,lh=1.02)
    t.rect(930,520,300,84,MI,42); return t.text('n',lb('n'),'الدرس 2','Lesson 2',1080,562,46,260,'tb',an='middle',mx=1)
def t_title():
    t=Tpl('video-title',1920,1080,SK,T('كارت بداية الدرس','Lesson title card'),T('3 ثواني في أول الفيديو.','Three seconds at the start.'))
    t.leaf(-190,-120,1000,MI,-8); t.leaf(1560,820,420,PA,12); t.mint('poses','explain',110,120,980)
    t.text('n',lb('n'),'الدرس الأول','Lesson one',1810,290,74,700,'tb',mx=1); t.text('h',lb('h'),'التيار|الكهربي','Electric|current',1810,560,220,860,mx=3,lh=1.02); return t.logo('horizontal-mono-navy',1810,860,100,'r')
def t_lower():
    t=Tpl('lower-third',1920,1080,'',T('شريط الاسم','Name bar'),T('خلفية شفافة، فوق الفيديو. 5 ثواني.','Clear background, over the video. Five seconds.'))
    t.rect(1010,836,800,168,PA,84,8); t.leaf(1600,770,250,MI,0,8,PA)
    t.text('name',lb('name'),'دكتور نعناع','Dr. Mint',1570,892,68,500,'b',mx=1); return t.text('s',lb('s'),'فيزياء تانية ثانوي','Physics, Grade 11',1570,958,36,500,'t',mx=1)
def t_ask():
    t=Tpl('comment-prompt',1920,1080,'',T('سيب كومنت','Leave a Comment'),T('خلفية شفافة. تظهر وقت السؤال.','Clear background. Shows while you ask.'))
    t.leaf(60,440,600,PA,0,10); t.text('q',lb('q'),'سيب|كومنت!','Leave a|Comment!',355,728,104,330,an='middle',mx=3,lh=1.02); t.leaf(560,860,150,MI,14,8); return t
def t_endscreen():
    t=Tpl('end-screen',1920,1080,NV,T('شاشة النهاية','End screen'),T('المستطيل للفيديو الجاي، والدايرة للاشتراك.','The box is for the next video, the circle for subscribe.'))
    t.leaf(-200,600,760,MI,-10); t.leaf(1640,-110,420,SK,14); t.text('h',lb('h'),'الكوباية الجاية','The next glass',1210,170,130,1000,fill=PA,an='middle',mx=1)
    t.rect(790,300,840,472,'#2C4470',36,8,PA); t.raw(f'<circle cx="{t.fx(420)}" cy="430" r="150" fill="#2C4470" stroke="{PA}" stroke-width="8"/>'); t.mint('faces','wink',90,650,460); return t.logo('horizontal-reverse',1630,860,110,'r')
VIDEO=[t_thumb1,t_thumb2,t_title,t_endscreen,t_lower,t_ask]
# ---------- print templates ----------
def t_cert():
    t=Tpl('certificate',1754,1240,PA,T('شهادة','Certificate'),T('A4 بالعرض.','A4 landscape.'),2)
    t.leaf(-240,-190,760,MI,-12); t.leaf(1420,960,540,SK,10); t.leaf(330,-110,230,NV,20)
    t.rect(46,46,1662,1148,'none',46,6); t.logo('primary-color',1610,110,130,'r')
    t.text('a','','شهادة تقدير','Certificate',1610,390,150,900,mx=1); t.text('b','','كومنت أكاديمي بتفتخر بـ','Comnt Academy is proud of',1610,525,42,900,'t',mx=1)
    t.text('name',lb('name'),'اسم الطالب','Student name',1610,640,104,940,'b',fill=DP,mx=1); t.raw(f'<path d="M{t.fx(1610)} 710H{t.fx(700)}" stroke="{NV}" stroke-width="5" stroke-linecap="round"/>')
    t.text('s',lb('b'),'خلّص كورس فيزياء تانية ثانوي|وساعد زمايله في الكومنتات.','Finished Physics, Grade 11, and|helped classmates in the comments.',1610,765,42,900,'t',mx=3,lh=1.5,va='t')
    for x,ar,en in((1610,'التاريخ','Date'),(1150,'المدرّس','Teacher')):
        t.raw(f'<path d="M{t.fx(x)} 1030H{t.fx(x-360)}" stroke="{NV}" stroke-width="4" stroke-linecap="round"/>'); t.text('d'+str(x),'',ar,en,x,1070,34,300,'t',mx=1)
    return t.mint('poses','gotit',50,440,740)
def t_sheet():
    t=Tpl('worksheet',1240,1754,'#FFFFFF',T('ورقة عمل','Worksheet'),T('A4 بالطول. اطبعها أبيض وأسود عادي.','A4 portrait. Prints fine in black and white.'),2)
    t.rect(0,0,1240,250,CE); t.rect(0,246,1240,6,NV); t.logo('primary-color',1160,60,120,'r'); t.mint('faces','happy',60,46,204)
    t.text('h',lb('h'),'قانون أوم','Ohm’s law',1160,345,92,760,mx=1); t.text('s','','الاسم','Name',560,345,36,150,'t',mx=1); t.raw(f'<path d="M{t.fx(440)} 362H{t.fx(80)}" stroke="{NV}" stroke-width="3" stroke-linecap="round"/>')
    y=460
    for i,(a,e,n) in enumerate([('احسب شدة التيار لو الجهد \u206612 V\u2069 والمقاومة \u20664 Ω\u2069.','Find the current if V = 12 V and R = 4 Ω.',4),('لو ضاعفت المقاومة، التيار يحصل له إيه؟ وليه؟','If you double the resistance, what happens to the current? Why?',4)],1):
        t.raw(f'<circle cx="{t.fx(1132)}" cy="{y}" r="30" fill="{NV}"/>'); t.raw(f'<text x="{t.fx(1132)}" y="{y+13}" text-anchor="middle" font-family="DM Sans" font-weight="700" font-size="36" fill="{PA}">{i}</text>')
        t.text(f'q{i}',T(f'سؤال {i}',f'Question {i}'),a,e,1080,y,36,980,'tb',mx=1)
        for k in range(n): t.raw(f'<path d="M{t.fx(1160)} {y+105+k*62}H{t.fx(80)}" stroke="{SK}" stroke-width="3" stroke-linecap="round"/>')
        y+=430
    t.rect(80,1330,1080,250,CE,40,5); t.text('t','','فخ امتحان!','Exam Trap!',1110,1395,60,600,mx=1); t.text('b',lb('b'),'لو المقاومة بالكيلو أوم، حوّلها لأوم|قبل ما تعوّض في القانون.','If the resistance is in kilo-ohms,|turn it into ohms before you substitute.',1110,1490,36,780,'t',mx=3,lh=1.5); t.mint('faces','glare',110,1366,210)
    t.url(80,1690,size=28,an='end'); return t.text('z','','سيب كومنت لو وقفت في حاجة.','Stuck? Leave a comment.',1160,1680,30,560,'t',mx=1)
def t_card1():
    t=Tpl('card-front',1063,650,PA,T('كارت: الوش','Card: front'),T('90 × 55 مم.','90 × 55 mm.'))
    t.leaf(-150,300,520,MI,-10); t.logo('primary-color',985,75,125,'r'); t.text('name',lb('name'),'الاسم هنا','Your name',985,345,84,640,'b',mx=1); t.text('s',lb('s'),'مدرّس فيزياء','Physics teacher',985,425,38,600,'t',mx=1); return t.raw(f'<text x="{t.fx(985)}" y="565" font-family="DM Sans" font-weight="700" font-size="34" fill="{NV}" text-anchor="{T("end","start")}" direction="ltr">comnt.samueledward.com</text>')
def t_card2():
    t=Tpl('card-back',1063,650,MI,T('كارت: الضهر','Card: back'),T('90 × 55 مم.','90 × 55 mm.'))
    t.leaf(-90,-70,330,PA,-12); t.leaf(800,420,360,SK,10); t.leaf(860,-60,170,NV,16); t.leaf(90,500,170,NV,14); return t.logo('stacked-on-mint',531,165,320,'c')
def t_stick():
    t=Tpl('stickers',1240,1240,SK,T('ورقة ستيكرز','Sticker sheet'),T('قص حوالين الحد الأبيض.','Cut along the white edge.'),2)
    def say(x,y,w,bg,key,ar,en,fill=NV,sz=80):
        k=w/102; t.raw(f'<g transform="translate({t.fx(x,w)} {y}) scale({k:.3f}) translate(0 -7)" stroke="#fff" stroke-width="{40/k:.2f}" stroke-linejoin="round" fill="#fff"><path d="{logos.LEAF}"/><path d="{logos.TAIL}"/></g>'); t.leaf(x,y,w,bg)
        t.text(key,ar.replace('|',' ') if LANG=='ar' else en.replace('|',' '),ar,en,x+w*(.52 if LANG=='ar' else .48),y+w*.45,sz,w*.54,an='middle',mx=3,lh=1.02,fill=fill)
    say(650,60,520,MI,'a','كده إنت|فهمتها!','You|got it!',sz=96); say(70,470,480,NV,'b','سيب|كومنت!','Leave a|Comment!',PA,88); say(690,690,480,PA,'c','جهّز|الشاي','Grab|your tea',sz=100)
    X=t.fx(290); t.raw(f'<circle cx="{X}" cy="255" r="195" fill="{CE}" stroke="#fff" stroke-width="20"/><clipPath id="stk"><circle cx="{X}" cy="255" r="185"/></clipPath><g clip-path="url(#stk)">'); t.mint('faces','laugh',90,100,370); t.raw('</g>')
    X=t.fx(350); t.raw(f'<circle cx="{X}" cy="1060" r="140" fill="{CE}" stroke="#fff" stroke-width="20"/>'); return t.logo('mark-color',350,975,166,'c')
PRINT=[t_cert,t_sheet,t_card1,t_card2,t_stick]
# ---------- subject covers ----------
SUBJ=[('physics-2','فيزياء','تانية ثانوي','Physics','Grade 11',SK,'sky','throw','أول درس:|المتجهات','First lesson:|vectors',MI,NV,'mono-navy'),
 ('physics-3','فيزياء','تالتة ثانوي','Physics','Grade 12',NV,'navy','space','المجال|المغناطيسي','The magnetic|field',MI,PA,'reverse'),
 ('biology-3','أحياء','تالتة ثانوي','Biology','Grade 12',MI,'mint','cell','الدعامة|والحركة','Support and|movement',PA,NV,'on-mint'),
 ('statics','استاتيكا','إعدادي هندسة','Statics','Engineering, year 1',CI,'cinnamon','bridge','الـ Trusses|من الأول','Trusses from|the start',CE,PA,'mono-white'),
 ('science-5','علوم','خامسة ابتدائي','Science','Grade 5',CE,'cream','tea','الحرارة|بتمشي إزاي؟','How does|heat travel?',MI,NV,'color')]
def t_subject(r):
    k,a,ga,e,ge,bg,_,sc,ha,he,lf,ink,lg=r
    t=Tpl('cover-'+k,1600,900,bg,T(f'{a}، {ga}',f'{e}, {ge}'),T('غلاف درس أو قايمة تشغيل.','Lesson or playlist cover.')); t.leaf(800,740,330,lf,12); t.scene(sc,70,90,760,0,True,PA if ink==PA or bg==MI else NV)
    t.text('n',lb('s'),f'{a} · {ga}',f'{e} · {ge}',1510,190,56,640,'tb',fill=ink,mx=1); t.text('h',lb('h'),ha,he,1510,430,158,670,fill=ink,mx=2,lh=1.04)
    return t.logo('horizontal-'+lg,1510,690,96,'r')
def templates(): return [f() for f in SOCIAL+VIDEO+PRINT]+[t_subject(r) for r in SUBJ]

HINT=lambda: f'<p class="note" style="margin:0 0 26px">{T("اكتب كلامك في الخانة، والتصميم يتظبط لوحده. بعدها نزّله صورة جاهزة، أو SVG تعدّله في Illustrator أو Figma أو Canva.","Type your words and the design rearranges itself. Then download a finished picture, or an SVG to edit in Illustrator, Figma or Canva.")}</p>'
def pack(f,ar,en): return f'<p style="margin-top:22px"><a class="btn btn--go" href="/downloads/{f}" download>{T(ar,en)}</a></p>'
def rules(rs): return '<dl>'+''.join(f'<div class="spec spec--w"><dt><b style="font-size:23px">{T(a,b)}</b></dt><dd>{T(c,d)}</dd></div>' for a,b,c,d in rs)+'</dl>'
def table(heads,rows): return '<div class="box"><div class="scroll"><table class="tbl"><thead><tr>'+''.join(f'<th>{h}</th>' for h in heads)+'</tr></thead><tbody>'+''.join('<tr>'+''.join((f'<th scope="row">{c}</th>' if i==0 else f'<td>{c}</td>') for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div></div>'
B_=lambda s:f'<bdi class="ltr">{s}</bdi>'

def socialpage():
    c=lambda f,**k:f().card(**k)
    posts=HINT()+'<div class="tps tps--3">'+''.join(c(f) for f in SOCIAL[:5])+'</div>'+pack('comnt-social-pack.zip','حمّل كل قوالب السوشيال','Get all social templates')
    st='<div class="tps tps--3">'+c(t_storyq)+c(t_storyl)+c(t_avatar)+'</div>'; cv='<div class="tps tps--2">'+c(t_yt)+c(t_fb)+'</div>'
    mix=table([T('نوع البوست','Post type'),T('بيقول إيه','What it says'),T('في الأسبوع','Per week')],[(T('سؤال','Question'),T('حاجة الطالب يقدر يجاوبها من غير ما يفتح الكتاب.','Something a student can answer without the book.'),'2'),(T('في الخمسينة','In a Khamseena'),T('معلومة تخض، ومصدرها في الكابشن.','A surprising fact, with its source in the caption.'),'1'),(T('كاروسيل شرح','Explainer carousel'),T('مشكلة، تلات خطوات، وسؤال في الآخر.','A problem, three steps, a closing question.'),'1'),(T('درس جديد','New lesson'),T('اسم الدرس واللينك في أول كومنت.','Lesson name, link in the first comment.'),T('مع كل درس','With each lesson'))])
    cap=rules([('السطر الأول','First line','السؤال أو المعلومة نفسها، من غير «هل تعلم».','The question or the fact itself. No “Did you know”.'),('عربي وبعده إنجليزي','Arabic, then English','الشرح عربي، وسطر واحد إنجليزي في الآخر.','Arabic text, then a single English line.'),('الآخر سؤال','End with a question','جملة واحدة بتطلب كومنت. مش لايك ولا شير.','One line asking for a comment, not a like or a share.'),('الإيموجي','Emoji','في الكابشن بس، وواحدة تكفي. التصميم نفسه من غيرها.','In the caption only, and one is enough. Never in the design.')])
    return T('كل بوست كومنت بيبدأ بسؤال وبيخلص بكومنت. القوالب دي بتشتغل من هنا: اكتب، ونزّل، وانشر.','Every Comnt post opens with a question and ends with a comment. These templates work right here: type, download, post.'),[
     ('posts',T('البوستات','Posts'),T('مقاس <bdi class="ltr">4:5</bdi>، عشان ياخد أكبر مساحة في الشاشة.','4:5, the tallest shape the feed allows.'),posts),('stories',T('الستوري والبروفايل','Stories and profile'),T('سيب فوق وتحت فاضيين، عشان زراير التطبيق بتغطيهم.','Keep the top and bottom clear, because the app’s buttons cover them.'),st),
     ('covers',T('الأغلفة','Covers'),'',cv),('mix',T('ننشر إيه','What we post'),T('اقتراح للبداية. غيّره حسب اللي الطلبة بيردوا عليه.','A starting suggestion. Adjust it to what students reply to.'),mix),('caption',T('الكابشن','Captions'),'',cap)]

def videopage():
    c=lambda f,**k:f().card(**k)
    th=HINT()+'<div class="tps tps--2">'+c(t_thumb1)+c(t_thumb2)+'</div>'+f'<p class="note">{T("الركن اللي تحت على اليمين فاضي دايمًا، عشان يوتيوب بيكتب فيه مدة الفيديو.","The bottom-right corner stays empty, because YouTube prints the length there.")}</p>'
    fl=[('logo',T('اللوجو المتحرك','Logo animation'),'2.5s'),('hook',T('السؤال','The question'),'8s'),('title',T('كارت الدرس','Title card'),'3s'),('body',T('الشرح والأمثلة','Explaining and examples'),T('12 دقيقة','12 min')),('ask',T('سيب كومنت','Leave a Comment'),'10s'),('end',T('شاشة النهاية','End screen'),'15s')]
    tl='<ol class="flow">'+''.join(f'<li class="on-{g}"><b>{t}</b><span>{B_(d) if d.isascii() else d}</span></li>' for (k,t,d),g in zip(fl,('navy','mint','sky','paper','mint','navy')))+'</ol>'
    ov='<div class="tps tps--2">'+c(t_lower,ground='sky')+c(t_ask,ground='sky')+'</div>'; cards='<div class="tps tps--2">'+c(t_title)+c(t_endscreen)+'</div>'+pack('comnt-video-pack.zip','حمّل كل قوالب الفيديو','Get all video templates')
    fr=f'''<div class="box"><svg viewBox="0 0 1600 900" role="img" aria-label="{T('تقسيم شاشة الشرح','Layout of a teaching frame')}" style="width:100%;height:auto"><rect width="1600" height="900" fill="#22375C"/><rect x="70" y="70" width="1060" height="760" rx="30" fill="none" stroke="#7BB526" stroke-width="6" stroke-dasharray="18 16"/><rect x="1180" y="560" width="350" height="270" rx="30" fill="#2C4470" stroke="#FFFBF3" stroke-width="6"/><rect x="1180" y="70" width="350" height="110" rx="30" fill="none" stroke="#AECBEA" stroke-width="6" stroke-dasharray="18 16"/><g font-size="44" font-weight="700" fill="#FFFBF3" text-anchor="middle" style="font-family:var(--body)"><text x="600" y="465">{T('الشرح والكتابة','Writing and drawing')}</text><text x="1355" y="710">{T('الكاميرا','Camera')}</text><text x="1355" y="140">{T('العلامة','Logo')}</text></g></svg></div><p class="note">{T('سبورة دروس الفيزياء ليها كيت لوحدها بألوان الأقلام بتاعتها. الهوية دي بتشتغل حواليها: قبل الشرح، وبعده، وفي الصورة المصغّرة.','The physics lesson board has its own kit and pen colors. This identity works around it: before the lesson, after it, and on the thumbnail.')}</p>'''
    ex=table([T('إيه','What'),T('الإعداد','Setting')],[(T('المقاس','Size'),B_('1920 × 1080')),(T('الفيديو القصير','Short video'),B_('1080 × 1920')),(T('عدد الكادرات','Frame rate'),B_('30 fps')),(T('مكان العلامة المائية','Watermark'),T('فوق على اليمين، بارتفاع 60 بكسل. استخدم','Top right, 60 px tall. Use')+' '+B_('comnt-horizontal-mono-white')),(T('الترجمة','Subtitles'),T('سطر واحد، وكلام ورقي على كحلي.','One line, paper text on navy.'))])
    return T('الطالب لازم يعرف إنه في كومنت من أول ثانيتين، ومن الصورة المصغّرة قبل ما يدوس.','Students should know it’s Comnt within two seconds, and from the thumbnail before they click.'),[
     ('thumb',T('الصورة المصغّرة','Thumbnails'),T('من كلمتين لأربعة، ووش أو مشهد واحد.','Two to four words, with one face or one scene.'),th),('flow',T('ترتيب الفيديو','How a video runs'),T('السؤال بييجي قبل أي مقدمة طويلة.','The question comes before any long introduction.'),tl),
     ('cards',T('البداية والنهاية','Opening and closing'),'',cards),('overlays',T('فوق الفيديو','Over the video'),T('الصورتين دول بخلفية شفافة. اسحبهم على DaVinci Resolve أو OBS فوق الفيديو.','Both have a clear background. Drop them over your clip in DaVinci Resolve or OBS.'),ov),
     ('frame',T('شاشة الشرح','The teaching frame'),'',fr),('export',T('التصدير','Export'),'',ex)]

def merch():
    def lg(n,x,y,w):
        t=re.sub(r'<title>.*?</title>','',open(f'{P}/assets/logo/comnt-{n}.svg').read()); vb=re.search(r'viewBox="([^"]+)"',t).group(1); _,_,a,b=map(float,vb.split())
        return f'<svg x="{x}" y="{y}" width="{w}" height="{w*b/a:.0f}" viewBox="{vb}">'+re.search(r'<svg[^>]*>(.*)</svg>',t,re.S).group(1)+'</svg>'
    o=f'stroke="{NV}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    lf=lambda x,y,w,c,r=0:f'<g transform="translate({x} {y}) rotate({r}) scale({w/102:.3f}) translate(0 -7)" fill="{c}"><path d="{logos.LEAF}"/><path d="{logos.TAIL}"/></g>'
    S_=lambda b:f'<svg viewBox="0 0 400 360" aria-hidden="true" style="max-height:none;width:100%">{b}</svg>'
    shirt=S_(f'<path d="M140 50L62 92 88 164 122 150V322H278V150L312 164 338 92 260 50C246 80 154 80 140 50Z" fill="{NV}" {o}/><path d="M140 50C154 80 246 80 260 50" fill="none" stroke="{MI}" stroke-width="9"/>'+lg('stacked-reverse',142,140,116))
    mug=S_(f'<path d="M268 136H312Q344 136 344 170V214Q344 248 312 248H268" fill="none" stroke="{NV}" stroke-width="32"/><path d="M268 136H312Q344 136 344 170V214Q344 248 312 248H268" fill="none" stroke="{PA}" stroke-width="20"/><path d="M86 90H274V278Q274 304 248 304H112Q86 304 86 278Z" fill="{PA}" {o}/>'+lf(112,124,136,MI)+''.join(f'<circle cx="{112+c*1.333:.0f}" cy="185" r="8.5" fill="{PA}"/>' for c in(30.9,45.9,60.9)))
    bag=S_(f'<path d="M150 116V80Q150 34 200 34T250 80V116" fill="none" stroke="{NV}" stroke-width="16"/><path d="M96 112H304L320 330H80Z" fill="{CE}" {o}/><clipPath id="bg1"><path d="M96 112H304L320 330H80Z"/></clipPath><g clip-path="url(#bg1)">'+lf(150,180,240,MI,-6)+f'</g><path d="M96 112H304L320 330H80Z" fill="none" {o}/><text x="{T(286,112)}" y="172" direction="{T("rtl","ltr")}" font-size="{T(38,30)}" fill="{NV}" style="font:{T("400 38px var(--poster)","800 30px var(--brand)")}">{T("سيب كومنت!","Leave a Comment!")}</text>')
    nb=S_(f'<rect x="96" y="40" width="214" height="286" rx="18" fill="{SK}" {o}/><clipPath id="nb1"><rect x="98" y="42" width="210" height="282" rx="16"/></clipPath><g clip-path="url(#nb1)">'+lf(170,-10,170,MI,8)+lf(84,214,150,PA,-12)+lf(250,250,90,NV,10)+f'<rect x="96" y="40" width="30" height="286" fill="{NV}"/></g><rect x="96" y="40" width="214" height="286" rx="18" fill="none" {o}/><rect x="146" y="150" width="142" height="62" rx="16" fill="{PA}" {o}/>'+lg('horizontal-color',156,166,122))
    return '<div class="grid g2">'+''.join(f'<div class="box" style="display:flex;flex-direction:column"><div class="stage on-{g}" style="flex:1;padding:18px">{s}</div><div class="cap"><strong>{t}</strong><p>{d}</p></div></div>' for g,s,t,d in[('mintcream',shirt,T('تيشيرت كحلي','Navy shirt'),T('لوجو راسي على الصدر، بعرض 9 سم.','Stacked logo on the chest, 9 cm wide.')),('sky',mug,T('مج','Mug'),T('الورقة لوحدها، قدّ نص المج.','The leaf alone, half the height of the mug.')),('paper',bag,T('شنطة قماش','Tote bag'),T('لونين طباعة بس: نعناع وكحلي.','Two inks only: mint and navy.')),('cream',nb,T('كشكول','Notebook'),T('الباترن على الغلاف، والاسم في كارت ورقي.','Pattern on the cover, name on a paper label.'))])+'</div>'

def printpage():
    c=lambda f,**k:f().card(**k)
    pp=table([T('إيه','What'),T('القاعدة','Rule')],[(T('الألوان','Colors'),T('ابعت للمطبعة أرقام CMYK من صفحة الألوان، واطلب عينة الأول.','Send the CMYK values from the Colors page and ask for a proof first.')),(T('الهامش الزيادة','Bleed'),T('3 مم من كل ناحية في أي حاجة هتتقص.','3 mm on every side for anything that gets cut.')),(T('الدقة','Resolution'),B_('300 dpi')),(T('الورق','Paper'),T('مطفي، مش لامع. الألوان السادة بتبان أحسن عليه.','Matte, not glossy. Flat colors look better on it.')),(T('أقل حجم كلام','Smallest text'),T('8 نقط للكارت، و11 نقطة لأوراق الطلبة.','8 pt on cards, 11 pt on student sheets.')),(T('أبيض وأسود','Black and white'),T('استخدم اللوجو الكحلي بلون واحد.','Use the one-color navy logo.'))])
    d='/downloads/comnt-{}-'+LANG+'.pdf'
    return T('الورقة اللي في إيد الطالب بتفضل معاه أكتر من أي بوست. خليها نضيفة، وفيها مكان يكتب.','A sheet in a student’s hand outlives any post. Keep it clean, with room to write.'),[
     ('paper',T('أوراق الطلبة','Student papers'),'',HINT()+'<div class="tps tps--2 tps--mix">'+c(t_cert,pdf=d.format('certificate'))+c(t_sheet,pdf=d.format('worksheet'))+'</div>'+f'<p class="note">{T("ملف PDF بالكلام الأصلي. لو كتبت كلامك، نزّل الصورة: دقتها تكفي الطباعة.","The PDF holds the original text. If you typed your own, get the PNG: it is sharp enough to print.")}</p>'),
     ('cards',T('الكارت','Business card'),'','<div class="tps tps--2">'+c(t_card1)+c(t_card2)+'</div>'),('stickers',T('الستيكرز','Stickers'),T('حاجة الطالب يلزقها على اللابتوب أو الكشكول من غير ما يتكسف.','Something a student is happy to put on a laptop or notebook.'),'<div class="tps tps--1">'+c(t_stick)+'</div>'),
     ('merch',T('الهدايا','Merch'),T('شكل مقترح لأول مجموعة.','A suggested first set.'),merch()),('press',T('قبل المطبعة','Before you print'),'',pp+pack('comnt-print-pack.zip','حمّل كل المطبوعات','Get all print files'))]

UI=lambda k,ground,title,desc,html_,note='': f'<div class="box ui"><div class="stage on-{ground}">{html_}</div><div class="cap"><strong>{title}</strong><p>{desc}</p><div class="acts"><button class="btn" type="button" data-code>{T("انسخ الكود","Copy the code")}</button></div></div></div>'
def appspage():
    li=lambda n:ICONS['line'][n].replace('class="ci"','class="ci"') ; sp=lambda n:ICONS['spot'][n]
    leafi=LEAF('#7BB526','class="cui-leaf"')
    btns=UI('b','paper',T('الزراير','Buttons'),T('زرار أساسي واحد في الشاشة. الكلام فعل: ابدأ، جاوب، كمّل.','One main button per screen. The label is a verb: start, answer, go on.'),f'<div class="cui-row"><button class="cui-btn cui-btn--main" type="button">{T("ابدأ الدرس","Start lesson")}</button><button class="cui-btn" type="button">{T("بص على مثال","See an example")}</button><button class="cui-btn cui-btn--quiet" type="button">{T("بعدين","Later")}</button><button class="cui-btn cui-btn--main" type="button" disabled>{T("جاوب","Answer")}</button></div>')
    chips=UI('c','mintcream',T('الشرايح والتقدم','Chips and progress'),T('الشريحة بتقول النوع. والشريط بيقول باقي قد إيه بالكلام كمان.','A chip names the type. Progress is also written in words.'),f'<div style="display:grid;gap:18px;width:min(100%,360px)"><div class="cui-row"><span class="cui-chip">{T("درس","Lesson")}</span><span class="cui-chip cui-chip--sky">{T("معمل","Lab")}</span><span class="cui-chip cui-chip--navy">{T("سؤال","Quiz")}</span></div><div class="cui-prog" role="progressbar" aria-valuenow="3" aria-valuemin="0" aria-valuemax="8" aria-label="{T("التقدم","Progress")}"><i style="width:37.5%"></i></div><span>{T("خلّصت 3 دروس من 8","3 of 8 lessons done")}</span></div>')
    card=UI('d','cream',T('كارت الدرس','Lesson card'),T('مشهد، واسم، ومدة، وزرار. الكارت كله بيتداس.','A scene, a name, a length and an action. The whole card is tappable.'),f'<a class="cui-card" href="#card" onclick="return false"><span class="cui-card__art">{A.svg("throw")}</span><span class="cui-card__b"><b>{T("المقذوفات","Projectiles")}</b><span>{T("15 دقيقة، ومعمل واحد","15 minutes, one lab")}</span></span></a>')
    quiz=f'<div class="box ui"><div class="stage on-sky"><div class="cui-quiz" data-quiz data-right="{T("كده إنت فهمتها! 20 على 4 يبقى 5 متر على ثانية تربيع.","You got it! 20 divided by 4 is 5 metres per second squared.")}" data-wrong="{T("قربت! القوة على الكتلة، مش ضربهم.","Almost! Force divided by mass, not multiplied.")}"><p class="cui-quiz__q"><bdi>{T("قوة <bdi dir=ltr>20 N</bdi> على كتلة <bdi dir=ltr>4 kg</bdi>. العجلة كام؟","A 20 N force acts on a 4 kg mass. What is the acceleration?")}</bdi></p>'+''.join(f'<button type="button" class="cui-opt" {"data-ok" if v=="5" else ""}><bdi class="ltr">{v} m/s²</bdi></button>' for v in('80','5','0.2'))+f'<p class="cui-quiz__f" role="status"></p></div></div><div class="cap"><strong>{T("السؤال","Quiz question")}</strong><p>{T("جرّبه. الغلط بيقول راجع إيه، ومفيش لون لوحده من غير كلام.","Try it. A wrong answer says what to recheck, and color never works without words.")}</p><div class="acts"><button class="btn" type="button" data-code>{T("انسخ الكود","Copy the code")}</button></div></div></div>'
    boxes=UI('e','paper',T('الصناديق','Callouts'),T('نوعين بس: نصيحة، وفخ امتحان.','Only two kinds: a tip and an Exam Trap.'),f'<div style="display:grid;gap:14px;width:100%"><div class="cui-note"><b>{T("جرّب!","Try this!")}</b><p>{T("ارسم القوى قبل ما تكتب أي قانون.","Draw the forces before any formula.")}</p></div><div class="cui-note cui-note--trap"><b>{T("فخ امتحان!","Exam Trap!")}</b><p>{T("الجرامات لازم تبقى كيلوجرام.","Grams must become kilograms.")}</p></div></div>')
    com=UI('f','mintcream',T('الكومنت','Comment box'),T('آخر كل درس. وبعد الإرسال الزرار بيقول «اتبعت».','At the end of every lesson. After sending, the button says “Sent”.'),f'<form class="cui-comment" onsubmit="return false"><label for="cc">{T("أنهي جزء كان أصعب؟","Which part was hardest?")}</label><textarea id="cc" rows="2" placeholder="{T("اكتب كومنت","Write a comment")}"></textarea><button class="cui-btn cui-btn--main" type="button" data-send data-sent="{T("اتبعت","Sent")}">{T("ابعت","Send")}</button></form>')
    navb=UI('g','cream',T('شريط التنقل','Navigation bar'),T('أربع أماكن بالكتير، وكل أيقونة معاها كلمة.','Four places at most, each icon with a word.'),f'<nav class="cui-nav" aria-label="{T("مثال شريط","Example bar")}">'+''.join(f'<a href="#nav" onclick="return false"{" aria-current=page" if i==0 else ""}>{li(n)}<span>{t}</span></a>' for i,(n,t) in enumerate([('steps',T('الدروس','Lessons')),('flask',T('المعمل','Labs')),('quiz',T('الأسئلة','Quizzes')),('comment',T('كومنتات','Comments'))]))+'</nav>')
    ld=UI('h','navy',T('الانتظار','Loading'),T('النقط التلاتة، مع سطر بيقول مستنيين إيه.','The three dots and a line that says what we’re waiting for.'),f'<div class="cui-load" role="status">{dots("#7BB526")}<span>{T("بنسخّن المية","Heating the water")}</span></div>')
    st=table([T('الحالة','State'),T('الشكل','How it looks')],[(T('عادي','Default'),T('حد كحلي 3 بكسل، وخلفية بيضا أو نعناع.','3 px navy outline on white or mint.')),(T('الماوس فوقه','Hover'),T('نعناع فاتح. مفيش حركة.','Mint cream. No movement.')),(T('مضغوط','Pressed'),T('بينزل بكسلين في 120ms.','Drops 2 px in 120 ms.')),(T('مختار','Selected'),T('كحلي مليان وكلام ورقي.','Filled navy with paper text.')),(T('عليه الكيبورد','Keyboard focus'),T('إطار كحلي 3 بكسل على مسافة 3.','A 3 px navy ring, 3 px away.')),(T('مقفول','Disabled'),T('حد متقطع، وجنبه سبب القفل.','Dashed outline, with the reason beside it.'))])
    ru=rules([('المساحة','Touch size','أي حاجة بتتداس مش أقل من 44 بكسل.','Anything you tap is at least 44 px.'),('الرسالة الفاضية','Empty state','وش دكتور نعناع، وسطر بيقول تعمل إيه.','A Dr. Mint face and one line saying what to do.'),('الغلط في الشبكة','Connection error','«النت فصل. جرّب تاني لما يرجع»، ومعاها زرار.','“You’re offline. Try again when it’s back”, with a button.'),('اللغة','Language','الواجهة بلغة المادة، والاتجاه بيتقلب معاها كله.','The interface follows the subject’s language, and the whole layout flips with it.')])
    return T('القطع دي بتتبني بيها كل تطبيقات كومنت. دوس عليها هنا، وانسخ كود اللي محتاجه.','Every Comnt app is built from these pieces. Try them here and copy the code you need.'),[
     ('parts',T('القطع','The parts'),T('كل القطع شغالة في الصفحة دي بملف CSS واحد.','All of them run on this page from one CSS file.'),'<div class="grid g2">'+btns+chips+quiz+boxes+card+com+navb+ld+'</div>'+f'<p style="margin-top:22px"><a class="btn btn--go" href="/downloads/comnt-ui.css" download>{T("حمّل ملف CSS","Get the CSS file")}</a></p>'),
     ('states',T('الحالات','States'),'',st),('rules',T('القواعد','The rules'),'',ru)]

def subjectspage():
    seg.sel=0
    cov=HINT()+'<div class="tps tps--2">'+''.join(t_subject(r).card() for r in SUBJ)+'</div>'
    nm=lambda g:T(*{c[0]:c for c in COL}[g][2:4])
    tb=table([T('المادة','Subject'),T('الصف','Grade'),T('اللون','Color'),T('لغة الواجهة','Interface')],[(f'<span class="swd on-{r[6]}"></span>{T(r[1],r[3])}',T(r[2],r[4]),nm(r[6]),x) for r,x in zip(SUBJ,(T('عربي','Arabic'),T('إنجليزي، والشرح بالعامية','English, explained in Arabic'),T('عربي، والمصطلح بالإنجليزي','Arabic, terms in English'),T('إنجليزي، والشرح بالعامية','English, explained in Arabic'),T('عربي','Arabic')))])
    ic=[(T('فيزياء','Physics'),'sky',('rocket','magnet','battery','wave','induction','car')),(T('أحياء','Biology'),'mint',('bone','brain','heart','dna','kidney','muscle')),(T('استاتيكا','Statics'),'cinnamon',('crane','blocks','house','tools','tower','plane')),(T('علوم','Science'),'cream',('plant','earth','water','lamp','milk','flower'))]
    ics='<div class="grid g2">'+''.join(f'<div class="box on-{g}"><div class="pad"><h3>{t}</h3><div class="icd">'+''.join(f'<span>{ICONS["spot"][n]}</span>' for n in ns)+'</div></div></div>' for t,g,ns in ic)+'</div>'
    ch=[T('اختار لون من التسعة مش مستخدم، أو من نفس عيلة المادة.','Pick an unused color from the nine, or stay in the subject’s family.'),T('اكتب الاسم: Comnt، المادة، الصف.','Write the name: Comnt, subject, grade.'),T('ارسم مشهد واحد بقواعد صفحة الرسومات.','Draw one scene by the Illustration rules.'),T('اختار ست أيقونات، واطلب الناقص.','Choose six icons and ask for any that are missing.'),T('اعمل غلاف من القالب، وزوّد المادة في الجدول اللي فوق.','Make a cover from the template and add the subject to the table above.')]
    ns='<ol class="numl">'+''.join(f'<li>{x}</li>' for x in ch)+'</ol>'
    return T('كل مادة ليها لون ومشهد وأيقونات، والباقي مشترك. الطالب يغيّر المادة وميحسّش إنه غيّر المكان.','Each subject has its own color, scene and icons; everything else is shared. Students switch subjects without feeling they’ve left.'),[
     ('table',T('الخريطة','The map'),'',tb),('covers',T('الأغلفة','Covers'),'',cov),('icons',T('أيقونات كل مادة','Icons per subject'),T('على أي لون غامق أو مليان، الأيقونة بتقعد في دايرة ورقية.','On a strong color, an icon sits in a paper circle.'),ics),('new',T('مادة جديدة','Adding a subject'),'',ns)]

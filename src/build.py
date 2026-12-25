"""Comnt brand guidelines: python3 src/build.py  ->  public/  (Arabic at /, English at /en/)"""
import os, re, json, colorsys, zipfile, shutil, hashlib, glob
from html import escape
import logos, art as A
P='public'; LANG='ar'; SITE='https://brand.comnt.samueledward.com'
def T(ar,en): return ar if LANG=='ar' else en
def u(p): return ('/' if LANG=='ar' else '/en/')+(p+'/' if p else '')
VER=hashlib.sha1(b''.join(open(f,'rb').read() for f in(P+'/assets/site.css',P+'/assets/site.js'))).hexdigest()[:8]

# ---------- color data ----------
COL=[ # key, hex, ar, en, ground class text color, role ar, role en
 ('mint','#7BB526','نعناع','Mint','navy','لون البراند. ورقة اللوجو، الزرار الأساسي، والمساحات الكبيرة.','The brand color. Logo leaf, main button, big fills.'),
 ('mint-deep','#347403','نعناع غامق','Mint deep','paper','«Co» في اللوجو، والكلام الأخضر واللينكات.','“Co” in the logo, green text and links.'),
 ('mint-cream','#F0F7E1','نعناع فاتح','Mint cream','navy','خلفيات هادية، فقاعات الكومنت، واستراحة شاي.','Soft grounds, comment bubbles, Tea Break.'),
 ('navy','#22375C','كحلي','Navy','paper','الحبر: كل الكلام، الحدود، والخلفيات الغامقة.','The ink: all text, outlines, dark grounds.'),
 ('paper','#FFFBF3','ورق','Paper','navy','خلفية الصفحة. بنستخدمه بدل الأبيض الصريح.','The page ground, in place of plain white.'),
 ('cream','#F3EAD7','كريمي','Cream','navy','كروت ومساحات فوق الورق.','Cards and panels on paper.'),
 ('sky','#AECBEA','سماوي','Sky','navy','المعلومات والنصايح. من قميص دكتور نعناع.','Info and tips. From Dr. Mint’s shirt.'),
 ('cinnamon','#7B4B2A','قرفة','Cinnamon','paper','لمسة دافية لفقرة في الخمسينة.','A warm touch for In a Khamseena.'),
 ('salmon','#EF8575','سلمون','Salmon','navy','للتنبيه وفخ الامتحان بس، وبمساحة صغيرة.','Alerts and Exam Trap only, in small amounts.')]
DRAW=[ # colors that live inside icons and illustrations only
 ('yellow','#FFC929','أصفر','Yellow','نور، كهربا، وتركيز.','Light, power and focus.'),
 ('orange','#F58A1F','برتقالي','Orange','عضلات، حركة، ودفا.','Muscle, movement and warmth.'),
 ('tea-red','#D9472B','أحمر شاي','Tea red','قلب، قطب شمالي، وعربيات. من لون الشاي.','Heart, north pole and cars. From the tea itself.'),
 ('blue','#4FA3E3','أزرق','Blue','مية، قطب جنوبي، وسما.','Water, south pole and sky.'),
 ('violet','#9A7BD0','بنفسجي','Violet','مخ، غدد، وورد.','Brain, glands and flowers.')]
H={c[0]:c[1] for c in COL}
def rgb(h): return tuple(int(h[i:i+2],16) for i in(1,3,5))
def cmyk(h):
    r,g,b=[x/255 for x in rgb(h)]; k=1-max(r,g,b)
    return tuple(round(100*(1-x-k)/(1-k)) for x in(r,g,b))+(round(100*k),)
def lum(h):
    f=lambda c:c/12.92 if c<=.03928 else((c+.055)/1.055)**2.4
    r,g,b=[f(x/255) for x in rgb(h)]; return .2126*r+.7152*g+.0722*b
def ratio(a,b):
    a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)

# ---------- small parts ----------
def img(n,alt='',st=''): return f'<img src="/assets/logo/{n}.svg" alt="{alt}"{f" style={chr(34)}{st}{chr(34)}" if st else ""}>'
def mint(n,alt='',**k): return f'<img src="/assets/mint/face/pose-{n}.svg" data-mo="pose-{n}" alt="{alt}" {" ".join(f"{a}={chr(34)}{b}{chr(34)}" for a,b in k.items())}>'
def sec(n,id,title,lead,body): return f'<section class="sec" id="{id}"><h2 class="sec__h"><span>{n}.0</span>{title}</h2>'+(f'<p class="lead">{lead}</p>' if lead else '<div style="height:24px"></div>')+body+'</section>'
def dd(ok,art,text,ground='paper'): return f'<figure class="dd{" dd--ok" if ok else ""}"><div class="stage on-{ground}">{art}</div><figcaption><b>{T("صح","Do") if ok else T("غلط","Don’t")}</b>{text}</figcaption></figure>'
def seg(name,opts,attr,label): return f'<div class="seg" role="radiogroup" aria-label="{label}" {attr}>'+''.join(f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i==sel else ""} {x}><span>{t}</span></label>' for i,(v,t,x) in enumerate(opts) for sel in [seg.sel])+'</div>'
seg.sel=0
LEAF=lambda fill,extra='',dots='': f'<svg viewBox="0 7 102 96" {extra} aria-hidden="true"><path d="{logos.LEAF}" fill="{fill}"/><path d="{logos.TAIL}" fill="{fill}"/>'+(''.join(f'<circle cx="{x}" cy="53" r="6.4" fill="{dots}"/>' for x in(30.9,45.9,60.9)) if dots else '')+'</svg>'
OUT=lambda c,w,extra: f'<svg viewBox="0 7 102 96" {extra} aria-hidden="true"><g fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"><path d="{logos.LEAF}"/><path d="{logos.TAIL}"/><g fill="#7BB526" stroke="none"><path d="{logos.LEAF}"/><path d="{logos.TAIL}"/></g><circle cx="30.9" cy="53" r="6.4"/><circle cx="45.9" cy="53" r="6.4"/><circle cx="60.9" cy="53" r="6.4"/></g></svg>'

def poster(id):
    q=T('ليه السما زرقا؟','Why is the sky blue?')
    return f'''<div class="poster" id="{id}" data-age="teens" aria-live="polite">
<div class="p-kids"><h3>{q}</h3><p>{T('الضوء بيلعب مع الهوا!','Sunlight is playing with the air!')}</p>{mint('wow',T('دكتور نعناع متفاجئ','Dr. Mint, surprised'))}</div>
<div class="p-teens"><div class="t"><h3>{q}</h3><p>{T('ضوء الشمس فيه كل الألوان، والهوا بيشتّت الأزرق أكتر من الأحمر.','Sunlight holds every color, and air scatters blue more than red.')}</p><span class="fake">{T('يلا نجرّبها','Let’s try it')}</span></div>{mint('tea',T('دكتور نعناع ومعاه الشاي','Dr. Mint with his tea'))}</div>
<div class="p-adults"><h3>{T('تشتّت رايلي: ليه السما زرقا؟','Rayleigh scattering: why the sky is blue')}</h3><p>{T('شدة التشتّت بتزيد كل ما الطول الموجي يقل، فالأزرق بيتشتّت أكتر من الأحمر بكتير.','Scattering grows as wavelength shrinks, so blue scatters far more than red.')}</p><p class="eq ltr" style="text-align:{T("right","left")}">I ∝ 1 / λ<sup>4</sup></p><div class="by"><img src="/assets/mint/still/happy.svg" alt="">{T('مع دكتور نعناع','With Dr. Mint')}</div></div></div>'''
def ages(id):
    seg.sel=1
    s=seg('age-'+id,[('kids','6–11',''),('teens','12–18',''),('adults','+18' if LANG=='en' else '<bdi class="ltr">18+</bdi>','')],f'data-ages="{id}"',T('السن','Age')); seg.sel=0; return s.replace('+18','18+')

# ---------- pages ----------
PAGES=[('strategy','الاستراتيجية','Strategy','إحنا مين، بنقول إيه، وإزاي نكبر من سن لسن.','Who we are, what we promise, and how we fit every age.','navy'),
 ('voice','الصوت','Voice','بنتكلم إزاي، وإمتى عامية وإمتى فصحى.','How we talk, and when to use which Arabic.','sky'),
 ('logo','اللوجو','Logo','النسخ، المساحات، الخلفيات، والتحميل.','Versions, clear space, grounds and downloads.','cream'),
 ('colors','الألوان','Colors','تسعة ألوان، ومعنى كل واحد.','Nine colors, and what each one means.','paper'),
 ('typography','الخطوط','Typography','عربي وإنجليزي بنفس القوة.','Arabic and English with equal weight.','mint'),
 ('mint','دكتور نعناع','Dr. Mint','وشوشه، وضعياته، وإزاي نستخدمه.','His faces, his poses and how to use him.','sky'),
 ('illustration','الرسومات','Illustration','مشاهد بتشرح وبتتحرك.','Scenes that explain and move.','navy'),
 ('icons','الأيقونات','Icons','مكتبة كاملة بتتنسخ بضغطة.','A full library, one tap to copy.','cream'),
 ('leaf','الورقة','The leaf','العلامة اللي بتتعرف من بعيد.','The shape you know from afar.','mint'),
 ('motion','الحركة','Motion','ست حركات، كلها بنطّة.','Six moves, all with a bounce.','navy'),
 ('social','السوشيال','Social','قوالب تكتب عليها وتنزّلها من هنا.','Templates you type into and download here.','mint'),
 ('video','الفيديو','Video','من الصورة المصغّرة لشاشة النهاية.','From thumbnail to end screen.','navy'),
 ('print','المطبوعات','Print','شهادة، وورقة عمل، وكارت، وهدايا.','Certificates, worksheets, cards and merch.','sky'),
 ('apps','التطبيقات','Apps','قطع جاهزة لأي تطبيق كومنت.','Ready parts for any Comnt app.','cream'),
 ('subjects','المواد','Subjects','لون وغلاف وأيقونات لكل مادة.','A color, cover and icons per subject.','paper'),
 ('files','الملفات','Files','كل ملفات كومنت في مكان واحد.','Every Comnt file in one place.','mint'),
 ('check','المراجعة','Check','دقيقة قبل أي نشر.','One minute before you publish.','sky'),
 ('ai','مع الـAI','With AI','خلي أي AI يصمم ويكتب بهوية كومنت.','Let any AI design and write as Comnt.','navy'),
 ('log','السجل','Log','إيه اتغيّر، وإمتى.','What changed, and when.','cream')]
def art(k):
    if k=='strategy': return LEAF('#7BB526','style="width:min(46%,460px);inset-inline-end:-4%;top:-14%;transform:rotate(-12deg)"')+LEAF('#FFFBF3','style="width:min(26%,250px);inset-inline-end:33%;top:7%;transform:rotate(14deg)"')+LEAF('#AECBEA','style="width:min(22%,215px);inset-inline-end:8%;bottom:-13%;transform:rotate(8deg)"')
    if k=='voice': return LEAF('#7BB526','style="width:min(62%,560px);inset-inline-end:-3%;top:-9%"','#FFFBF3')
    if k=='logo': return LEAF('#7BB526','style="width:min(56%,520px);inset-inline-end:-2%;top:-10%"','#FFFBF3')
    if k=='colors': return ''.join(f'<svg viewBox="0 0 10 10" aria-hidden="true" style="width:{w};{pos}"><circle cx="5" cy="5" r="5" fill="{c}"/></svg>' for w,pos,c in[('42%','inset-inline-end:-10%;top:-20%','#7BB526'),('20%','inset-inline-end:31%;top:-9%','#AECBEA'),('17%','inset-inline-end:22%;bottom:9%','#347403'),('9%','inset-inline-end:42%;top:44%','#22375C'),('8%','inset-inline-end:3%;bottom:8%','#7B4B2A')])
    if k=='mint': return '<img class="cv-mint" src="/assets/mint/explain.svg" alt="" style="--h:104%;width:auto;max-width:none;inset-inline-end:5%">'
    if k=='illustration': return '<div class="cv-art">'+A.svg('space','','','style="height:100%"')+'</div>'
    if k=='icons':
        return ''.join(ICONS['spot'][n].replace('class="ci-spot"',f'class="ci-spot" style="width:{w};height:auto;inset-inline-end:{x}%;top:{y}%"') for n,w,x,y in[('rocket','19%',4,9),('dna','14%',27,-3),('plane','16%',26,44),('earth','13%',8,62),('books','12%',46,12)])
    if k=='leaf': return ''.join(LEAF(c,f'style="width:{w}%;inset-inline-end:{x}%;top:{y}%;transform:rotate({q}deg)"') for x,y,w,q,c in[(-6,-20,44,-8,'#FFFBF3'),(33,4,19,14,'#AECBEA'),(20,64,17,-14,'#22375C'),(50,-14,11,20,'#F3EAD7')])
    if k=='social': return t_question().svg().replace('<svg ','<svg style="width:min(24%,225px);height:auto;inset-inline-end:26%;top:9%;rotate:-7deg;border:3px solid #22375C;border-radius:22px" ',1)+t_storyl().svg().replace('<svg ','<svg style="width:min(20%,190px);height:auto;inset-inline-end:3%;top:16%;rotate:5deg;border:3px solid #22375C;border-radius:22px" ',1)
    if k=='video': return t_thumb1().svg().replace('<svg ','<svg style="width:min(58%,560px);height:auto;inset-inline-end:4%;top:12%;rotate:4deg;border:4px solid #FFFBF3;border-radius:26px" ',1)
    if k=='print': return t_cert().svg().replace('<svg ','<svg style="width:min(43%,420px);height:auto;inset-inline-end:3%;top:16%;rotate:-5deg;border:3px solid #22375C;border-radius:14px" ',1)
    if k=='apps': return LEAF('#7BB526','style="width:min(44%,400px);inset-inline-end:-3%;top:-10%"','#FFFBF3')+LEAF('#22375C','style="width:min(14%,130px);inset-inline-end:39%;top:7%;transform:rotate(12deg)"')
    if k=='files': return ''.join(LEAF(c,f'style="width:{w}%;inset-inline-end:{x}%;top:{y}%;transform:rotate({q}deg)"') for x,y,w,q,c in[(-3,-16,30,-10,'#FFFBF3'),(20,38,22,8,'#22375C'),(4,62,18,-8,'#AECBEA'),(40,-10,16,14,'#F3EAD7')])
    if k=='check': return '<img class="cv-mint" src="/assets/mint/trap.svg" alt="" style="--h:104%;width:auto;max-width:none;inset-inline-end:8%">'
    if k=='ai': return LEAF('#7BB526','style="width:min(46%,430px);inset-inline-end:-2%;top:-8%"','#22375C')+LEAF('#AECBEA','style="width:min(17%,150px);inset-inline-end:42%;top:12%;transform:rotate(12deg)"')
    if k=='log': return ''.join(LEAF(c,f'style="width:{w}%;inset-inline-end:{x}%;top:{y}%"') for x,y,w,c in[(3,8,30,'#7BB526'),(32,40,17,'#347403'),(48,60,10,'#22375C')])
    if k=='subjects': return ''.join(LEAF(c,f'style="width:{w}%;inset-inline-end:{x}%;top:{y}%;transform:rotate({q}deg)"') for x,y,w,q,c in[(-4,-14,31,-8,'#AECBEA'),(24,30,24,10,'#7BB526'),(5,58,20,-10,'#22375C'),(43,-8,17,16,'#7B4B2A'),(48,66,13,-12,'#F3EAD7')])
    if k=='motion': return ''.join(LEAF(c,f'style="width:{w}%;inset-inline-end:{x}%;top:{y}%"',d) for x,y,w,c,d in[(3,6,36,'#7BB526','#22375C'),(41,28,15,'#FFFBF3',''),(59,14,7,'#AECBEA','')])
    return f'<div style="position:absolute;inset-inline-end:3%;top:-9%;font:400 clamp(230px,33vw,440px)/1 var(--poster);color:var(--paper)" aria-hidden="true">ن</div><div style="position:absolute;inset-inline-end:clamp(35%,72% - 5vw,46%);top:6%;font:800 clamp(130px,17vw,240px)/1 var(--brand);color:var(--navy)" aria-hidden="true">Cc</div>'

def home():
    tiles=''.join(f'<a class="tile on-{c}" href="{u(k)}"><h2>{T(a,e)}</h2><p>{T(da,de)}</p><div class="tile__art" aria-hidden="true">{tart(k)}</div></a>' for k,a,e,da,de,c in PAGES)
    return f'''<div class="hero"><div><h1>{T('ورقة صغيرة..<br>أثر كبير.','Small leaf.<br>Big flavor.')}</h1>
<p class="l">{T('ده المرجع الرسمي لهوية كومنت أكاديمي: شكلنا، كلامنا، وملفاتنا. لو بتعمل درس أو بوست أو تطبيق باسم كومنت، ابدأ من هنا.','The official home of the Comnt Academy identity: how we look, how we talk, and the files you need. Making a lesson, a post or an app for Comnt? Start here.')}</p>
<p class="hero__try">{T('غيّر السن، وشوف نفس الهوية بتكبر إزاي','Change the age and watch the same identity grow up')}</p>{ages('p1')}</div>{poster('p1')}</div>
<section class="sec"><h2 class="sr">{T('الأقسام','Sections')}</h2><div class="tiles">{tiles}</div></section>
<section class="sec"><h2 class="sec__h" style="margin-bottom:26px">{T('الجاي في المرجع','Coming next')}</h2><div class="next">
<div><h3>{T('الشخصية','Character')}</h3><p>{T('دكتور نعناع، الرسومات، الأيقونات، العنصر المميز، والحركة.','Dr. Mint, illustration, icons, our signature shape and motion.')}</p></div>
<div><h3>{T('التطبيق','Applications')}</h3><p>{T('السوشيال، الفيديو، المطبوعات، ومكونات التطبيقات.','Social, video, print and app components.')}</p></div>
<div><h3>{T('الأدوات','Tools')}</h3><p>{T('كل الملفات في مكان واحد، ودليل يخلي أي AI يصمم بهوية كومنت.','Every file in one place, and a guide that lets any AI design as Comnt.')}</p></div></div></section>'''
def tart(k):
    if k=='strategy': return LEAF('#7BB526','style="width:210px;inset-inline-end:-22px;bottom:-34px;transform:rotate(-10deg)"')+LEAF('#FFFBF3','style="width:120px;inset-inline-end:172px;bottom:-14px;transform:rotate(14deg)"')
    if k=='voice': return LEAF('#7BB526','style="width:236px;inset-inline-end:-18px;bottom:-46px"','#FFFBF3')
    if k=='logo': return LEAF('#7BB526','style="width:215px;inset-inline-end:-14px;bottom:-34px"','#FFFBF3')
    if k=='colors': return ''.join(f'<svg viewBox="0 0 10 10" style="width:{w}px;{p}"><circle cx="5" cy="5" r="5" fill="{c}"/></svg>' for w,p,c in[(170,'inset-inline-end:-34px;bottom:-40px','#7BB526'),(76,'inset-inline-end:118px;bottom:22px','#AECBEA'),(46,'inset-inline-end:206px;bottom:14px','#22375C'),(24,'inset-inline-end:264px;bottom:20px','#7B4B2A')])
    return '<div style="inset-inline-end:14px;bottom:-34px;font:400 220px/1 var(--poster);color:var(--paper)">ن</div>'

def strategy():
    trio=[('Co','تعاون','Together','بنتعلم أسرع وأحسن مع بعض. العلم كله اتبنى كده.','We learn faster and better together. Science was built that way.','sky'),('Mint','نعناع','Mint','ورقة صغيرة بتغيّر طعم الكوباية كلها. مجهود صغير، وأثر بيفضل.','A tiny leaf that changes the whole glass. Small effort, lasting mark.','mint'),('Comment','كومنت','Comment','اسأل، علّق، وساعد اللي جنبك. الكومنت بيثبّت المعلومة.','Ask, comment, help the person next to you. Commenting makes it stick.','mintcream')]
    a='<div class="grid g3">'+''.join(f'<div class="box on-{c}"><div class="pad" style="min-height:240px;display:flex;flex-direction:column"><h3 class="ltr" style="font-size:40px;text-align:{T("right","left")}">{w}</h3>'+(f'<strong>{ar}</strong>' if LANG=='ar' else '')+f'<p style="margin-top:auto">{T(da,de)}</p></div></div>' for w,ar,en,da,de,c in trio)+'</div>'
    tag='<div class="grid g2">'+''.join(f'<div class="box on-{g}"><div class="pad"><p style="font:400 clamp(34px,3.6vw,48px)/1.25 var(--poster)" lang="ar" dir="rtl">{x}</p><p class="ltr" lang="en" style="font:700 22px/1.4 var(--brand);margin-top:10px;text-align:left">{y}</p></div></div>' for x,y,g in[('ورقة صغيرة.. أثر كبير.','Small leaf. Big flavor.','mintcream'),('نتعلم مع بعض.. ونسيب كومنت.','Learn together. Leave a comment.','cream')])+'</div>'
    tr=[('طازة، مش طفولي','Fresh, not childish','ألوان مرحة وأستاذ دمه خفيف، في تصميم نضيف مفيش طالب ثانوي يتكسف يشيّره.','Bright colors and a funny professor, in clean layouts a 17-year-old is happy to share.'),('مع بعض','Together','بنقول «إحنا» و«إنت». وبنفرح بالسؤال زي ما بنفرح بالإجابة.','We say “we” and “you”. A good question is worth as much as an answer.'),('فضولي','Curious','كل صفحة فيها سؤال أو دعوة لكومنت.','Every page asks something or invites a comment.'),('الوضوح قبل الشطارة','Clear before clever','فكرة واحدة في الصفحة. الهزار على الأطراف، مش جوّه الشرح.','One idea per page. Jokes stay on the edges, never inside the explanation.')]
    per='<dl>'+''.join(f'<div class="spec spec--w"><dt><b style="font-size:23px">{T(x,y)}</b></dt><dd>{T(d,e)}</dd></div>' for x,y,d,e in tr)+'</dl>'
    rows=[(T('دكتور نعناع','Dr. Mint'),T('كبير، لحد نص المساحة','Large, up to half the space'),T('على الطرف، حوالي التلت','On the edge, about a third'),T('وش صغير بس','A small face only')),
     (T('خط العنوان','Headline font'),T('Lalezar','Baloo Bhaijaan 2'),T('Lalezar','Baloo Bhaijaan 2'),'Baloo Bhaijaan 2'),
     (T('مقاس الكلام','Body size'),'20–22px','17–18px','16–17px'),
     (T('الكلام في الشاشة','Words per screen'),T('لحد 25 كلمة','Up to 25'),T('لحد 60 كلمة','Up to 60'),T('لحد 120 كلمة','Up to 120')),
     (T('الخلفية','Ground'),T('ألوان مليانة','Full color'),T('نعناع فاتح أو ورق','Mint cream or paper'),T('ورق','Paper')),
     (T('الحدود','Outline'),'4px','3px','2px'),(T('تدويرة الأركان','Corner radius'),'44px','28px','16px'),
     (T('النبرة','Tone'),T('لعب ودهشة','Play and wonder'),T('صاحبك الشاطر','Your clever friend'),T('زميل فاهم','A colleague who knows'))]
    heads=[T('6–11 سنة','Ages 6–11'),T('12–18 سنة','Ages 12–18'),T('أكبر من 18','Over 18')]
    tb=f'<div class="box" style="margin-top:28px"><table class="tbl ages" style="padding:8px"><thead><tr><th></th>'+''.join(f'<th>{h}</th>' for h in heads)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td data-l="{heads[i]}"><bdi>{c}</bdi></td>' for i,c in enumerate(r[1:]))+'</tr>' for r in rows)+'</tbody></table></div>'
    age=f'<div class="grid g2" style="align-items:center;gap:36px"><div>{ages("p2")}<p style="margin-top:22px">{T("السؤال واحد، والإجابة بتكبر مع اللي بيسألها. اللوجو والألوان التسعة والخطوط ثابتين في كل سن. اللي بيتغير: حجم دكتور نعناع، كمية الكلام، والمساحة.","One question, and the answer grows with the person asking. The logo, nine colors and fonts never change. What moves: the size of Dr. Mint, the amount of text and the space around it.")}</p></div>{poster("p2")}</div>{tb}<p class="note">{T("بين سنّين؟ اختار الأكبر. الطالب بيقبل تصميم أكبر منه، ومش بيقبل تصميم أصغر منه.","Between two levels? Pick the older one. Students accept a design that is older than them, not one that is younger.")}</p>'
    sub=[('physics',T('فيزياء','Physics'),'sky',T('سماوي','Sky'),'Comnt فيزياء · تانية ثانوي','Comnt Physics · Grade 11'),('bio',T('أحياء','Biology'),'mint',T('نعناع','Mint'),'Comnt أحياء · تالتة ثانوي','Comnt Biology · Grade 12'),('st',T('استاتيكا وهندسة','Statics and engineering'),'cinnamon',T('قرفة','Cinnamon'),'Comnt Statics · Trusses Lab','Comnt Statics · Trusses Lab'),('sci',T('علوم ابتدائي','Primary science'),'cream',T('كريمي','Cream'),'Comnt علوم · خامسة ابتدائي','Comnt Science · Grade 5')]
    sb='<div class="grid g2">'+''.join(f'<div class="box on-{c}"><div class="pad"><h3>{n}</h3><p>{cn}</p><p style="margin-top:34px;font-weight:700"><bdi dir="{T("ltr" if x.startswith("Comnt S") else "rtl","ltr")}">{T(x,y)}</bdi></p></div></div>' for _,n,c,cn,x,y in sub)+'</div>'+f'<p class="note">{T("الاسم دايمًا: Comnt، بعدها المادة، بعدها الصف. مادة ليها أكتر من صف؟ نفس عيلة اللون: فيزياء تانية سماوي، وفيزياء تالتة كحلي. ومادة جديدة بتاخد لون من التسعة، مش لون من برّه.","The name is always Comnt, then the subject, then the grade. One subject, several grades? Stay in the same color family: Grade 11 physics is sky, Grade 12 is navy. A new subject takes one of the nine colors, never a new one.")}</p>'
    return T('كومنت أكاديمي بتعلّم زي قعدة شاي بنعناع مع صحابك: دافية، دمها خفيف، وبتسيب طعم تفتكره.','Comnt Academy teaches like mint tea with friends: warm, a little cheeky, and it leaves a taste you remember.'),[
     ('name',T('الاسم','The name'),T('كومنت هي تلات كلمات في كلمة. أي قرار في التصميم بيرجع لواحدة منهم.','Comnt is three words in one. Every design decision comes back to one of them.'),a),
     ('tagline',T('الجملة','The tagline'),T('استخدم العربي والإنجليزي مع بعض، أو كل واحدة لوحدها. متترجمش ومتعدّلش الكلام.','Use the pair or either line alone. Never translate or reword them.'),tag),
     ('personality',T('الشخصية','Personality'),'',per),
     ('ages',T('الأعمار','Ages'),T('هوية واحدة بتلات درجات، من ابتدائي لحد الجامعة.','One identity at three levels, from primary school to university.'),age),
     ('subjects',T('المواد','Subjects'),T('كل مادة ليها لون ثابت، عشان الطالب يعرف هو فين من أول نظرة. التفاصيل والأغلفة في صفحة المواد.','Each subject keeps one color, so students know where they are at a glance. Details and covers are on the Subjects page.'),sb)]

def voice():
    who='<div class="box"><table class="tbl"><tbody>'+''.join(f'<tr><th scope="row" style="width:32%">{a}</th><td>{b}</td></tr>' for a,b in[
      (T('الشرح','Explanations'),T('عامية مصرية بسيطة، كأنك بتشرح لحد قاعد جنبك.','Simple Egyptian Arabic, as if the student is sitting next to you.')),
      (T('الأسئلة والامتحانات','Questions and exams'),T('فصحى، زي ما الطالب هيشوفها في اللجنة.','Formal Arabic, the way students will meet them in the exam.')),
      (T('الأرقام والرموز والوحدات','Numbers, symbols, units'),T('إنجليزي زي الكتاب: <bdi class="ltr">F = 20 N</bdi>','Latin, as in the textbook: F = 20 N')),
      (T('المصطلحات','Terms'),T('المصطلح بلغة الامتحان، وجنبه اللغة التانية أول مرة يظهر.','In the exam language, with the other language beside it the first time.')),
      (T('السوشيال','Social posts'),T('عربي الأول، وسطر إنجليزي واحد.','Arabic first, then one line of English.'))])+'</tbody></table></div>'
    pairs=[('خلّينا نجرّبها سوا.','يتعيّن على الطالب إجراء التجربة.','Let’s try it together.','The student is required to carry out the experiment.','في الشرح','when explaining'),
      ('قربت! بص على الإشارة تاني.','إجابة خاطئة.','Almost! Check the sign again.','Wrong answer.','لما يغلط','when they slip'),
      ('كده إنت فهمتها!','أحسنت يا بطل الأبطال يا عبقري!!!','You got it!','You’re an absolute genius superstar!!!','لما يجاوب صح','when they get it'),
      ('الدرس ده 15 دقيقة، وفيه معمل.','أقوى شرح في مصر، متفوّتش الفرصة!','This lesson takes 15 minutes and has a lab.','The best lesson in Egypt, don’t miss out!','لما نعلن عن درس','when we announce')]
    pr='<div class="grid">'+''.join(f'<div class="box voice"><div class="on-mintcream"><small>{T("قول","Say")} ({T(wa,we)})</small><p style="font:700 23px/1.5 var(--brand)">{T(a,c)}</p></div><div><small>{T("متقولش","Don’t say")}</small><p style="font-size:19px">{T(b,d)}</p></div></div>' for a,b,c,d,wa,we in pairs)+'</div>'
    q=[('6–11',T('لو نطّيت على القمر، هتطلع أعلى بكتير! ليه يا ترى؟','If you jumped on the Moon, you’d go much higher! Why?'),'mint'),('12–18',T('الجاذبية على القمر حوالي سدس الأرض. يعني وزنك هناك كام؟','Moon gravity is about a sixth of Earth’s. So what would you weigh there?'),'mintcream'),('18+',T('<bdi class="ltr">g = 1.62 m/s²</bdi> على سطح القمر. احسب أقصى ارتفاع لقذيفة سرعتها الابتدائية معروفة.','On the Moon g = 1.62 m/s². Find the maximum height of a projectile with a known launch speed.'),'paper')]
    ag='<div class="grid g3">'+''.join(f'<div class="bubble on-{g}" style="display:flex;flex-direction:column;gap:12px"><strong class="ltr" style="align-self:flex-start;font:800 22px/1 var(--brand)">{a}</strong><p>{t}</p></div>' for a,t,g in q)+'</div>'
    segs=[('جهّز الشاي وتعالى نبدأ!','Grab your tea, let’s start!',T('بداية الدرس','Opening a lesson')),('سيب كومنت!','Leave a Comment!',T('سؤال في آخر كل درس','One question at the end of every lesson')),('تحدي سوا','Co-op Challenge',T('مهمة لمجموعة','A task for a group')),('في الخمسينة','In a Khamseena',T('معلومة صغيرة وطعمها كبير','A small fact with a big taste')),('استراحة شاي','Tea Break',T('ملخص 30 ثانية في نص الدرس','A 30-second recap mid-lesson')),('جرّب!','Try this!',T('سؤال تدريب','A practice question')),('فخ امتحان!','Exam Trap!',T('غلطة مشهورة وحلها','A common mistake and its fix'))]
    sg='<div class="box"><div class="scroll"><table class="tbl"><thead><tr>'+f'<th>{T("عربي","Arabic")}</th><th>{T("إنجليزي","English")}</th><th>{T("بنستخدمها في","Use it for")}</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row" lang="ar"><bdi dir="rtl">{a}</bdi></th><td lang="en"><bdi>{e}</bdi></td><td>{w}</td></tr>' for a,e,w in segs)+'</tbody></table></div></div>'
    big=lambda t,l: f'<p lang="{l}" style="font:700 clamp(27px,3.6vw,42px)/1.25 var(--brand);text-align:center"><bdi>{t}</bdi></p>'
    nm='<div class="grid g3 keep">'+dd(1,big('Comnt','en'),T('أول حرف بس كابيتال.','Only the C is a capital.'))+dd(1,big('كومنت أكاديمي','ar'),T('الاسم العربي الكامل.','The full Arabic name.'))+dd(0,big('CoMnt','en'),T('الـ m دايمًا سمول.','The m is always lowercase.'))+dd(0,big('COMNT','en'),T('مش كله كابيتال.','Never all capitals.'))+dd(0,big('Co-Mint','en'),T('من غير شرطة ولا i.','No hyphen, no i.'))+dd(0,big('كومينت','ar'),T('من غير ياء.','No extra yaa.'))+'</div>'
    em=f'<ul class="grid" style="gap:12px;max-width:66ch"><li>{T("علامة التعجب لأسماء الفقرات والتشجيع بس، وواحدة تكفي.","Exclamation marks belong to segment names and cheers only, one at a time.")}</li><li>{T("مفيش إيموجي ولا رموز زي علامة الصح في الدروس والتطبيقات والتصميمات. الكلمة تكفي، أو أيقونة من رسمنا.","No emoji and no typed symbols such as check marks in lessons, apps or graphics. A word is enough, or an icon we drew.")}</li><li>{T("الإيموجي مسموح في كابشن السوشيال بس.","Emoji are fine in social captions only.")}</li><li>{T("متكتبش عربي بحروف إنجليزي.","Never write Arabic in Latin letters.")}</li></ul>'
    return T('بنتكلم زي صاحب شاطر بيشرحلك على ترابيزة المطبخ: واضح، قريب، ومش بيستعرض.','We sound like a clever friend explaining at the kitchen table: clear, close, never showing off.'),[
     ('which',T('أنهي لغة وإمتى','Which language, when'),T('كل نوع كلام ليه لغته، والقاعدة دي ثابتة في كل المواد.','Each kind of text has its own register, the same in every subject.'),who),
     ('say',T('قول ومتقولش','Say, don’t say'),T('جمل قصيرة وصادقة. بنشجّع من غير مبالغة، وبنصحّح من غير ما نكسف حد.','Short and honest. We cheer without hype and correct without shaming.'),pr),
     ('byage',T('نفس الفكرة لكل سن','One idea, every age'),'',ag),
     ('segments',T('فقراتنا الثابتة','Our segments'),T('الأسماء دي بتتكرر في كل درس وفيديو، فاكتبها زي ما هي.','These names repeat in every lesson and video, so write them exactly like this.'),sg),
     ('writing',T('كتابة الاسم','Writing the name'),'',nm),
     ('marks',T('العلامات والإيموجي','Punctuation and emoji'),'',em)]

def logo():
    call=lambda x,y,t,anchor:f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="15" font-weight="700" fill="#22375C" direction="{"rtl" if LANG=="ar" else "ltr"}" style="font-family:var(--body)">{t}</text>'
    # anchors flip in rtl text: 'end' in rtl means left edge
    L,R=('start','end') if LANG=='ar' else('end','start')
    idea=f'''<div class="box"><svg viewBox="0 0 900 420" role="img" aria-label="{T('تشريح علامة كومنت','Anatomy of the Comnt mark')}" class="anat"><g transform="translate(275 20) scale(3.75)"><path d="{logos.LEAF}" fill="#7BB526"/><path d="{logos.TAIL}" fill="#7BB526"/>{''.join(f'<circle cx="{x}" cy="53" r="6.4" fill="#FFFBF3"/>' for x in(30.9,45.9,60.9))}</g>
<g class="anat__t" stroke="#22375C" stroke-width="3" fill="none" stroke-linecap="round"><path d="M592 160 H664"/><path d="M300 352 H232"/><path d="M365 219 H232"/></g><g class="anat__t" fill="#22375C"><circle cx="592" cy="160" r="6"/><circle cx="308" cy="352" r="6"/><circle cx="365" cy="219" r="6"/></g>
<g class="anat__t">{call(676,165,T('حافة ورقة النعناع','The mint leaf edge'),R)}{call(220,357,T('ديل فقاعة الكلام','The speech bubble tail'),L)}{call(220,224,T('حد بيكتب كومنت','Someone is typing'),L)}</g></svg><ul class="legend"><li>{T('الحافة المسنّنة من ورقة النعناع.','The toothed edge comes from a mint leaf.')}</li><li>{T('الديل من فقاعة الكلام.','The tail comes from a speech bubble.')}</li><li>{T('النقط التلاتة: حد بيكتب كومنت.','The three dots: someone is typing.')}</li></ul></div>'''
    def fam(n,title,desc,g='white',v='color',h=''):
        f=f'comnt-{n}-{v}' if n!='icon' else 'comnt-icon-navy'
        return f'<div class="box" style="display:flex;flex-direction:column"><div class="stage on-{g}" style="flex:1">{img(f,title,h)}</div><div class="cap"><strong>{title}</strong><p>{desc}</p><div class="acts"><a class="btn" href="/assets/logo/{f}.svg" download>SVG</a><a class="btn" href="/assets/logo/{f}.png" download>PNG</a><button class="btn" type="button" data-copysvg="/assets/logo/{f}.svg">{T("انسخ الكود","Copy SVG")}</button></div></div></div>'
    family=f'<p style="margin-bottom:22px"><a class="btn btn--go" href="/downloads/comnt-logo-pack.zip" download>{T("حمّل كل اللوجوهات","Download the logo pack")}</a></p><div class="grid g2">'+fam('primary',T('الأساسي','Primary'),T('الاختيار الأول دايمًا، طول ما المكان يسمح.','Always the first choice when there is room.'))+fam('arabic',T('العربي','Arabic'),T('للمواقع والبوستات اللي كلها عربي.','For Arabic-only sites and posts.'))+fam('horizontal',T('الأفقي','Horizontal'),T('من غير ACADEMY: للهيدر وعلامة الفيديو المائية.','Without ACADEMY: headers and video watermarks.'))+fam('bilingual',T('اللغتين','Bilingual'),T('للبانرات والأغلفة اللي بتكلم الجمهورين.','Banners and covers for both audiences.'))+fam('stacked',T('الراسي','Stacked'),T('للمساحات المربعة: بوست، شهادة، تيشيرت.','Square spaces: posts, certificates, shirts.'),h='max-height:170px')+fam('icon',T('الأيقونة','Icon'),T('للتطبيقات والبروفايل. من غير كلام جواها.','Apps and profile pictures. No text inside.'),h='max-height:130px')+'</div>'
    why={'color':T('الملوّن على أي خلفية فاتحة.','Full color on any light ground.'),'reverse':T('«mnt» بتبقى فاتحة عشان تبان على الكحلي.','“mnt” turns light so it reads on navy.'),'on-mint':T('الورقة بتبقى فاتحة، والكلمة كحلي. مفيش أخضر على أخضر.','A light leaf and a navy word. Never green on green.'),'mono-navy':T('لون واحد، عشان السماوي بيخنق الأخضر.','One color, because sky fights with the greens.')}
    gs=[('paper',T('ورق','Paper'),'color'),('mintcream',T('نعناع فاتح','Mint cream'),'color'),('navy',T('كحلي','Navy'),'reverse'),('mint',T('نعناع','Mint'),'on-mint'),('sky',T('سماوي','Sky'),'mono-navy'),('cream',T('كريمي','Cream'),'color')]
    w=T('arabic','primary')
    ground=f'<div data-word="{w}">{seg("ground",[(g,t,f"data-v={chr(34)}{v}{chr(34)} data-why={chr(34)}{why[v]}{chr(34)}") for g,t,v in gs],"data-grounds",T("الخلفية","Ground"))}</div><div class="box" style="margin-top:18px"><div class="stage on-paper" id="ground" style="min-height:320px">{img(f"comnt-{w}-color",T("كومنت","Comnt"),"max-height:150px")}</div><div class="cap" aria-live="polite"><strong class="ltr" id="gfile" style="display:inline-block">comnt-{w}-color</strong><p id="gwhy">{why["color"]}</p></div></div>'
    o=68
    clear=f'<div class="box"><div class="stage on-white" style="padding:30px 20px"><svg viewBox="-236 -76 728 302" style="max-height:none;width:min(100%,720px)" role="img" aria-label="{T("مساحة فاضية بمقاس حرف o حوالين اللوجو","Clear space of one letter o around the logo")}"><rect x="-227" y="-59" width="710" height="272" fill="#F0F7E1"/><rect x="-159" y="9" width="574" height="136" fill="#fff"/><rect x="-227" y="-59" width="710" height="272" fill="none" stroke="#22375C" stroke-width="2.5" stroke-dasharray="9 8"/>'+logos.mark('color',logos.M1)+logos.word('color')+logos.acad('color',240.4,122)+''.join(f'<g transform="translate({x} {y})"><path d="M0 0 a25 25 0 1 0 50 0 a25 25 0 1 0 -50 0" fill="none" stroke="#AECBEA" stroke-width="18"/></g>' for x,y in[(-218,77),(424,77),(103,-25),(103,179)])+f'</svg></div></div><p class="note">{T("المساحة دي حد أدنى. سيب أكتر كل ما تقدر.","This is the minimum. Leave more whenever you can.")}</p>'
    size='<div class="grid g3">'+''.join(f'<div class="box" style="display:flex;flex-direction:column"><div class="stage on-white" style="flex:1;min-height:130px">{img(f,"",f"width:{px}px;max-width:none")}</div><div class="cap"><strong>{t}</strong><p>{px}px {T("على الشاشة","on screen")}، {mm}mm {T("في الطباعة","in print")}</p></div></div>'.replace('،',T('،',',')) for f,px,mm,t in[('comnt-primary-color',140,37,T('الأساسي','Primary')),('comnt-horizontal-color',110,29,T('الأفقي','Horizontal')),('comnt-mark-color',24,6,T('العلامة لوحدها','Mark alone'))])+'</div>'
    base=lambda s='',v='color':img('comnt-primary-'+v,'',"width:min(210px,100%);"+s)
    recol=lambda a,b,c:logos.primary('color').replace('#7BB526',a).replace('#347403',b).replace('#22375C',c)
    outl=f'<svg viewBox="-4 4 412 110" style="width:min(230px,100%)" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="{logos.CO} {logos.MNT}" stroke="#22375C" stroke-width="18"/><path d="{logos.CO} {logos.MNT}" stroke="#fff" stroke-width="12"/></g></svg>'
    vein=f'<svg viewBox="0 7 102 96" style="width:130px" aria-hidden="true"><path d="{logos.LEAF}" fill="#7BB526"/><path d="{logos.TAIL}" fill="#7BB526"/><g stroke="#347403" stroke-width="2.4" fill="none" stroke-linecap="round"><path d="M14 78 L88 44 M34 69 L32 42 M50 61 L50 32 M66 54 L68 36 M34 69 L56 80 M50 61 L74 64"/></g></svg>'
    lf=LEAF('#347403','style="width:58px;position:absolute;{}"')
    busy='<div style="position:absolute;inset:0;overflow:hidden">'+''.join(LEAF(c,f'style="position:absolute;width:74px;left:{x}%;top:{y}%"') for x,y,c in[(-6,2,'#347403'),(22,-14,'#7B4B2A'),(50,6,'#22375C'),(78,-6,'#347403'),(4,56,'#AECBEA'),(34,64,'#347403'),(62,52,'#7B4B2A'),(86,58,'#22375C')])+'</div>'+base('position:relative')
    bad='<div class="grid g3 keep">'+dd(0,base('transform:rotate(-12deg)'),T('متميّلوش.','Don’t tilt it.'),'white')+dd(0,base('transform:scale(1,1.7)'),T('متمطّوش.','Don’t stretch it.'),'white')+dd(0,base('filter:drop-shadow(0 9px 5px #0008)'),T('متضيفش ظل.','Don’t add a shadow.'),'white')+dd(0,recol('#AECBEA','#7B4B2A','#4A5D80').replace('<svg','<svg style="width:min(210px,100%)"'),T('متغيّرش الألوان.','Don’t recolour it.'),'white')+dd(0,outl,T('متفرّغوش.','Don’t outline it.'),'white')+dd(0,vein,T('مفيش عروق جوّه الورقة. النقط التلاتة بس.','No veins in the leaf. Three dots only.'),'white')+dd(0,base(),T('الملوّن مش على النعناع.','No full color on mint.'),'mint')+dd(0,base(),T('الملوّن مش على الكحلي.','No full color on navy.'),'navy')+dd(0,busy,T('مش فوق زحمة.','Not on a busy ground.'),'cream').replace('class="stage','style="position:relative" class="stage')+'</div>'
    mot=f'<div class="grid g2"><div class="box"><div class="stage on-paper"><img class="anim" data-logo="comnt-logo-animated" src="/assets/logo/comnt-logo-animated.svg" alt="{T("اللوجو المتحرك على الورق","Animated logo on paper")}"></div></div><div class="box"><div class="stage on-navy"><img class="anim" data-logo="comnt-logo-animated-reverse" src="/assets/logo/comnt-logo-animated-reverse.svg" alt="{T("اللوجو المتحرك على الكحلي","Animated logo on navy")}"></div></div></div><div class="acts"><button class="btn" type="button" data-replay>{T("شغّلها تاني","Play again")}</button><a class="btn" href="/assets/logo/comnt-logo-animated.svg" download>{T("حمّل نسخة الورق","Download for paper")}</a><a class="btn" href="/assets/logo/comnt-logo-animated-reverse.svg" download>{T("حمّل نسخة الكحلي","Download for navy")}</a></div>'
    co=f'<div class="box"><div class="stage on-white"><div style="display:flex;align-items:center;gap:clamp(20px,4vw,42px);flex-wrap:wrap;justify-content:center">{img("comnt-horizontal-color",T("كومنت","Comnt"),"height:64px;max-height:none")}<span style="width:3px;height:64px;background:var(--navy);border-radius:3px"></span><span style="height:64px;display:grid;place-items:center;border:3px dashed var(--navy-soft);border-radius:14px;padding:0 26px;font-weight:700">{T("لوجو الشريك","Partner logo")}</span></div></div></div><p class="note">{T("نفس الارتفاع البصري، بينهم خط كحلي، والمسافة من كل ناحية قد حرف o. لو الشريك بلون واحد، استخدم نسختنا الكحلي.","Match the visual height, separate with a navy line, and leave one letter o on each side. If the partner logo is one color, use our navy version.")}</p>'
    return T('علامتنا ورقة نعناع وفقاعة كومنت في نفس الوقت. من بعيد ورقة، ومن قريب حد بيكتبلك.','Our mark is a mint leaf and a comment bubble at once. From afar it’s a leaf; up close, someone is typing to you.'),[
     ('idea',T('الفكرة','The idea'),'',idea),('family',T('العيلة','The family'),T('كل ملف جاهز بـSVG للتصميم والويب، وPNG بخلفية شفافة. الباقة فيها كل النسخ بكل الألوان.','Every file comes as SVG for design and web, and PNG with a clear background. The pack holds every version in every color.'),family),
     ('grounds',T('اختار الخلفية','Pick a ground'),T('دوس على الخلفية اللي عندك، وهنقولك أنهي ملف.','Tap the ground you have and we’ll show the right file.'),ground),
     ('space',T('المساحة الفاضية','Clear space'),T('سيب حوالين اللوجو مساحة قد حرف o، ومفيش أي حاجة تدخلها.','Keep one letter o of empty space on every side. Nothing enters it.'),clear),
     ('size',T('أصغر مقاس','Smallest size'),T('أصغر من كده النقط بتقفل والكلام بيضيع.','Below this the dots close up and the letters blur.'),size),
     ('misuse',T('الاستخدام الغلط','Misuse'),T('اللوجو بيتحط زي ما هو. لو محتاج نسخة مش موجودة، اطلبها بدل ما تعدّل.','Place the logo as it is. If you need a version that isn’t here, ask for it.'),bad),
     ('motion',T('اللوجو المتحرك','Logo in motion'),T('الورقة بتنط، الحروف بتترسم، والنقط بتفضل تكتب. لبداية الفيديو ونهايته.','The leaf pops, the letters draw themselves and the dots keep typing. For video intros and end screens.'),mot),
     ('partners',T('مع شريك','With a partner'),'',co)]

def colors():
    rt=f'<div class="ratio"><div class="on-paper" style="flex:60"><b>60%</b>{T("ورق وكريمي","Paper and cream")}</div><div class="on-mint" style="flex:22"><b>20%</b>{T("نعناع","Mint")}</div><div class="on-navy" style="flex:18"><b>15%</b>{T("كحلي","Navy")}</div><div class="on-sky" style="flex:8;padding-inline:12px"><b>5%</b>{T("لمسة","Accent")}</div></div><p class="note">{T("النعناع مع لونين مساعدين بالكتير في الصفحة الواحدة. في سن 6–11 مسموح النعناع ياخد الخلفية كلها. والسلمون للتنبيه بس: كلمة أو علامة صغيرة، ومش في رسمة ولا أيقونة ولا غلاف. ومفيش أخضر على أخضر: فوق النعناع بنحط كحلي أو ورق.","Mint plus two supporting colors at most on one page. For ages 6–11 mint may fill the whole ground. Salmon is for alerts only: one word or small mark, never in a drawing, an icon or a cover. And never green on green: on mint we place navy or paper.")}</p>'
    sw='<div class="grid g3">'+''.join(f'<div class="sw"><div class="sw__c" style="background:{h};color:{H[t]}">{T(a,e)}</div><div class="sw__d"><p>{T(ra,re_)}</p><dl class="codes"><div><dt>HEX</dt><dd>{h}</dd></div><div><dt>RGB</dt><dd>{", ".join(map(str,rgb(h)))}</dd></div><div><dt>CMYK</dt><dd>{", ".join(map(str,cmyk(h)))}</dd></div></dl><button class="btn" type="button" data-copy="{h}">{T("انسخ","Copy")} <span class="ltr">{h}</span></button></div></div>' for k,h,a,e,t,ra,re_ in COL)+f'</div><p class="note">{T("أرقام CMYK محسوبة من لون الشاشة. قبل أي طباعة كبيرة اطلب عينة من المطبعة.","CMYK values are calculated from the screen color. Ask your printer for a proof before a big run.")}</p>'
    dr='<div class="drw">'+''.join(f'<div class="sw"><div class="sw__c" style="background:{h};color:#22375C">{T(a,e)}</div><div class="sw__d"><p>{T(d,de)}</p><button class="btn" type="button" data-copy="{h}" style="margin-top:14px">{T("انسخ","Copy")} <span class="ltr">{h}</span></button></div></div>' for k,h,a,e,d,de in DRAW)+'</div><div class="box" style="margin-top:18px"><div class="stage on-cream"><div class="icd" style="margin:0;justify-content:center">'+''.join(f'<span>{ICONS["spot"][n]}</span>' for n in('lamp','heart','brain','rocket','water','muscle','magnet','plant'))+'</div></div></div>'
    prs=[('navy','paper'),('navy','mint-cream'),('navy','sky'),('navy','mint'),('navy','salmon'),('mint-deep','paper'),('paper','cinnamon'),('mint','navy'),('paper','mint'),('mint-deep','mint'),('mint','paper'),('cinnamon','navy')]
    nm={c[0]:T(c[2],c[3]) for c in COL}
    def verdict(r): return T('لكل الكلام','For all text') if r>=4.5 else T('للعناوين الكبيرة بس','Large headlines only') if r>=3 else T('ممنوع للكلام','Never for text')
    cx='<div class="cx">'+''.join(f'<div style="background:{H[g]};color:{H[t]}"><b>{T(f"{nm[t]} على {nm[g]}",f"{nm[t]} on {nm[g].lower()}")}</b><small style="background:#fff;color:#22375C;border-radius:14px;padding:6px 12px"><bdi class="ltr">{int(ratio(H[t],H[g])*10)/10}:1</bdi><br>{verdict(ratio(H[t],H[g]))}</small></div>' for t,g in prs)+f'</div><p class="note">{T("أشهر غلطة: كلام أبيض على النعناع. الكلام على النعناع كحلي دايمًا.","The most common mistake is white text on mint. Text on mint is always navy.")}</p>'
    th=lambda bg,ra,ink,mut,acc,name,l:f'<div class="box" style="background:{bg};color:{ink}"><div class="pad"><h3>{name}</h3><p style="color:{mut};margin:6px 0 20px">{l}</p><div style="background:{ra};border-radius:20px;padding:20px 22px;border:3px solid {"#22375C" if bg!="#22375C" else "#4A5D80"}"><p style="font-weight:700;margin-bottom:14px">{T("كام نيوتن محتاجين هنا؟","How many newtons do we need here?")}</p><span class="fake" style="color:#22375C">{T("جاوب","Answer")}</span></div></div></div>'
    thm='<div class="grid g2">'+th('#FFFBF3','#FFFFFF','#22375C','#4A5D80','#347403',T('الفاتح','Light'),T('الأساسي. ورق، وحبر كحلي.','The default. Paper ground, navy ink.'))+th('#22375C','#2C4470','#FFFBF3','#C5D0E2','#7BB526',T('الغامق','Dark'),T('كحلي بدل الأسود، والنعناع بيفضل زي ما هو.','Navy in place of black. Mint stays the same.'))+'</div>'
    btn=lambda bg,c,b='3px solid #22375C':f'<span style="background:{bg};color:{c};border:{b};border-radius:99px;padding:12px 26px;font-weight:700">{T("ابدأ الدرس","Start lesson")}</span>'
    bad='<div class="grid g3 keep">'+dd(1,btn('#7BB526','#22375C'),T('كحلي على نعناع.','Navy on mint.'))+dd(0,btn('#7BB526','#fff'),T('أبيض على نعناع مش بيتقري.','White on mint is hard to read.'))+dd(0,btn('linear-gradient(90deg,#7BB526,#AECBEA)','#22375C'),T('مفيش تدرّج. كل لون سادة.','No gradients. Every fill is flat.'))+dd(0,'<div style="display:flex">'+''.join(f'<span style="width:34px;height:96px;background:{H[c]}"></span>' for c in('mint','sky','cream','cinnamon','mint-deep','navy'))+'</div>',T('مش كل الألوان مع بعض.','Not every color at once.'))+dd(0,btn('#F32C22','#FFFBF3'),T('مفيش أحمر صريح. التنبيه سلمون.','No pure red. Alerts are salmon.'))+dd(0,LEAF('#347403','style="width:110px"'),T('مفيش أخضر على أخضر.','No green on green.'),'mint')+'</div>'
    mas=[('#1C2E4E',T('النضارة','Glasses')),('#AFB5BB',T('الشعر','Hair')),('#F6CDAC',T('البشرة','Skin')),('#A93E1E',T('الشاي','Tea'))]
    ms='<div class="box" style="display:grid;grid-template-columns:minmax(120px,190px) 1fr;align-items:end"><div class="on-mintcream" style="align-self:stretch;display:flex;align-items:flex-end;padding:18px 18px 0;border-inline-end:var(--line)">'+mint('tea',T('دكتور نعناع','Dr. Mint'))+'</div><div class="pad" style="align-self:center"><p style="margin-bottom:18px">'+T('الألوان دي عايشة جوّه رسمة دكتور نعناع والخمسينة بس. متستخدمهاش في خلفية ولا كلام.','These live inside the Dr. Mint and khamseena drawings only. Never use them for grounds or text.')+'</p><div style="display:flex;flex-wrap:wrap;gap:10px 22px">'+''.join(f'<div style="display:flex;gap:10px;align-items:center"><span style="width:40px;height:40px;border-radius:50%;background:{h};border:var(--line)"></span><span style="line-height:1.35"><b>{n}</b><br><span class="ltr" style="font-size:15px">{h}</span></span></div>' for h,n in mas)+'</div></div></div>'
    dl='<div class="box"><table class="tbl"><tbody>'+''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td style="width:1%"><a class="btn" href="/downloads/{f}" download>{T("حمّل","Download")}</a></td></tr>' for a,b,f in[(T('للمواقع','For websites'),T('متغيرات CSS جاهزة','Ready CSS variables'),'comnt-tokens.css'),(T('للأدوات والـAI','For tools and AI'),T('كل القيم في ملف JSON','Every value in one JSON file'),'comnt-tokens.json'),(T('لـXournal++ وInkscape وGIMP','For Xournal++, Inkscape, GIMP'),T('باليتة GPL','GPL palette'),'comnt-palette.gpl')])+'</tbody></table></div>'
    return T('تسعة ألوان، كلها خارجة من ورقة النعناع ولبس دكتور نعناع. النعناع بيقود، والكحلي بيكتب، والباقي بيساعد.','Nine colors, all taken from a mint leaf and Dr. Mint’s outfit. Mint leads, navy writes, the rest support.'),[
     ('mix',T('الخلطة','The mix'),T('النسب دي تقريبية، بس بتخلي أي صفحة تبان كومنت من بعيد.','Rough proportions that make any page look like Comnt from across the room.'),rt),
     ('palette',T('التسعة','The nine'),T('دوس على الكود عشان تنسخه.','Tap a code to copy it.'),sw),
     ('drawing',T('ألوان الرسم','Drawing colors'),T('خمس ألوان مشبّعة عشان الأيقونات والمشاهد تنوّر. جوّه الرسمة بس: مش خلفية، ولا كلام، ولا زرار.','Five rich colors that bring icons and scenes to life. Inside drawings only: never a ground, text or a button.'),dr),
     ('contrast',T('الكلام على الألوان','Text on color'),T('الأرقام دي نسبة التباين. 4.5 أو أكتر يعني الكل يقدر يقرا بسهولة.','These are contrast ratios. 4.5 or more means everyone can read it easily.'),cx),
     ('themes',T('الفاتح والغامق','Light and dark'),'',thm),('misuse',T('صح وغلط','Do and don’t'),'',bad),('mascot',T('ألوان دكتور نعناع','Dr. Mint’s own colors'),'',ms),('files',T('الملفات','Files'),'',dl)]

def typography():
    fams=[('var(--poster)',400,'Lalezar',T('للبوستر','Poster'),T('كلمة أو اتنين بصوت عالي، بروح إعلانات الشاي القديمة. عربي بس، ومش للفقرات.','One or two loud words, in the spirit of old tea ads. Arabic only, never for paragraphs.'),'شاي في الخمسينة','navy','https://fonts.google.com/specimen/Lalezar'),
      ('var(--brand)',800,'Baloo Bhaijaan 2',T('للعناوين','Headlines'),T('عيلة واحدة للعربي والإنجليزي، فالعنوانين بيبقوا إخوات. أوزان 700 و800.','One family for Arabic and Latin, so both headlines are siblings. Weights 700 and 800.'),'نفهمها Together','mint','https://fonts.google.com/specimen/Baloo+Bhaijaan+2'),
      ("'IBM Plex Sans Arabic'",500,'IBM Plex Sans Arabic',T('للكلام العربي','Arabic text'),T('واضح في الفقرات الطويلة والمقاسات الصغيرة. أوزان 400 و500 و700.','Clear in long paragraphs and small sizes. Weights 400, 500, 700.'),'خلّينا نجرّبها سوا','sky','https://fonts.google.com/specimen/IBM+Plex+Sans+Arabic'),
      ("'DM Sans'",500,'DM Sans',T('للإنجليزي والأرقام','Latin and numbers'),T('الكلام الإنجليزي، وكل الأرقام والوحدات حتى جوّه العربي.','English text, plus every number and unit, even inside Arabic.'),'F = m a = 20 N','cream','https://fonts.google.com/specimen/DM+Sans')]
    fm='<div class="grid g2">'+''.join(f'<div class="box" style="display:flex;flex-direction:column"><div class="stage on-{g}" style="flex:1"><p style="font-family:{f};font-weight:{w};font-size:clamp(36px,4vw,54px);line-height:1.25;text-align:center" dir="{"ltr" if "F =" in s else "rtl"}">{s}</p></div><div class="cap"><strong>{n}</strong><p><b>{r}.</b> {d}</p><div class="acts"><a class="btn" href="{l}" target="_blank" rel="noopener">{T("افتحه في Google Fonts","Open in Google Fonts")}</a></div></div></div>' for f,w,n,r,d,s,g,l in fams)+'</div>'
    sc=[(T('بوستر','Poster'),'Lalezar 400',110,'1.0','400 clamp(54px,8vw,110px)/1.05 var(--poster)','سيب كومنت!'),(T('عنوان كبير','Hero'),'Baloo 800',96,'1.0','800 clamp(46px,7vw,96px)/1.05 var(--brand)',T('القوة بتحرّك','Forces move')),(T('عنوان 1','Heading 1'),'Baloo 800',56,'1.1','800 clamp(36px,4.4vw,56px)/1.15 var(--brand)',T('التيار الكهربي','Electric current')),(T('عنوان 2','Heading 2'),'Baloo 700',36,'1.15','700 clamp(28px,3vw,36px)/1.2 var(--brand)',T('شدة التيار بتتقاس إزاي؟','How do we measure current?')),(T('كلام','Body'),'Plex / DM Sans 400',18,'1.55','400 18px/1.75 var(--body)',T('التيار هو كمية الشحنة اللي بتعدّي من نقطة في الثانية. كل ما الشحنة تعدّي أسرع، التيار يزيد.','Current is how much charge passes a point each second. The faster charge passes, the higher the current.')),(T('زرار','Button'),'Plex / DM Sans 700',16,'1.3','700 16px/1.3 var(--body)',T('ابدأ الدرس','Start lesson')),(T('تعليق صغير','Caption'),'Plex / DM Sans 500',13,'1.4','500 13px/1.5 var(--body)',T('شكل 1: دائرة بسيطة فيها لمبة','Figure 1: a simple circuit with one bulb'))]
    scl='<dl style="border-top:var(--line)">'+''.join(f'<div class="spec"><dt><b>{n}</b><span class="ltr" style="display:block;text-align:{T("right","left")}">{f}</span><span class="ltr" style="display:block;text-align:{T("right","left")}">{px}px / {lh}</span></dt><dd style="font:{css}">{t}</dd></div>' for n,f,px,lh,css,t in sc)+f'</dl><p class="note">{T("على الموبايل: البوستر والعناوين الكبيرة بتنزل للنص تقريبًا، والكلام مينزلش عن 16px.","On phones, posters and big headings drop to about half. Body text never goes below 16px.")}</p>'
    ph=T('اكتب جملتك هنا','Type your line here'); seg.sel=1
    ts=f'<div class="tester"><label><span style="font-weight:700;display:block;margin-bottom:8px">{T("الجملة","Your line")}</span><input type="text" maxlength="70" placeholder="{ph}" autocomplete="off"></label><div style="margin-top:14px">'+seg('ty',[('p','Lalezar',"data-font='400 clamp(48px,8vw,104px)/1.15 var(--poster)'"),('h','Baloo 800',"data-font='800 clamp(42px,7vw,88px)/1.15 var(--brand)'"),('b',T('كلام','Body'),"data-font='400 clamp(20px,2.4vw,28px)/1.75 var(--body)'")],'',T('الخط','Font'))+f'</div><div class="tester__out"><p dir="auto" style="font:800 clamp(42px,7vw,88px)/1.15 var(--brand)" aria-live="off">{ph}</p></div></div>'; seg.sel=0
    bi=lambda a,e,sa,se:f'<div style="display:grid;gap:4px;text-align:center"><p lang="ar" dir="rtl" style="font:700 {sa}px/1.35 var(--brand)">{a}</p><p lang="en" dir="ltr" style="font:700 {se}px/1.35 var(--brand)">{e}</p></div>'
    pair='<div class="grid g2">'+dd(1,bi('الشغل والطاقة','Work and energy',38,34),T('نفس المقاس، أو الإنجليزي أصغر درجة.','Same size, or English one step smaller.'))+dd(0,bi('الشغل والطاقة','Work and energy',19,44),T('لغة منهم مش هامش للتانية.','Neither language is a footnote.'))+'</div>'
    num='<div class="grid g2">'+dd(1,'<p lang="ar" dir="rtl" style="font-size:25px;font-weight:500;text-align:center">القوة <bdi class="ltr">F = 20 N</bdi> على كتلة <bdi class="ltr">4 kg</bdi></p>',T('أرقام ووحدات إنجليزي، ومسافة قبل الوحدة.','Latin digits and units, with a space before the unit.'))+dd(0,'<p lang="ar" dir="rtl" style="font-size:25px;font-weight:500;text-align:center">القوة ق = ٢٠نيوتن على كتلة ٤كجم</p>',T('مش أرقام هندي، ومش رموز معرّبة.','No Arabic-Indic digits or translated symbols.'))+'</div>'
    q=T('ليه بنطفو في البحر الميت؟','Why do we float in the Dead Sea?')
    bad='<div class="grid g3 keep">'+dd(0,f'<p style="font:400 19px/1.6 var(--poster);text-align:center" lang="ar" dir="rtl">الضغط بيزيد كل ما ننزل في المية، وده سبب إن السد أعرض من تحت.</p>',T('Lalezar مش للفقرات.','No Lalezar for paragraphs.'))+dd(0,'<p style="font:700 30px/1.3 var(--brand);" lang="ar" dir="rtl">ا ل ض غ ط</p>',T('متباعدش الحروف العربي، بتتقطع.','Never letterspace Arabic. It breaks the joins.'))+dd(0,'<p style="font:700 30px/1.3 var(--brand);font-style:italic;transform:skewX(-14deg)" lang="ar" dir="rtl">الضغط</p>',T('مفيش عربي مايل.','No slanted Arabic.'))+dd(0,f'<p style="font:700 27px/.78 var(--brand);text-align:center;max-width:170px">{q}</p>',T('سيب نفس بين السطور.','Give the lines room to breathe.'))+dd(0,'<p style="font:900 36px/1.2 Impact,Arial Black,sans-serif">Pressure</p>',T('مفيش خط من برّه الأربعة.','No fonts outside the four.'))+dd(0,'<p style="font:800 34px/1.2 var(--brand);-webkit-text-stroke:2px #7B4B2A">Pressure</p>',T('مفيش حدود على الكلام.','No outlines on text.'))+'</div>'
    return T('أربع خطوط مجانية، وكل واحد ليه شغلانة. العربي والإنجليزي واقفين جنب بعض بنفس القوة.','Four free fonts, each with one job. Arabic and English stand side by side with equal weight.'),[
     ('fonts',T('الخطوط الأربعة','The four fonts'),T('كلها مفتوحة المصدر على Google Fonts، وتقدر تستخدمها في أي شغل.','All open source on Google Fonts and free for any work.'),fm),
     ('scale',T('المقاسات','The scale'),T('المقاس الأول بالبكسل، والتاني ارتفاع السطر.','The first number is pixels, the second is line height.'),scl),
     ('try',T('جرّب بنفسك','Try it'),T('اكتب عنوانك وشوفه بخطوطنا قبل ما تصمم.','Type your headline and see it in our fonts before you design.'),ts),
     ('pairing',T('عربي مع إنجليزي','Arabic with English'),'',pair),('numbers',T('الأرقام والوحدات','Numbers and units'),'',num),('misuse',T('الاستخدام الغلط','Misuse'),'',bad)]

exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage2.py')).read(),'stage2.py','exec'))  # stage 2 pages share these helpers
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage3.py')).read(),'stage3.py','exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'stage4.py')).read(),'stage4.py','exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tour.py')).read(),'tour.py','exec'))
BODY=dict(strategy=strategy,voice=voice,logo=logo,colors=colors,typography=typography,mint=mintpage,illustration=illus,icons=icons,leaf=leafpage,motion=motion,social=socialpage,video=videopage,print=printpage,apps=appspage,subjects=subjectspage,files=filespage,check=checkpage,ai=aipage,log=logpage)
def shell(k,title,desc,main):
    path=k+'/' if k else ''; other=('/en/' if LANG=='ar' else '/')+path
    lk=lambda p:f'<a href="{u(p[0])}"{" aria-current=page" if p[0]==k else ""}>{T(p[1],p[2])}</a>'
    nav=f'<a href="{u("")}"{" aria-current=page" if not k else ""}>{T("الرئيسية","Home")}</a><a href="{u("tour")}">{T("الجولة","The tour")}</a><small>{T("الأساس","The basics")}</small>'+''.join(map(lk,PAGES[:5]))+f'<small>{T("الشخصية","The character")}</small>'+''.join(map(lk,PAGES[5:10]))+f'<small>{T("التطبيق","In use")}</small>'+''.join(map(lk,PAGES[10:15]))+f'<small>{T("الأدوات","Tools")}</small>'+''.join(map(lk,PAGES[15:]))
    lg=T('comnt-arabic-color','comnt-primary-color'); full=f'{title} | '+T('هوية كومنت أكاديمي','Comnt Academy brand guidelines') if k else T('هوية كومنت أكاديمي: المرجع الرسمي','Comnt Academy brand guidelines')
    return f'''<!doctype html>
<html lang="{LANG}" dir="{T('rtl','ltr')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{full}</title><meta name="description" content="{escape(desc)}"><meta name="theme-color" content="#FFFBF3">
<link rel="canonical" href="{SITE}{u('')}{path}"><link rel="alternate" hreflang="ar" href="{SITE}/{path}"><link rel="alternate" hreflang="en" href="{SITE}/en/{path}">
<meta property="og:title" content="{full}"><meta property="og:description" content="{escape(desc)}"><meta property="og:image" content="{SITE}/assets/og.png"><meta property="og:url" content="{SITE}{u('')}{path}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="/assets/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script>(function(d){{var s;try{{s=localStorage.getItem('comnt-motion')}}catch(e){{}}d.dataset.motion=s||(matchMedia('(prefers-reduced-motion:reduce)').matches?'off':'on')}})(document.documentElement)</script><link rel="preload" href="/assets/fonts/{T('lalezar-arabic-400-normal','baloo-bhaijaan-2-latin-wght-normal')}.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="/assets/site.css?v={VER}">{'<link rel="stylesheet" href="/downloads/comnt-ui.css?v='+VER+'">' if k=='apps' else ''}<script src="/assets/site.js?v={VER}" defer></script></head>
<body><a class="skip" href="#main">{T('روح للمحتوى','Skip to content')}</a>
<header class="top"><a href="{u('')}">{img(lg,T('كومنت: الرئيسية','Comnt: home'))}</a><button class="btn menu" type="button" aria-expanded="false" data-open="{T('القايمة','Menu')}" data-close="{T('اقفل','Close')}">{T('القايمة','Menu')}</button></header>
<div class="side"><a class="side__logo" href="{u('')}">{img(lg,T('كومنت: الرئيسية','Comnt: home'))}</a><nav class="nav" aria-label="{T('الأقسام','Sections')}">{nav}</nav><div class="side__foot"><a class="lang" href="{other}" lang="{T('en','ar')}" hreflang="{T('en','ar')}">{T('English','عربي')}</a><button class="motion motion-btn" type="button">{T('الحركة','Motion')}</button><span><a href="{u('log')}">{T('الإصدار','Version')} {ver()}</a></span></div></div>
<main id="main" tabindex="-1"><div class="wrap">{main}</div></main>
<footer class="foot"><div class="wrap"><span>{T('اللوجو ودكتور نعناع ملك كومنت أكاديمي.','The logo and Dr. Mint belong to Comnt Academy.')}</span><a href="https://comnt.samueledward.com/">{T('روح لموقع كومنت','Go to Comnt')}</a></div></footer>
<div class="toast" role="status" data-ok="{T('اتنسخ','Copied')}" data-son="{T('شغّل الحركة','Turn motion on')}" data-soff="{T('وقّف الحركة','Turn motion off')}" data-got="{T('نزلت','Downloaded')}" data-fail="{T('الصورة منزلتش. جرّب تاني، أو نزّل SVG.','The picture didn’t download. Try again, or get the SVG.')}" data-no="{T('المتصفح منع النسخ. حدّد الكود وانسخه بإيدك.','Your browser blocked copying. Select the code and copy it.')}"></div></body></html>'''
def write(p,s):
    if p.endswith('html'): s=re.sub(r'(\d+–\d+(?:px)?|Xournal\+\+)','\u2066\\1\u2069',s)  # keep ranges in order inside Arabic
    os.makedirs(os.path.dirname(p) or '.',exist_ok=True); open(p,'w').write(s)
def assets2():
    here=os.path.dirname(os.path.abspath(__file__))
    shutil.copy(here+'/comnt-ui.css',P+'/downloads/comnt-ui.css')
    strip=lambda s:re.sub(r'@media \(prefers-reduced-motion:reduce\)\{(?:[^{}]|\{[^{}]*\})*\}','',s)
    off='<style>*{animation:none!important}.eb,.m2{opacity:0}</style></svg>'
    for f in glob.glob(here+'/mint-source/*/*.svg'):
        n=os.path.basename(f); s=open(f).read()
        if '/poses/' in f: write(f'{P}/assets/mint/{n}',re.sub('</svg>\\s*$',off,s)); n='pose-'+n
        write(f'{P}/assets/mint/face/{n}',s); write(f'{P}/assets/mint/live/{n}',strip(s)); write(f'{P}/assets/mint/still/{n}',re.sub('</svg>\\s*$',off,s))
    for n in('comnt-logo-animated','comnt-logo-animated-reverse'):
        s=open(f'{P}/assets/logo/{n}.svg').read(); write(f'{P}/assets/logo/live/{n}.svg',strip(s)); write(f'{P}/assets/logo/still/{n}.svg',re.sub('</svg>\\s*$','<style>*{animation:none!important;stroke-dashoffset:0!important;opacity:1!important}</style></svg>',s))
    for n,*_ in A.SCENES: write(f'{P}/assets/art/comnt-{n}.svg',A.svg(n))
    d=P+'/downloads'; os.makedirs(d,exist_ok=True); tmp='/tmp/comnt-png'; os.makedirs(tmp,exist_ok=True)
    def png(src,w): o=f"{tmp}/{os.path.basename(src)[:-4]}-{w}.png"; logos.subprocess.run(['rsvg-convert','-w',str(w),src,'-o',o],check=True); return o
    with zipfile.ZipFile(d+'/dr-mint-pack.zip','w',zipfile.ZIP_DEFLATED) as z:
        for g,name in(('mint-source/poses','poses'),('mint-source/faces','faces')):
            for f in sorted(glob.glob(f'{here}/{g}/*.svg')):
                n='dr-mint-'+('face-' if name=='faces' else '')+os.path.basename(f)[:-4]; z.write(f,f'SVG/{name}/{n}.svg'); z.write(png(f,1200),f'PNG/{name}/{n}.png')
    with zipfile.ZipFile(d+'/comnt-illustrations.zip','w',zipfile.ZIP_DEFLATED) as z:
        for n,*_ in A.SCENES: f=f'{P}/assets/art/comnt-{n}.svg'; z.write(f,f'SVG/comnt-{n}.svg'); z.write(png(f,1600),f'PNG/comnt-{n}.png')
    with zipfile.ZipFile(d+'/comnt-icons.zip','w',zipfile.ZIP_DEFLATED) as z:
        for k in ICONS:
            for n,s in ICONS[k].items(): z.writestr(f'{"colored" if k=="spot" else "line"}/{n}.svg',icon_file(k,s))
def icon_file(k,s):
    s=re.sub(r' (class|aria-hidden)="[^"]*"','',s,count=2).replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" ',1)
    return s if k=='spot' else s.replace('<svg ','<svg fill="none" stroke="#22375C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" ',1)
def build():
    global LANG
    logos.build(P+'/assets/logo')
    assets2()
    for LANG in('ar','en'):
        root=P+('' if LANG=='ar' else '/en')
        write(root+'/index.html',shell('',T('الرئيسية','Home'),T('المرجع الرسمي لهوية كومنت أكاديمي: اللوجو، الألوان، الخطوط، الصوت، وملفات التحميل.','The official Comnt Academy brand guidelines: logo, colors, fonts, voice and downloads.'),home()))
        for i,(k,a,e,da,de,c) in enumerate(PAGES):
            intro,secs=BODY[k]()
            toc=f'<nav class="toc" aria-label="{T("في الصفحة دي","On this page")}">'+''.join(f'<a href="#{s[0]}"><b class="ltr">{n}.0</b>{s[1]}</a>' for n,s in enumerate(secs,1))+'</nav>'
            nx=(PAGES+[('','الرئيسية','Home')])[i+1]
            m=f'<header class="cover cover--{c}"><div class="cover__art">{art(k)}</div><h1>{T(a,e)}</h1></header><div class="intro"><p>{intro}</p>{toc}</div>'+''.join(sec(n,*s) for n,s in enumerate(secs,1))+f'<a class="nextpage" href="{u(nx[0])}"><span><small>{T("اللي بعده","Next") if nx[0] else T("ارجع","Back to")}</small>{T(nx[1],nx[2])}</span></a>'
            write(f'{root}/{k}/index.html',shell(k,T(a,e),T(da,de),m))
        write(f'{root}/tour/index.html',tourpage())
    LANG='ar'; d=P+'/downloads'; os.makedirs(d,exist_ok=True)
    write(d+'/comnt-tokens.css','/* Comnt Academy colors and type. brand.comnt.samueledward.com */\n:root {\n'+''.join(f'  --comnt-{k}: {h};\n' for k,h in H.items())+'  /* inside icons and drawings only */\n'+''.join(f'  --comnt-draw-{k}: {h};\n' for k,h,*_ in DRAW)+'  --comnt-font-poster: "Lalezar", "Baloo Bhaijaan 2", sans-serif;\n  --comnt-font-brand: "Baloo Bhaijaan 2", "DM Sans", sans-serif;\n  --comnt-font-body: "DM Sans", "IBM Plex Sans Arabic", sans-serif;\n  --comnt-radius: 28px;\n  --comnt-outline: 3px solid var(--comnt-navy);\n}\n')
    write(d+'/comnt-tokens.json',json.dumps({'version':ver(),'colors':{k:{'hex':h,'rgb':rgb(h),'cmyk':cmyk(h),'name':{'ar':a,'en':e},'use':{'ar':ra,'en':re_}} for k,h,a,e,t,ra,re_ in COL},'drawing':{k:{'hex':h,'name':{'ar':a,'en':e},'use':{'ar':d_,'en':de}} for k,h,a,e,d_,de in DRAW},'fonts':{'poster':'Lalezar','headline':'Baloo Bhaijaan 2','arabic':'IBM Plex Sans Arabic','latin':'DM Sans'},'ages':{'6-11':{'body':'20-22px','maxWords':25,'outline':'4px','radius':'44px'},'12-18':{'body':'17-18px','maxWords':60,'outline':'3px','radius':'28px'},'18+':{'body':'16-17px','maxWords':120,'outline':'2px','radius':'16px'}}},ensure_ascii=False,indent=2))
    write(d+'/comnt-palette.gpl','GIMP Palette\nName: Comnt\nColumns: 3\n#\n'+''.join('%3d %3d %3d\t%s\n'%(*rgb(h),'Comnt '+e) for k,h,a,e,*_ in COL+DRAW))
    with zipfile.ZipFile(d+'/comnt-logo-pack.zip','w',zipfile.ZIP_DEFLATED) as z:
        for f in sorted(glob.glob(P+'/assets/logo/*.*')): z.write(f,('SVG/' if f.endswith('svg') else 'PNG/')+os.path.basename(f))
    tools_out()
    write(P+'/404.html',shell('','404',T('الصفحة مش موجودة','Page not found'),f'<div class="hero" style="min-height:60vh"><div><h1>مفيش صفحة هنا.</h1><p class="l">العنوان اتغيّر أو اتكتب غلط. ارجع للرئيسية واختار القسم.</p><a class="btn btn--go" href="/">الرئيسية</a></div>{mint("think","",style="max-height:420px;width:auto;margin-inline:auto")}</div>'))
    write(P+'/sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}{l}{k}</loc></url>' for l in('/','/en/') for k in['','tour/']+[p[0]+'/' for p in PAGES])+'</urlset>')
    write(P+'/robots.txt',f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
if __name__=='__main__': build(); print('built')

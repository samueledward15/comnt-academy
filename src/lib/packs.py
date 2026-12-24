"""Exports every template with the page's own code: PNG (ar, en, blank), SVG, and PDFs of the two A4 sheets. Run after build.py."""
import base64,functools,glob,http.server,os,re,sys,threading,zipfile
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='public')); threading.Thread(target=srv.serve_forever,daemon=True).start()
b=f'http://127.0.0.1:{srv.server_port}'; out='/tmp/comnt-packs'; os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg=br.new_page()
    for page in('social','video','print','subjects'):
        files=[]
        for l in('/','/en/'):
            pg.goto(b+l+page+'/',wait_until='networkidle'); n=pg.evaluate("document.querySelectorAll('.tp').length")
            for i in range(n):
                name=pg.evaluate("i=>document.querySelectorAll('.tp')[i].dataset.name",i)
                for blank in((False,True) if '--fast' not in sys.argv else (False,)):
                    d=pg.evaluate("([i,k])=>comntPng(document.querySelectorAll('.tp')[i],k)",[i,blank]); f=f'{out}/{name}{"-blank" if blank else ""}.png'
                    open(f,'wb').write(base64.b64decode(d.split(',')[1])); files.append((f,('blank/' if blank else 'ready/')+os.path.basename(f)))
                f=f'{out}/{name}.svg'; open(f,'w').write(pg.evaluate("i=>{const s=document.querySelectorAll('.tp')[i].querySelector('.tp__s svg').cloneNode(true);s.querySelectorAll('[data-o]').forEach(g=>{g.removeAttribute('data-o');g.removeAttribute('data-t')});return new XMLSerializer().serializeToString(s)}",i)); files.append((f,'svg/'+os.path.basename(f)))
                if name[6:-3] in('certificate','worksheet'):
                    q=br.new_page(); q.goto(b+l+page+'/',wait_until='networkidle'); land='certificate' in name
                    q.evaluate("async i=>{const s=document.querySelectorAll('.tp')[i].querySelector('.tp__s svg');document.body.innerHTML='';document.body.style.cssText='margin:0;background:none';s.style.cssText='display:block;width:100vw;height:auto';document.body.append(s);await document.fonts.ready}",i)
                    w,h=('297mm','210mm') if land else('210mm','297mm'); q.pdf(path=f'public/downloads/comnt-{name[6:]}.pdf',width=w,height=h,print_background=True,page_ranges='1',margin=dict(top='0',right='0',bottom='0',left='0')); q.close()
        if page!='subjects':
            with zipfile.ZipFile(f'public/downloads/comnt-{page}-pack.zip','w',zipfile.ZIP_DEFLATED) as z:
                for f,a in files: z.write(f,a)
    br.close()
R='public/'
with zipfile.ZipFile(R+'downloads/comnt-brand-kit.zip','w',zipfile.ZIP_DEFLATED) as z:
    for pack,folder in(('comnt-logo-pack.zip','1-logos'),('dr-mint-pack.zip','2-dr-mint'),('comnt-icons.zip','3-icons'),('comnt-illustrations.zip','4-illustrations')):
        with zipfile.ZipFile(R+'downloads/'+pack) as q:
            for n in q.namelist(): z.writestr(f'{folder}/{n}',q.read(n))
    for f in('comnt-tokens.css','comnt-tokens.json','comnt-palette.gpl','comnt-ui.css'): z.write(R+'downloads/'+f,'5-colors-and-code/'+f)
    for f in sorted(glob.glob(out+'/comnt-*.svg')): z.write(f,'6-templates-svg/'+os.path.basename(f))
    for f in sorted(glob.glob(R+'downloads/*.pdf')): z.write(f,'6-templates-pdf/'+os.path.basename(f))
    z.write(R+'brand.md','brand-rules.md')

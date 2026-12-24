import sys,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory='public'));threading.Thread(target=srv.serve_forever,daemon=True).start()
b=f'http://127.0.0.1:{srv.server_port}'; os.makedirs('shots',exist_ok=True)
pages=sys.argv[1].split(','); 
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for n,w,h in(('d',1360,820),('m',390,844)):
        if len(sys.argv)>2 and n not in sys.argv[2]: continue
        pg=br.new_page(viewport=dict(width=w,height=h)); errs=[]
        pg.on('console',lambda m:m.type=='error' and errs.append(m.text)); pg.on('response',lambda r:r.status>=400 and errs.append(r.url))
        for u in pages:
            pg.goto(b+u,wait_until='networkidle'); pg.wait_for_timeout(3000 if 'logo' in u else 300)
            over=pg.evaluate("()=>{const W=innerWidth;return [document.documentElement.scrollWidth-W,[...document.querySelectorAll('main *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>W+2||r.left<-2)&&!e.closest('.cover__art,.tile__art,.scroll,.poster,.stage')}).slice(0,5).map(e=>e.tagName+'.'+e.className)]}")
            f='shots/'+n+(u.strip('/').replace('/','_') or 'home')+'.png'; pg.screenshot(path=f,full_page=True); print(n,u,over,errs); errs.clear()
    br.close()

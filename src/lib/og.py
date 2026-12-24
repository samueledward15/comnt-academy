s=open('shot.py').read(); s=s[:s.index("    for n,w,h in")]+"""    pg=br.new_page(viewport=dict(width=1200,height=630)); pg.goto(b+'/_og.html',wait_until='networkidle'); pg.wait_for_timeout(400); pg.screenshot(path='public/assets/og.png'); br.close()
"""
exec(compile(s,'x','exec'))

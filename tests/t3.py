import os as _os
ROOT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_os.makedirs(_os.path.join(ROOT, ".shots"), exist_ok=True)
import asyncio, os, sys
from playwright.async_api import async_playwright
NM=_os.path.join(ROOT,'node_modules')+'/'
async def route(r):
    u=r.request.url
    if 'cdn.jsdelivr.net/npm/three@0.187.0/' in u:
        p=NM+'three/'+u.split('three@0.187.0/')[1]
        await (r.fulfill(path=p, content_type='application/javascript') if os.path.exists(p) else r.abort())
    elif '/KaTeX/0.16.9/' in u:
        p=NM+'katex/dist/'+u.split('/KaTeX/0.16.9/')[1]
        await (r.fulfill(path=p) if os.path.exists(p) else r.abort())
    elif u.startswith('file://'): await r.continue_()
    else: await r.abort()
async def main(ids, shots, w=1440, h=860, lang='uz'):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        pg.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
        await pg.route('**/*', route)
        await pg.goto('file://'+ROOT+'/dist/index.html'); await pg.evaluate(f"localStorage.setItem('matqalqon-lang','{lang}')"); await pg.reload()
        await pg.wait_for_timeout(1500)
        ok = await pg.evaluate("!!window.MQ3")
        print('MQ3', ok, errs[:5])
        n = await pg.evaluate("MQ3.TOPICS.length") if ok else 0
        for i in range(n):
            tid = await pg.evaluate(f"MQ3.TOPICS[{i}].id")
            if ids and tid not in ids: continue
            e0=len(errs)
            await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(500)
            if tid in shots: await pg.screenshot(path=ROOT+f'/.shots/{tid}.png')
            if len(errs)>e0: print(tid, errs[e0:e0+3])
        print('done, errors:', len(errs))
        await b.close()
if __name__=="__main__": ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1] else []
if __name__=="__main__": shots=sys.argv[2].split(',') if len(sys.argv)>2 else []
if __name__=="__main__": asyncio.run(main(ids, shots))

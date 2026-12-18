# Opens every scene (or the ids given) and prints JavaScript errors; optional screenshots to .shots/.
# Usage: python3 tests/tools/open_all_scenes.py [ids,comma,separated] [ids,to,screenshot]
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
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

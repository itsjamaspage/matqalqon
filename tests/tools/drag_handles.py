# Drags every handle in every scene with the mouse and prints which values moved.
# Prints results only; the strict versions of these checks are in tests/check_site.py.
import asyncio, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1440,'height':860}); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.route('**/*', route)
        await pg.goto('file://'+ROOT+'/dist/index.html'); await pg.wait_for_timeout(1500)
        bad=[]
        for i in range(32):
            await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(250)
            tid=await pg.evaluate(f"MQ3.TOPICS[{i}].id")
            hs=await pg.evaluate("MQ3.stage.handlePts()")
            res=[]
            for j,h in enumerate(hs):
                if not h['inside']: res.append('out'); continue
                before=json.dumps(await pg.evaluate("MQ3.stage.params"))
                cam0=await pg.evaluate("MQ3.stage.K.THREE ? 1 : 0")
                await pg.mouse.move(h['x'],h['y']); await pg.mouse.down()
                for s in range(1,6): await pg.mouse.move(h['x']+s*9,h['y']-s*7)
                await pg.mouse.up(); await pg.wait_for_timeout(60)
                after=json.dumps(await pg.evaluate("MQ3.stage.params"))
                rd=await pg.text_content('#reads')
                res.append('ok' if before!=after else 'SAME')
                await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(120)
            print(tid, len(hs), ' '.join(res))
            if 'SAME' in res or not hs: bad.append(tid)
        print('bad', bad, 'errors', errs[:3])
        await b.close()
asyncio.run(main())

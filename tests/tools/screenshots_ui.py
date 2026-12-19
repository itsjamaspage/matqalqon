# Screenshots of the main screens (missions, lesson, AI sheet, presenter mode, English, phone layout) to .shots/.
# Prints results only; the strict versions of these checks are in tests/check_site.py.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1440,'height':860}); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.route('**/*', route)
        await pg.goto('file://'+ROOT+'/dist/index.html#3.4'); await pg.wait_for_timeout(1500)
        print('cur', await pg.evaluate("MQ3.TOPICS[MQ3.cur].id"))
        # missions
        for m in ['why','th','ex','pr']:
            await pg.click(f'.ms[data-m="{m}"]'); await pg.wait_for_timeout(300)
            if m=='ex':
                await pg.click('.exc[data-i="0"] .nx'); await pg.click('.exc[data-i="1"] .al'); await pg.wait_for_timeout(200)
                print('ex steps', await pg.locator('.exc .es').count(), 'answers', await pg.locator('.exc .ea').count())
            await pg.screenshot(path=ROOT+f'/.shots/m_{m}.png')
            if m!='pr': await pg.click(f'.pane[data-m="{m}"] .x2')
        # practice -> lesson
        await pg.click('.lsn .b3 >> nth=0'); await pg.wait_for_timeout(400)
        print('lesson open', await pg.evaluate("document.getElementById('lesson').style.display"))
        await pg.screenshot(path=ROOT+'/.shots/lesson.png')
        await pg.click('#quit'); await pg.wait_for_timeout(300)
        print('lesson after quit', await pg.evaluate("document.getElementById('lesson').style.display"))
        # AI from explorer
        await pg.click('#aiBtn2'); await pg.wait_for_timeout(300)
        print('ai ctx:', await pg.text_content('#aiCtx'))
        await pg.screenshot(path=ROOT+'/.shots/ai.png'); await pg.click('#aiX')
        # play
        await pg.click('#playB'); await pg.wait_for_timeout(1500); print('n after play', await pg.evaluate("MQ3.stage.params.n")); await pg.click('#playB')
        # present
        await pg.click('#presB'); await pg.wait_for_timeout(500); await pg.screenshot(path=ROOT+'/.shots/present.png'); await pg.click('#presB')
        # language
        await pg.click('.brand .lang button[data-l="en"]'); await pg.wait_for_timeout(600)
        print('title en', await pg.text_content('#tTitle'), '|', await pg.text_content('#reads'))
        await pg.screenshot(path=ROOT+'/.shots/en.png')
        for i in range(32):
            await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(120)
        await pg.click('.brand .lang button[data-l="ru"]'); await pg.wait_for_timeout(600)
        for i in range(32):
            await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(120)
            txt = await pg.text_content('#reads')
            if 'undefined' in txt or 'NaN' in txt: print('BAD', i, txt[:120])
        print('errors', errs)
        # mobile
        m=await b.new_page(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True); await m.route('**/*', route)
        await m.goto('file://'+ROOT+'/dist/index.html#6.1'); await m.wait_for_timeout(1500)
        await m.screenshot(path=ROOT+'/.shots/mob1.png'); await m.click('#menuBtn'); await m.wait_for_timeout(400); await m.screenshot(path=ROOT+'/.shots/mob2.png')
        await m.click('#scrim'); await m.evaluate("window.scrollTo(0, 900)"); await m.wait_for_timeout(300); await m.screenshot(path=ROOT+'/.shots/mob3.png')
        await b.close()
asyncio.run(main())

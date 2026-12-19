# Typed values (0,8  1/3  pi/2), curve layers (focus, hide, drag aside) and a RU/EN translation audit.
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
        await pg.goto('file://'+ROOT+'/dist/index.html#2.4'); await pg.wait_for_timeout(1500)
        num = pg.locator('.prm[data-k="d"] .num')
        for val in ['0,25', '1/3', 'pi/10', 'abc', '9']:
            await num.fill(val); await num.press('Enter'); await pg.wait_for_timeout(150)
            print(val, '->', await pg.evaluate("MQ3.stage.params.d"), '| box:', await num.input_value(), '| f(1-d)=', (await pg.text_content('#reads'))[:30])
        # layers on 2.3
        await pg.evaluate("location.hash='2.3'"); await pg.wait_for_timeout(600)
        print('chips', await pg.locator('.lay').count(), await pg.text_content('#layers'))
        await pg.click('.lay:nth-child(2) .lf'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=ROOT+'/.shots/focus.png')
        print('focused', await pg.evaluate("MQ3.stage.layers().map(l=>l.focus)"))
        # drag a curve aside: find a point on the sin curve layer by sampling the canvas center region
        box = await pg.locator('#stage canvas').bounding_box()
        await pg.click('.lay:nth-child(2) .lf'); await pg.wait_for_timeout(100)
        moved=False
        for dx in range(-160, 161, 16):
            for dy in range(-160, 161, 16):
                x=box['x']+box['width']/2+dx; y=box['y']+box['height']/2+dy
                await pg.mouse.move(x,y)
                cur=await pg.evaluate("document.querySelector('#stage canvas').style.cursor")
                if cur=='move':
                    await pg.mouse.down(); await pg.mouse.move(x+80,y-60, steps=6); await pg.mouse.up(); await pg.wait_for_timeout(100)
                    print('moved layers', await pg.evaluate("MQ3.stage.layers().map(l=>l.moved)")); moved=True; break
            if moved: break
        await pg.screenshot(path=ROOT+'/.shots/moved.png')
        # hide + reset
        await pg.click('.lay:nth-child(6) .le'); await pg.wait_for_timeout(100)
        print('hidden', await pg.evaluate("MQ3.stage.layers().map(l=>l.hidden)"))
        await pg.click('.lreset'); print('after reset', await pg.evaluate("MQ3.stage.layers().every(l=>!l.hidden&&!l.moved&&!l.focus)"))
        # language audit: render every topic + every mission sheet in ru and en; find leftover Latin-Uzbek words
        import re
        uzw=re.compile(r"\b(va|uchun|bilan|qiymat|nuqta|chiziq|yo'l|xato|xulosa|daraja|bo'lish|hadlar|sahna|suring|misol|qadam|javob|kerak|tur|shakl|maydon|burilish|tanlangan|darslik|bob)\b", re.I)
        for lang in ['ru','en']:
            await pg.click(f'.brand .lang button[data-l="{lang}"]'); await pg.wait_for_timeout(400)
            for i in range(32):
                await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(80)
                txt=await pg.evaluate("document.getElementById('app').innerText + ' ' + [...document.querySelectorAll('.lbl')].map(e=>e.textContent).join(' ')")
                for m_ in ['why','th','ex','pr']:
                    await pg.click(f'.ms[data-m="{m_}"]'); 
                    if m_=='ex': await pg.evaluate("document.querySelectorAll('.exc .al').forEach(b=>b.click())")
                    txt+=' '+await pg.inner_text(f'.pane[data-m="{m_}"]'); await pg.click(f'.pane[data-m="{m_}"] .x2')
                hits=set(w.lower() for w in uzw.findall(txt))
                if lang=='en': hits|=set(re.findall(r'[А-Яа-яЁё]{3,}',txt))
                else: hits|=set(w for w in re.findall(r"\b[a-z]{5,}\b",txt) if w not in {'sin','cos','sqrt','limit'})
                if 'object' in txt.lower() and '[object' in txt: hits.add('[object Object]')
                if 'undefined' in txt or 'NaN' in txt: hits.add('undefined/NaN')
                if hits: print(lang, await pg.evaluate(f"MQ3.TOPICS[{i}].id"), sorted(hits)[:12])
        print('errors', errs)
        await b.close()
asyncio.run(main())

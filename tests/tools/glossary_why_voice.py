# Glossary popovers, the "why" sheet, 5 worked examples, voice questions (mocked) and screenshot paste.
# Prints results only; the strict versions of these checks are in tests/check_site.py.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
MOCK = r"""(()=>{ window.__spoken=[];
 Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{ getVoices:()=>[{name:'Microsoft Madina Online (Natural)',lang:'uz-UZ'},{name:'Google русский',lang:'ru-RU'},{name:'Google US English',lang:'en-US'}],
   speak:u=>{window.__spoken.push([u.lang,u.text]); setTimeout(()=>u.onend&&u.onend(),10)}, cancel:()=>{}, onvoiceschanged:null }});
 Object.defineProperty(window,'SpeechSynthesisUtterance',{configurable:true,value:function(t){this.text=t}});
 window.SpeechRecognition = window.webkitSpeechRecognition = function(){ const r=this; r.start=()=>setTimeout(()=>{ r.onresult({results:[[{transcript:'hosila nima'}]]}); r.onend(); },50); r.stop=()=>{}; };
 const s = async (msgs, o)=>{ const t='Hosila — $f\'(x)$ o\'zgarish tezligi. **Misol:** $(x^2)\'=2x$.'; o&&o.onText&&o.onText({text:t}); return {text:t}; };
 s.json = async () => ({problems:[{problem:'$2+2$',steps:[{title:'a',text:'b'}],answer:'$4$'}]});
 s.limits=async()=>({images:{maxCount:1}}); window.claude={use:async n=>n==='sample'?s:null}; })();"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        pg=await b.new_page(viewport={'width':1440,'height':860}); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.add_init_script(MOCK); await pg.route('**/*', route)
        await pg.goto('file://'+ROOT+'/dist/index.html#2.5'); await pg.wait_for_timeout(1500)
        print('qm buttons', await pg.locator('.qm').count())
        await pg.hover('#reads .rd:nth-child(2) .qm'); await pg.wait_for_timeout(150)
        print('popover:', (await pg.inner_text('#gpop'))[:160].replace('\n',' | '))
        await pg.screenshot(path=ROOT+'/.shots/gloss.png')
        # why + examples
        await pg.click('.ms[data-m="why"]'); await pg.wait_for_timeout(200)
        print('why:', (await pg.inner_text('.pane[data-m="why"] .pb'))[:300].replace('\n',' | '))
        await pg.click('.pane[data-m="why"] .spk2'); await pg.wait_for_timeout(100); print('spoken pane:', len(await pg.evaluate('__spoken')), (await pg.evaluate('__spoken[0]'))[1][:120])
        await pg.screenshot(path=ROOT+'/.shots/why.png'); await pg.click('.pane[data-m="why"] .x2')
        await pg.click('.ms[data-m="ex"]'); await pg.wait_for_timeout(200); print('examples', await pg.locator('.exc').count()); await pg.click('.pane[data-m="ex"] .x2')
        # AI voice
        await pg.click('#aiBtn2'); await pg.wait_for_timeout(300)
        await pg.click('#micB'); await pg.wait_for_timeout(600)
        print('chat q:', await pg.inner_text('#chat .qa .u'), '| answer:', (await pg.inner_text('#chat .qa .a'))[:60])
        sp = await pg.evaluate('__spoken'); print('spoken after voice q:', sp[-1] if sp else None)
        print('speaker btns', await pg.locator('#chat .spk').count())
        await pg.screenshot(path=ROOT+'/.shots/aivoice.png')
        # paste screenshot
        await pg.evaluate("""(async()=>{ const c=document.createElement('canvas'); c.width=c.height=20; const bl=await new Promise(r=>c.toBlob(r,'image/png'));
          const f=new File([bl],'s.png',{type:'image/png'}); const dt=new DataTransfer(); dt.items.add(f);
          const ev=new ClipboardEvent('paste',{clipboardData:dt}); document.dispatchEvent(ev); })()""")
        await pg.wait_for_timeout(600)
        print('after paste qa count', await pg.locator('#chat .qa').count(), '| has img', await pg.locator('#chat .qa img').count(), '| capture attr', await pg.evaluate("document.getElementById('photo').hasAttribute('capture')"))
        # explain topic aloud
        await pg.click('#vexB'); await pg.wait_for_timeout(500); print('explain asked:', (await pg.inner_text('#chat .qa .u'))[:80])
        for lang in ['ru','en']:
            await pg.evaluate("document.getElementById('ai').style.display='none'"); await pg.click(f'.brand .lang button[data-l="{lang}"]'); await pg.wait_for_timeout(400)
            await pg.click('#aiBtn2'); await pg.wait_for_timeout(200)
            print(lang, await pg.inner_text('.vrow'), '|', (await pg.inner_text('.pasteH'))[:50])
            await pg.click('#aiX'); await pg.wait_for_timeout(200); print(' ai display', await pg.evaluate("document.getElementById('ai').style.display"), await pg.evaluate("document.elementFromPoint(1700/1.2, 600) && document.elementFromPoint(1300,600).id"))
            await pg.click('.ms[data-m="why"]', timeout=4000); await pg.click('.pane[data-m="why"] .spk2'); await pg.wait_for_timeout(100)
            print(' voice lang', (await pg.evaluate('__spoken.slice(-1)[0]'))[0]); await pg.click('.pane[data-m="why"] .x2')
        print('speakable:', await pg.evaluate(r"""MQV.speakable("$\\dfrac{x^2+1}{x-1}$ va $\\lim\\limits_{x\\to0}\\dfrac{\\sin x}{x}=1$, $y'=3x^2$")"""))
        print('errors', errs); await b.close()
asyncio.run(main())

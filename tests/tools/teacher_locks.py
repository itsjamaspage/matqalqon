# Teacher locks inside claude.ai, as a teacher and as a student (mocked window.claude db).
# Prints results only; the strict versions of these checks are in tests/check_site.py.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
def mock(teacher):
    return r"""(()=>{ window.__writes=[]; const subs={}; const store={};
 const doc=(p)=>({ set: async (d)=>{ if(!%s && p.startsWith('config/')) throw {code:'permission-denied'}; store[p]=d; window.__writes.push([p,d]); (subs[p]||[]).forEach(f=>f({exists:true,data:()=>d,metadata:{}})); },
   onSnapshot:(f)=>{ (subs[p]=subs[p]||[]).push(f); if(store[p]) f({exists:true,data:()=>store[p],metadata:{}}); return ()=>{}; }, get: async()=>({exists:!!store[p],data:()=>store[p]}) });
 window.__push=(open)=>{ store['config/locks']={open}; (subs['config/locks']||[]).forEach(f=>f({exists:true,data:()=>({open}),metadata:{}})); };
 const db={doc, collection:()=>({})}; window.claude={use:async n=>n==='db'?db:(n==='user'?{id:async()=>'u1'}:null)}; })();""" % ('true' if teacher else 'false')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for teacher in (False, True):
            pg=await b.new_page(viewport={'width':1440,'height':860}); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            await pg.add_init_script(mock(teacher)); await pg.route('**/*', route)
            await pg.goto('file://'+ROOT+'/dist/index.html#4.1'); await pg.wait_for_timeout(1500)
            print('--- teacher' if teacher else '--- student', '| locked list items', await pg.locator('.ti.locked').count(), '| lock card shown', await pg.evaluate("document.body.classList.contains('tlocked')"))
            await pg.click('#keyB'); await pg.wait_for_timeout(300)
            print('toast:', await pg.inner_text('#toast'), '| teacher mode', await pg.evaluate("document.body.classList.contains('teacher')"))
            if teacher:
                await pg.screenshot(path=ROOT+'/.shots/teacher.png')
                await pg.click('.ti[data-i="16"] .lk'); await pg.wait_for_timeout(300)   # 4.1 index
                print('writes', await pg.evaluate("__writes.map(w=>w[0]+':'+(w[1].open?w[1].open.length:''))"), '| 4.1 locked?', await pg.evaluate("document.querySelector('.ti[data-i=\"16\"]').classList.contains('locked')"))
                await pg.click('#nextB'); await pg.wait_for_timeout(300); print('after next open count', await pg.evaluate("__writes.filter(w=>w[0]==`config/locks`).slice(-1)[0][1].open.length"), 'cur', await pg.evaluate("MQ3.TOPICS[MQ3.cur].id"))
                await pg.click('.chk[data-ch="7"]'); await pg.wait_for_timeout(200); print('after chapter 7 open', await pg.evaluate("__writes.filter(w=>w[0]==`config/locks`).slice(-1)[0][1].open.slice(-4)"))
            else:
                await pg.screenshot(path=ROOT+'/.shots/student.png')
                await pg.evaluate("__push(MQ3.TOPICS.map(t=>t.id).slice(0,18))"); await pg.wait_for_timeout(300)
                print('after teacher opened 4.1-4.2 live: locked card', await pg.evaluate("document.body.classList.contains('tlocked')"), '| locked items', await pg.locator('.ti.locked').count())
                await pg.click('.ms[data-m="why"]'); await pg.wait_for_timeout(200); print('sheet opens now', await pg.evaluate("document.getElementById('sheet').style.display"))
            print('errors', errs); await pg.close()
        await b.close()
asyncio.run(main())

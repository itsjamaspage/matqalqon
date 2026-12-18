# Contact sheets of all 32 scenes to .shots/, to check new scenes by eye. Needs Pillow (pip install pillow).
# Prints results only; the strict versions of these checks are in tests/check_site.py.
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from helpers import ROOT, route
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1440,'height':860}); await pg.route('**/*', route)
        await pg.goto('file://'+ROOT+'/dist/index.html'); await pg.wait_for_timeout(1500)
        box=await pg.locator('#stage').bounding_box(); ids=[]
        for i in range(32):
            await pg.evaluate(f"MQ3.select({i})"); await pg.wait_for_timeout(350)
            tid=await pg.evaluate(f"MQ3.TOPICS[{i}].id"); ids.append(tid)
            await pg.screenshot(path=ROOT+f'/.shots/s_{tid}.png', clip=box)
        await b.close()
    for k in range(4):
        g=Image.new('RGB',(4*480,2*330),'white')
        for j,tid in enumerate(ids[k*8:(k+1)*8]):
            im=Image.open(ROOT+f'/.shots/s_{tid}.png'); im.thumbnail((480,330)); g.paste(im,((j%4)*480,(j//4)*330))
        g.save(ROOT+f'/.shots/all{k}.png')
asyncio.run(main())

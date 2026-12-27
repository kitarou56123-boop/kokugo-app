import asyncio,re
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"])
    for vw,vh in((360,672),(320,520)):
     c=await b.new_context(service_workers="block",viewport={'width':vw,'height':vh},device_scale_factor=2,has_touch=True); await c.route(re.compile("^https://"),lambda r:r.abort())
     g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8765/rel/index.html'); await g.wait_for_timeout(2500); await g.evaluate("document.getElementById('splash')?.remove();showTab('study')")
     S="(()=>{const r=_gbSt.run;return [r.i,r.Q.length,r.Q[r.i]?.w,new Set(r.Q.map(q=>q.w)).size,r.nl.join(''),Object.keys(_gbSt.ST.nl||{}).join(''),Object.keys(_gbSt.ST.miss).length,document.querySelector('.stun')?.innerText.replace('\\n',' '),document.documentElement.scrollWidth]})()"
     async def go(lv,kd): await g.evaluate(f"_gbSt.ST.lv='{lv}';_gbSt.ST.kd='{kd}';_gbSt.start()"); await g.wait_for_selector('#stA,#stPad')
     async def wrong():
       if await g.query_selector('#stA'):
         i=await g.evaluate("(()=>{const r=_gbSt.run,q=r.Q[r.i];return [...document.querySelectorAll('#stA .stb')].findIndex(b=>b.textContent!==q.r)})()"); await g.click(f'#stA .stb:nth-child({i+1})')
       else: await g.click('#stNo')
       await g.wait_for_selector('#stNx')
     for lv,kd in(('e3','w'),('e3','k'),('e5','k')):
       await go(lv,kd); print(vw,lv,kd,await g.evaluate(S)); await g.screenshot(path=f'n2_{vw}{lv}{kd}q.png')
       await g.click('#stNl'); print(' 押した',await g.evaluate(S)); await g.screenshot(path=f'n2_{vw}{lv}{kd}n.png')
       await g.click('#stUd'); print(' 取りけし',await g.evaluate(S))
       await g.click('#stNl'); await wrong(); print(' 帯が消えずに残る?',await g.evaluate(S)); await g.wait_for_timeout(300); await g.screenshot(path=f'n2_{vw}{lv}{kd}a.png')
       await g.click('#stNl'); print(' 間違えた後に押した',await g.evaluate(S))
       n=0
       while not await g.query_selector('#stMr'):
         n+=1
         if n%3==0: await g.click('#stNl')
         else: await wrong(); await g.click('#stNx')
         await g.wait_for_timeout(40)
       print(' 結果',(await g.inner_text('#p-study')).replace('\n',' ')[-150:],'まちがい',await g.evaluate("Object.keys(_gbSt.ST.miss).length"))
     # 最後の問題で押す→結果→取りけす
     await g.evaluate("_gbSt.ST.nl={};_gbSt.start(_gbSt.BK.filter(b=>b.k==='w'&&b.L===3).slice(0,1).map(b=>Object.assign({K:'w',p:0},b)))"); await g.wait_for_selector('#stA'); await g.click('#stNl'); await g.wait_for_selector('#stMr'); await g.screenshot(path=f'n2_{vw}end.png'); await g.click('#stUd'); print('最後で押して取りけし',await g.evaluate(S),await g.query_selector('#stA') is not None)
     # 正解した後は隠れる
     k=await g.evaluate("(()=>{const r=_gbSt.run,q=r.Q[r.i];return [...document.querySelectorAll('#stA .stb')].findIndex(b=>b.textContent===q.r)})()"); await g.click(f'#stA .stb:nth-child({k+1})'); print('正解後',await g.evaluate("getComputedStyle(document.getElementById('stNl')).visibility"))
     # たくさん押しても10問・止めた字は出ない
     await g.evaluate("_gbSt.ST.nl={}"); await go('e3','k')
     for _ in range(80): 
       if await g.query_selector('#stMr'): break
       await g.click('#stNl')
     print('80回押す',await g.evaluate(S),await g.evaluate("(()=>{const n=Object.keys(_gbSt.ST.nl);return _gbSt.run.Q.filter(q=>n.some(c=>q.w.includes(c))).length})()"))
     for lv in('j','k1'):
       await go(lv,'k'); print(lv,'ボタン',await g.query_selector('#stNl') is not None); await wrong(); print(lv,'答えの後',await g.query_selector('#stNl') is not None)
     await c.close()
    await b.close()
asyncio.run(main())

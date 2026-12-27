import asyncio,re,sys
sys.path.insert(0,'/home/claude/benkyo')
import os; os.chdir('/home/claude/benkyo'); from ext_lv import lv; os.chdir('/home/claude/waku')
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True); await c.route(re.compile("^https://"),lambda r:r.abort())
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8765/rel/index.html'); await g.wait_for_timeout(2500); await g.evaluate("document.getElementById('splash')?.remove();showTab('study')"); await g.evaluate("_gbSt.load()")
    async def hard(L,n):
      t=await g.inner_text('#p-study'); q=await g.evaluate("_gbSt.run&&_gbSt.run.Q[_gbSt.run.i]?.m||''")
      h=[l for l in t.split('\n') if any('㐀'<=x<='鿿' and lv(x)>L for x in l)]
      if h: print('習わない漢字',L,n,h)
    for lv_,L,ws in(('e3',3,['昼間','軽い','太い','終わる']),('e5',5,['準備','間接','子孫','雑然']),('k3',9,None)):
      await g.evaluate(f"_gbSt.ST.lv='{lv_}';_gbSt.ST.kd='k';showTab('study')"); await hard(L,'選ぶ')
      await g.evaluate("(ws)=>{const B=_gbSt.BK.filter(b=>'tr'.includes(b.k)&&(ws?ws.includes(b.w)&&b.L<=5:b.L===71)).slice(0,4); _gbSt.start(B.map(b=>Object.assign({K:b.k,p:+(b.i[0]||0)},b)))}",ws); await g.wait_for_selector('#stPad')
      i=0
      while True:
        if i==0: await g.screenshot(path=f'hg_{lv_}q.png'); print((await g.inner_text('.stk')))
        await hard(L,'問題'); await g.click('#stNo'); await g.wait_for_selector('#stNx'); await hard(L,'答え'); print((await g.inner_text('#stR .stm')).replace('\n',' '))
        if i==0: await g.wait_for_timeout(400); await g.screenshot(path=f'hg_{lv_}a.png')
        await g.click('#stNx'); i+=1; await g.wait_for_timeout(50)
        if await g.query_selector('#stMr'): break
      await hard(L,'結果'); await g.wait_for_timeout(200); await g.screenshot(path=f'hg_{lv_}r.png')
    await b.close()
asyncio.run(main())

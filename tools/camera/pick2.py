# ページのメモリ（Chromium の描く側のプロセスの RSS）を場面ごとに
import asyncio,re,os,subprocess
from playwright.async_api import async_playwright
s=open('shot2.py').read(); NM="/tmp/ortweb/node_modules/"
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
def rss():
  o=subprocess.run("ps -eo pid,rss,args | grep -- '--type=renderer' | grep -v grep",shell=True,capture_output=True,text=True).stdout.split('\n'); return max([int(x.split()[1])//1024 for x in o if x] or [0])
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':390,'height':844},device_scale_factor=2)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      if os.path.exists(lp): await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"})
      else: await r.abort()
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    L=[]
    async def op(st=None,low=None):
      g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:200])); 
      return g
    U='http://localhost:8791/index.html'
    async def crash(g):   # スマホに閉じられた形：pagehide を起こさずに落とす
      d=await c.new_cdp_session(g)
      try: await asyncio.wait_for(d.send('Page.crash'),2)
      except Exception: pass
      await g.close()
    async def state(g): return await g.evaluate("({tab:curTabN,view:!document.getElementById('camView').hidden,c:cstat.textContent,splash:!!document.getElementById('splash'),low:window.gbLow,mark:localStorage.getItem('gariben-pick')})")
    g=await op(); await g.goto(U); await g.wait_for_timeout(3500); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam'); await g.wait_for_timeout(4000)
    async with g.expect_file_chooser() as fc: await g.click('#picGo')
    print('一覧を開いた',await state(g)); await crash(g)
    g=await op(); await g.goto(U); await g.wait_for_timeout(9000); print('A 閉じられた後',await state(g),'メモリ',rss()); await g.screenshot(path='pA.png')
    async with g.expect_file_chooser() as fc: await g.click('#picGo')
    await g.evaluate("void(loadPhoto=()=>new Promise(()=>{}))")
    await (await fc.value).set_files('good.jpg'); await g.wait_for_timeout(1500); print('開いている最中',await state(g)); await crash(g)
    g=await op(); await g.goto(U); await g.wait_for_timeout(5000); print('B 閉じられた後',await state(g)); await g.wait_for_timeout(9000); print('その後',await state(g),await g.evaluate("caches.has('gariben-pick')")); await g.screenshot(path='pB.png')
    async with g.expect_file_chooser() as fc: await g.click('#picGo')
    await g.evaluate("dispatchEvent(new Event('focus'))"); await g.wait_for_timeout(4500); print('選ばずに戻る',await state(g))
    await g.evaluate("pickMark(3)"); await crash(g)
    g=await op(); await g.goto(U); await g.wait_for_timeout(2000); print('C 2回目も',await state(g))
    await g.reload(); await g.wait_for_timeout(1500); print('ふつうに開き直す',await state(g))
    await b.close()
asyncio.run(main())

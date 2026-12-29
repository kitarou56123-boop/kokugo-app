import asyncio,sys,re,os
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; V=sys.argv[1]
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
# 々 の3画（作った線）
ST=[[[45,12],[38,34],[20,60]],[[42,34],[80,32],[70,56],[42,86],[26,98]],[[40,62],[56,74],[70,92]]]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':672},device_scale_factor=2,has_touch=True,is_mobile=True)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    await c.route("https://huggingface.co/LT8/**",lambda r:r.fulfill(path="/home/claude/hand/"+r.request.url.split('/')[-1],headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:100])); await g.goto(f'http://localhost:8765/{V}/index.html'); await g.wait_for_timeout(3000); await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()")
    await g.evaluate("loadHandModel().then(()=>0)")
    print('エンジンの字に',await g.evaluate("handLabels.some(x=>x&&x.char==='々')"),'DB',await g.evaluate("DB.has('々')"),'KVG',await g.evaluate("loadKVG().then(()=>KVG.has('々'))"))
    for sx,dx in ((1,0),(.7,15),(.55,35)):
      r=await g.evaluate("""async([L,sx,dx])=>{ Element.prototype.setPointerCapture=()=>{}; const S=ms=>new Promise(r=>setTimeout(r,ms)); wordClear(); document.getElementById('clear').click(); await S(50); const R=cv.getBoundingClientRect(); let id=10; const E=(t,x,y)=>cv.dispatchEvent(new PointerEvent('pointer'+t,{pointerId:id,clientX:R.left+(dx+x*sx)/109*R.width,clientY:R.top+(dx+y*sx)/109*R.height,bubbles:true,cancelable:true,pointerType:'touch'}));
        for(const s of L){ id++; E('down',...s[0]); for(let i=1;i<s.length;i++) for(let k=1;k<=6;k++) E('move',s[i-1][0]+(s[i][0]-s[i-1][0])*k/6,s[i-1][1]+(s[i][1]-s[i-1][1])*k/6); E('up',...s[s.length-1]); }
        for(let i=0;i<150;i++){ await S(40); const c=[...wres.querySelectorAll('button.cand')].map(b=>b.textContent); if(c.length) return c; } }""",[ST,sx,dx]); print('手書き',sx,r)
    await g.screenshot(path='/tmp/nm_a.png')
    k=g.locator('#wres button.cand',has_text='々').first
    if await k.count():
      await k.tap(); await g.wait_for_timeout(800); print('選んだ後',(await g.evaluate("wmeta.innerText")).replace('\n',' ')); await g.screenshot(path='/tmp/nm_b.png')
      await g.evaluate("(document.querySelector('.wmore')||{click(){}}).click()"); await g.wait_for_timeout(1500); await g.screenshot(path='/tmp/nm_c.png'); print('字の画面',(await g.evaluate("sheet.innerText")).replace('\n',' ')[:400]); await g.evaluate("closeSheet()")
      await g.evaluate("[...document.querySelectorAll('button')].find(b=>/この言葉を.*調べる/s.test(b.textContent)&&b.offsetParent)?.click()"); await g.wait_for_timeout(2500); await g.screenshot(path="/tmp/nm_f.png"); print("調べる",(await g.evaluate("document.getElementById('wordOut').innerText")).replace('\n',' ')[:300])
    await g.evaluate("document.getElementById('t-read').click()")
    for q in ['繰り返し','くりかえし','同じ','おなじ','しめ','締め切り','同上','かしょ','か','々','〆','〃','ヶ','ヶ月','久々','〆切','ケ']:
      await g.fill('#q',q); await g.wait_for_timeout(150); print('打つ途中',q,'→',(await g.evaluate("singleWrap.innerText")).replace('\n',' ')[:90]); (await g.screenshot(path='/tmp/nm_i.png')) if q=='繰り返し' else 0; await g.press('#q','Enter'); await g.wait_for_timeout(1800); print('よみ',q,'→',(await g.evaluate("document.getElementById('p-read').innerText")).replace('\n',' ')[:260])
      if q in('繰り返し','同じ'): await g.screenshot(path=f'/tmp/nm_{"g" if q=="同じ" else "h"}.png')
    print('カメラ',(await g.evaluate("""(async()=>{ const o={}; for(const t of ['々','〆','〃','ヶ','久々','〆切']){ try{ camRes.innerHTML='';wordInfo.innerHTML=''; await showWordResult(t); }catch(e){ o[t]='E'+e; continue; } await new Promise(r=>setTimeout(r,900)); o[t]=wordInfo.innerText.slice(0,90); } return JSON.stringify(o); })()""")))
    await b.close()
asyncio.run(main())

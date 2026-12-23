import asyncio,json,os,re
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=["--no-sandbox"]); c=await b.new_context(service_workers="block",viewport={'width':360,'height':748},device_scale_factor=2)
    async def cdn(r):
      u=r.request.url; pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
      await (r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(lp),"Cross-Origin-Resource-Policy":"cross-origin"}) if os.path.exists(lp) else r.abort())
    await c.route(re.compile("^https://"),lambda r:r.abort()); await c.route("https://cdn.jsdelivr.net/npm/**",cdn)
    async def wk(r): await r.fulfill(json={"query":{"pages":{"1":{"title":"x","extract":"== 日本語 ==\n=== 名詞 ===\nためし\n# 外の辞書の意味。"}}}},headers={"Access-Control-Allow-Origin":"*"})
    await c.route("https://ja.wiktionary.org/**",wk)
    await c.route("https://huggingface.co/PaddlePaddle/**",lambda r:r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"),headers={"Access-Control-Allow-Origin":"*"}))
    g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:150])); await g.goto('http://localhost:8765/index.html'); await g.wait_for_timeout(3000)
    await g.evaluate("document.getElementById('splash')&&document.getElementById('splash').remove()"); await g.click('#t-cam')
    await g.set_input_files('#picIn','/home/claude/enge/shot.png')
    for i in range(200):
      await g.wait_for_timeout(250)
      if (await g.evaluate("FU.msg||''")).startswith('ふりがなを付けました'): break
    print(await g.evaluate("FU.words.map(w=>w.t).join(' ')"))
    for w in ['播種','嚥下','抜去','進行性核上性麻痺','腹膜播種','播種性血管内凝固症候群','鴻']:
      await g.evaluate("w=>void showWordResult(w)",w); await g.wait_for_timeout(2500); print(w,'→',(await g.evaluate("camRes.innerText+' ｜ '+wordInfo.innerText")).replace('\n',' ')[:330])
      if w=='播種': await g.evaluate("wordInfo.scrollIntoView({block:'end'})"); await g.wait_for_timeout(300); await g.screenshot(path='/home/claude/enge/card.png')
    await g.evaluate("document.getElementById('t-read').click()"); await g.fill('#q','はしゅ'); await g.press('#q','Enter'); await g.wait_for_timeout(3000); print('よみ',(await g.evaluate("document.getElementById('p-read').innerText")).replace('\n',' ')[:400])
    await b.close()
asyncio.run(main())

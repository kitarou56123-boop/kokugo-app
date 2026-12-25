import asyncio,json,sys,os
from playwright.async_api import async_playwright
NM="/tmp/ortweb/node_modules/"; 
def ct(fn): return "application/wasm" if fn.endswith(".wasm") else ("application/gzip" if fn.endswith(".gz") else "text/javascript")
async def mk(p,PORT):
    b=await p.chromium.launch(args=["--no-sandbox"]); ctx=await b.new_context(service_workers="block")
    async def cdn(r):
      u=r.request.url; fn=u.split('/')[-1].split('?')[0]
      if "/npm/" in u:
        pkg,path=u.split("/npm/")[1].split("/",1); lp=NM+pkg.rsplit("@",1)[0]+"/"+path.split("?")[0]
        if os.path.exists(lp): return await r.fulfill(path=lp,headers={"Access-Control-Allow-Origin":"*","Content-Type":ct(fn),"Cross-Origin-Resource-Policy":"cross-origin"})
      await r.abort()
    await ctx.route("https://cdn.jsdelivr.net/**",cdn)
    await ctx.route("https://huggingface.co/PaddlePaddle/**", lambda r: r.fulfill(path="/home/claude/ocrtest/"+("v5det.onnx" if "det_onnx" in r.request.url else "v5rec.onnx"), headers={"Access-Control-Allow-Origin":"*"}))
    for q in ["https://huggingface.co/LT8/**","https://unpkg.com/**","https://fonts.googleapis.com/**"]: await ctx.route(q,lambda r:r.abort())
    pg=await ctx.new_page(); pg.set_default_timeout(0); pg.on('pageerror',lambda e:print("ERR",str(e)[:200])); await pg.goto(f"http://localhost:{PORT}/index.html"); await pg.wait_for_timeout(2500)
    await pg.evaluate("async()=>{await loadKuromoji();await loadYomi();await loadChimei();}")
    return b,pg
if __name__=='__main__':
  async def main():
    async with async_playwright() as p:
      b,pg=await mk(p,sys.argv[1]); print(json.dumps(await pg.evaluate(open(sys.argv[2]).read()),ensure_ascii=False,indent=0)); await b.close()
  asyncio.run(main())
